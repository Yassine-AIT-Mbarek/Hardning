import React, { useState } from 'react';
import { Handle, Position } from '@xyflow/react';

function NetworkNode({ data }: any) {
  const [isHovered, setIsHovered] = useState(false);

  let borderColor = '#34d399'; // Default Green (DB)
  let iconBg = '#059669';
  let Icon = null;

  switch(data.type) {
      case 'web_servers':
          borderColor = '#60a5fa'; iconBg = '#2563eb';
          Icon = <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />;
          break;
      case 'agent':
          borderColor = '#fbbf24'; iconBg = '#d97706';
          Icon = <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 9l3 3-3 3m5 0h3M4 6h16a2 2 0 012 2v8a2 2 0 01-2 2H4a2 2 0 01-2-2V8a2 2 0 012-2z" />;
          break;
      case 'switch':
          borderColor = '#c084fc'; iconBg = '#9333ea';
          Icon = <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4" />;
          break;
      case 'router':
          borderColor = '#0ea5e9'; iconBg = '#0284c7';
          Icon = <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 2a10 10 0 100 20 10 10 0 000-20zm0 3a7 7 0 100 14 7 7 0 000-14zM12 7v10m-5-5h10" />;
          break;
      case 'firewall':
          borderColor = '#f87171'; iconBg = '#dc2626';
          Icon = <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />;
          break;
      default: // db_servers
          Icon = <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 7v10c0 2 4 3 8 3s8-1 8-3V7M4 7c0-2 4-3 8-3s8 1 8 3M4 7c0 2 4 3 8 3s8-1 8-3" />;
          break;
  }

  return (
    <div 
      className="custom-node" 
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
      style={{
        background: 'rgba(30, 41, 59, 0.95)',
        border: '2px solid ' + borderColor,
        borderRadius: '8px',
        padding: '10px',
        color: 'white',
        minWidth: '130px',
        textAlign: 'center',
        boxShadow: isHovered ? `0 0 15px ${borderColor}` : `0 4px 15px rgba(0,0,0,0.6)`,
        transform: isHovered ? 'scale(1.02)' : 'scale(1)',
        transition: 'all 0.2s ease-in-out',
        display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '5px'
    }}>
      <div style={{ position: 'absolute', top: 8, left: 8, display: 'flex', alignItems: 'center' }}>
         <div className={`status-dot ${data.status || 'unknown'}`} title={data.status === 'online' ? 'Connecté' : data.status === 'offline' ? 'Déconnecté' : 'Vérification...'} />
      </div>
      
      <Handle type="target" position={Position.Top} style={{ background: '#94a3b8', width: '10px', height:'10px', borderRadius: '50%' }} />
      
      {data.type !== 'agent' && (
          <button 
            className="nodrag"
            onClick={(e) => { 
                e.stopPropagation(); 
                if (data.onDelete) data.onDelete(data.id); 
            }}
            style={{ 
              position: 'absolute', top: -5, right: -5, 
              background: '#ef4444', color: 'white', border: 'none', 
              borderRadius: '50%', width: 22, height: 22, cursor: 'pointer', 
              zIndex: 100, fontSize: '10px', fontWeight: 'bold',
              boxShadow: '0 2px 5px rgba(0,0,0,0.3)'
            }}
          >
            ✕
          </button>
      )}

      <div style={{ fontSize: '11px', color: borderColor, textTransform: 'uppercase', fontWeight: 700 }}>{data.name}</div>
      <div style={{ width: '38px', height: '38px', background: iconBg, borderRadius: '8px', margin: '2px 0', display: 'flex', alignItems: 'center', justifyContent: 'center', transition: 'transform 0.2s', transform: isHovered ? 'scale(1.1)' : 'scale(1)' }}>
        <svg fill="none" stroke="currentColor" viewBox="0 0 24 24" style={{width: '24px', height: '24px'}}>{Icon}</svg>
      </div>
      <div style={{ fontSize: '12px', fontWeight: 'bold' }}>{data.ip}</div>
      
      <Handle type="source" position={Position.Bottom} style={{ background: '#94a3b8', width: '10px', height:'10px', borderRadius: '50%' }} />
      <Handle type="source" id="left" position={Position.Left} style={{ background: '#94a3b8', width: '10px', height:'10px', borderRadius: '50%' }} />
      <Handle type="source" id="right" position={Position.Right} style={{ background: '#94a3b8', width: '10px', height:'10px', borderRadius: '50%' }} />
    </div>
  );
}

export default React.memo(NetworkNode);
