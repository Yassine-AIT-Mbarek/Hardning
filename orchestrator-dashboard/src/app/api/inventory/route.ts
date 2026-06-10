import { NextResponse } from 'next/server';
import prisma from '@/lib/prisma';
import { encrypt } from '@/lib/crypto';
import os from 'os';

export async function GET() {
  try {
    // Auto-create or update local Agent
    const interfaces = os.networkInterfaces();
    let bestIp = '127.0.0.1';
    
    for (const [name, netIfs] of Object.entries(interfaces)) {
        if (!netIfs) continue;
        const lowerName = name.toLowerCase();
        // Ignorer les cartes virtuelles, VPN ou désactivées
        if (lowerName.includes('vmware') || lowerName.includes('virtual') || lowerName.includes('vpn') || lowerName.includes('openvpn') || lowerName.includes('loopback')) {
            continue;
        }
        const ipv4 = netIfs.find(i => i.family === 'IPv4' && !i.internal);
        if (ipv4) {
            bestIp = ipv4.address;
            break;
        }
    }

    const localAgent = await prisma.server.findFirst({ where: { type: 'agent' }});
    if (!localAgent) {
        await prisma.server.create({
            data: {
                name: 'Local-Ansible-Agent',
                ip: bestIp,
                type: 'agent',
                sshUser: 'localhost',
                sshPassword: encrypt(''),
                positionX: 50,
                positionY: 50
            }
        });
    } else if (localAgent.ip !== bestIp && bestIp !== '127.0.0.1') {
        // Mettre à jour l'IP si elle a changé (ex: passage du VPN au WiFi)
        await prisma.server.update({
            where: { id: localAgent.id },
            data: { ip: bestIp }
        });
    }

    const servers = await prisma.server.findMany();
    // Safe return without passwords
    const safeServers = servers.map(s => ({
      id: s.id, name: s.name, ip: s.ip, type: s.type, sshUser: s.sshUser,
      positionX: s.positionX, positionY: s.positionY
    }));
    
    const edges = await prisma.edge.findMany();
    
    return NextResponse.json({ servers: safeServers, edges });
  } catch (error: any) {
    return NextResponse.json({ error: 'Failed' }, { status: 500 });
  }
}

export async function POST(req: Request) {
  // Can handle nodes or edges
  try {
    const data = await req.json();

    if (data.action === 'addEdge') {
       const newEdge = await prisma.edge.create({
           data: {
               sourceId: data.source,
               targetId: data.target,
               label: data.label || ''
           }
       });
       return NextResponse.json({ success: true, edge: newEdge });
    } else {
        const { name, type, ip, user, password, positionX, positionY } = data;
        const encryptedPassword = encrypt(password || '');
        const newServer = await prisma.server.create({
          data: { name, type, ip, sshUser: user || 'ubuntu', sshPassword: encryptedPassword, positionX, positionY }
        });
        return NextResponse.json({ success: true, server: { id: newServer.id, name, ip, type, sshUser: user, positionX, positionY } });
    }
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
