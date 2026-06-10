import { NextResponse } from 'next/server';
import prisma from '@/lib/prisma';

export async function PUT(req: Request, { params }: { params: Promise<{ id: string }> }) {
  try {
    const id = (await params).id;
    const body = await req.json();
    
    if (body.action === 'updateEdgeLabel') {
       const updated = await prisma.edge.update({
           where: { id },
           data: { label: body.label }
       });
       return NextResponse.json({ success: true, edge: updated });
    }

    // Default node position update
    const updated = await prisma.server.update({
      where: { id },
      data: { positionX: body.positionX, positionY: body.positionY }
    });
    return NextResponse.json({ success: true });
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}

export async function DELETE(req: Request, { params }: { params: Promise<{ id: string }> }) {
    try {
      const id = (await params).id;
      // Check if it's edge
      const edge = await prisma.edge.findUnique({where:{id}});
      if(edge) {
         await prisma.edge.delete({where:{id}});
         return NextResponse.json({ success: true });
      }
      // Or node
      await prisma.server.delete({ where: { id } });
      return NextResponse.json({ success: true });
    } catch (error: any) {
      return NextResponse.json({ error: error.message }, { status: 500 });
    }
}
