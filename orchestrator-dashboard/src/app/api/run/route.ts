import { NextResponse } from 'next/server';
import { spawn } from 'child_process';
import { promises as fs } from 'fs';
import prisma from '@/lib/prisma';
import { decrypt } from '@/lib/crypto';
import path from 'path';
import os from 'os';

export async function POST(req: Request) {
  const stream = new ReadableStream({
    async start(controller) {
      const encoder = new TextEncoder();
      const send = (msg: string) => controller.enqueue(encoder.encode(msg + '\n'));

      try {
        const servers = await prisma.server.findMany();
        const dbServers = servers.filter(s => s.type === 'db_servers');
        const webServers = servers.filter(s => s.type === 'web_servers');

        const generateInventory = async (basePath: string, groupName: string, nodes: typeof servers) => {
            let content = `[${groupName}]\n`;
            for(const s of nodes) {
                let password = decrypt(s.sshPassword);
                content += `${s.ip} ansible_user=${s.sshUser} ansible_host=${s.ip} node_name="${s.name}"`;
                if(password) content += ` ansible_ssh_pass="${password}" ansible_become_pass="${password}"`;
                content += `\n`;
            }
            await fs.writeFile(path.join(basePath, 'inventory.ini'), content);
        };

        const scrubInventory = async (basePath: string, groupName: string, nodes: typeof servers) => {
            let content = `[${groupName}]\n`;
            nodes.forEach(s => { content += `${s.ip} ansible_user=${s.sshUser}\n`; });
            await fs.writeFile(path.join(basePath, 'inventory.ini'), content).catch(()=>null);
        };

        const isWin = os.platform() === 'win32';

        const runAnsibleStream = (basePath: string): Promise<void> => {
            return new Promise((resolve) => {
                let wslPath = basePath;
                if (isWin) {
                    wslPath = basePath.replace(/^([a-zA-Z]):[\\/]/i, (_, p1) => `/mnt/${p1.toLowerCase()}/`).replace(/\\/g, '/');
                }

                const command = isWin 
                    ? `wsl -e bash -c "export ANSIBLE_HOST_KEY_CHECKING=False && cd '${wslPath}' && ansible-playbook -i inventory.ini site.yml"`
                    : `bash -c "export ANSIBLE_HOST_KEY_CHECKING=False && cd '${basePath}' && ansible-playbook -i inventory.ini site.yml"`;
                    
                const proc = spawn(command, { shell: true });
                
                proc.stdout.on('data', (data) => controller.enqueue(data));
                proc.stderr.on('data', (data) => controller.enqueue(data));
                
                proc.on('close', (code) => {
                    send(`\n[PROCESS EXITED WITH CODE ${code}]`);
                    resolve();
                });
                proc.on('error', (err) => {
                    send(`\n[PROCESS ERROR] ${err.message}`);
                    resolve();
                });
            });
        };

        if (dbServers.length > 0) {
            send("=== HARDENING DATABASE ===");
            const p = process.env.DB_PLAYBOOK_PATH || 'c:\\Users\\Black-Brard\\Desktop\\Hardning\\PFE_Hardening_Db_Server';
            await generateInventory(p, 'db_servers', dbServers);
            await runAnsibleStream(p);
            await scrubInventory(p, 'db_servers', dbServers);
        }

        if (webServers.length > 0) {
            send("=== HARDENING WEB ===");
            const p = process.env.WEB_PLAYBOOK_PATH || 'c:\\Users\\Black-Brard\\Desktop\\Hardning\\PFE_Hardening_Server_Web';
            await generateInventory(p, 'web_servers', webServers);
            await runAnsibleStream(p);
            await scrubInventory(p, 'web_servers', webServers);
        }

        if(dbServers.length === 0 && webServers.length === 0) {
            send("Aucun serveur Web ou Base de donnée trouvé pour l'automation.");
        }

        controller.close();
      } catch (error: any) {
        const encoder = new TextEncoder();
        controller.enqueue(encoder.encode(`\n[API RUN ERROR]: ${error.message}\n`));
        controller.close();
      }
    }
  });

  return new Response(stream, {
    headers: {
      'Content-Type': 'text/plain',
      'Cache-Control': 'no-cache',
      'Connection': 'keep-alive',
    },
  });
}
