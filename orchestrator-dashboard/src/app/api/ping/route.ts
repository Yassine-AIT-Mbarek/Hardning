import { NextResponse } from 'next/server';
import { exec } from 'child_process';
import { promisify } from 'util';

const execAsync = promisify(exec);

async function pingIp(ip: string): Promise<boolean> {
    const isWindows = process.platform === 'win32';
    // Paramètres rapides pour ne pas bloquer trop longtemps (1 essai, timeout court)
    const cmd = isWindows ? `ping -n 1 -w 1000 ${ip}` : `ping -c 1 -W 1 ${ip}`;
    try {
        await execAsync(cmd);
        return true;
    } catch {
        return false;
    }
}

export async function POST(req: Request) {
    try {
        const { ips } = await req.json();
        if (!ips || !Array.isArray(ips)) {
            return NextResponse.json({ success: false, error: 'Invalid IPs array' });
        }
        
        const results: Record<string, boolean> = {};
        
        // Exécuter tous les pings en parallèle
        await Promise.all(ips.map(async (ip) => {
            if (ip) {
                results[ip] = await pingIp(ip);
            }
        }));
        
        return NextResponse.json({ success: true, results });
    } catch (error: any) {
        return NextResponse.json({ success: false, error: error.message });
    }
}
