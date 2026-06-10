'use client';
import { useState, useCallback, useEffect } from 'react';
import { ReactFlow, MiniMap, Controls, Background, useNodesState, useEdgesState, addEdge, Node, Edge, Connection } from '@xyflow/react';
import '@xyflow/react/dist/style.css';
import NetworkNode from '@/components/NetworkNode';

const nodeTypes = { serverNode: NetworkNode };

export default function App() {
  const [nodes, setNodes, onNodesChange] = useNodesState<Node>([]);
  const [edges, setEdges, onEdgesChange] = useEdgesState<Edge>([]);
  const [logs, setLogs] = useState<any[]>([]);
  
  // Modals
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [isEdgeModalOpen, setIsEdgeModalOpen] = useState(false);
  const [selectedEdge, setSelectedEdge] = useState<Edge | null>(null);
  const [edgeLabel, setEdgeLabel] = useState('');

  const [lastUpdate, setLastUpdate] = useState<string>('Not Run Yet');
  
  // Forms
  const [newName, setNewName] = useState('');
  const [newIp, setNewIp] = useState('');
  const [newType, setNewType] = useState('db_servers');
  const [newUser, setNewUser] = useState('ubuntu');
  const [newPassword, setNewPassword] = useState('');
  
  const [isAdding, setIsAdding] = useState(false);
  const [isRunning, setIsRunning] = useState(false);
  
  const addLog = useCallback((message: string, type: 'info' | 'success' | 'error' = 'info') => {
    setLogs(prev => [...prev.slice(-49), { time: new Date().toLocaleTimeString(), message, type }]);
  }, []);

  const fetchTopology = useCallback(async () => {
    try {
      const res = await fetch('/api/inventory');
      if (!res.ok) throw new Error('API Inventory inaccessible');
      const data = await res.json();
      if (data.servers) {
        setNodes(data.servers.map((s: any) => ({
            id: s.id, type: 'serverNode',
            position: { x: s.positionX, y: s.positionY },
            data: { name: s.name, ip: s.ip, type: s.type, id: s.id, onDelete: handleDeleteServer }
        })));
      }
      if (data.edges) {
        setEdges(data.edges.map((e: any) => ({
            id: e.id, source: e.sourceId, target: e.targetId,
            label: e.label, style: { strokeWidth: 2, stroke: '#94a3b8' }
        })));
      }
    } catch(e: any) { 
        addLog(`Erreur chargement topologie: ${e.message}`, 'error');
    }
  }, [setNodes, setEdges, addLog]);

  const handleDeleteServer = useCallback(async (id: string) => {
      try {
          const res = await fetch(`/api/inventory/${id}`, { method: 'DELETE' });
          if (!res.ok) throw new Error('Impossible de supprimer le serveur');
          setNodes((nds) => nds.filter((n) => n.id !== id));
          setEdges((eds) => eds.filter((edge) => edge.source !== id && edge.target !== id));
          addLog(`Serveur ${id} supprimé`, 'success');
      } catch (err: any) {
          addLog(`Erreur suppression: ${err.message}`, 'error');
      }
  }, [setNodes, setEdges, addLog]);

  const checkConnectivity = useCallback(async () => {
    setNodes((nds) => {
        const ips = nds.map(n => n.data.ip).filter(Boolean);
        if (ips.length > 0) {
            fetch('/api/ping', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ ips })
            }).then(r => r.json()).then(data => {
                if (data.success && data.results) {
                    setNodes(current => current.map(n => {
                        const isOnline = data.results[n.data.ip];
                        if (isOnline !== undefined) {
                            const status = isOnline ? 'online' : 'offline';
                            if (n.data.status !== status) {
                                return { ...n, data: { ...n.data, status } };
                            }
                        }
                        return n;
                    }));
                }
            }).catch(() => {});
        }
        return nds;
    });
  }, [setNodes]);

  useEffect(() => { 
      setLogs([{ time: new Date().toLocaleTimeString(), message: 'System Ready. Agent local auto-detecté.', type: 'info' }]);
      fetchTopology();
      
      const pingInterval = setInterval(checkConnectivity, 10000); // Check ping every 10s
      setTimeout(checkConnectivity, 2000); // Initial check after 2s
      
      return () => clearInterval(pingInterval);
  }, [fetchTopology, checkConnectivity]);

  const handleDragStop = useCallback(async (event: any, node: Node) => {
      try {
          const res = await fetch(`/api/inventory/${node.id}`, {
              method: 'PUT', headers: {'Content-Type': 'application/json'},
              body: JSON.stringify({ positionX: node.position.x, positionY: node.position.y })
          });
          if (!res.ok) throw new Error('Sauvegarde position échouée');
      } catch (err: any) {
          addLog(err.message, 'error');
      }
  }, [addLog]);

  const onConnect = useCallback(async (connection: Connection) => {
      try {
          const res = await fetch(`/api/inventory`, {
              method: 'POST', headers: {'Content-Type': 'application/json'},
              body: JSON.stringify({ action: 'addEdge', source: connection.source, target: connection.target })
          });
          if (!res.ok) throw new Error('Création du lien échouée');
          const data = await res.json();
          if(data.success && data.edge) {
              const newEdge: Edge = { id: data.edge.id, source: data.edge.sourceId, target: data.edge.targetId, style: { strokeWidth: 2 } };
              setEdges((eds) => addEdge(newEdge, eds));
              addLog('Nouveau lien créé avec succès', 'success');
          }
      } catch (err: any) {
          addLog(`Erreur de connexion: ${err.message}`, 'error');
      }
  }, [setEdges, addLog]);

  const onEdgeDoubleClick = useCallback((event: any, edge: Edge) => {
      setSelectedEdge(edge);
      setEdgeLabel(edge.label as string || '');
      setIsEdgeModalOpen(true);
  }, []);

  const handleSaveEdgeLabel = useCallback(async (e: React.FormEvent) => {
      e.preventDefault();
      if(!selectedEdge) return;
      try {
          const res = await fetch(`/api/inventory/${selectedEdge.id}`, {
              method: 'PUT', headers: {'Content-Type': 'application/json'},
              body: JSON.stringify({ action: 'updateEdgeLabel', label: edgeLabel })
          });
          if (!res.ok) throw new Error('Mise à jour du lien échouée');
          setEdges((eds) => eds.map((edge) => {
             if (edge.id === selectedEdge.id) { edge.label = edgeLabel; }
             return edge;
          }));
          addLog('Lien mis à jour', 'success');
          setIsEdgeModalOpen(false);
      } catch(err: any) {
          addLog(`Erreur mise à jour lien: ${err.message}`, 'error');
      }
  }, [selectedEdge, edgeLabel, setEdges, addLog]);

  const handleDeleteEdge = useCallback(async () => {
      if(!selectedEdge) return;
      try {
          const res = await fetch(`/api/inventory/${selectedEdge.id}`, { method: 'DELETE' });
          if (!res.ok) throw new Error('Suppression du lien échouée');
          setEdges((eds) => eds.filter((edge) => edge.id !== selectedEdge.id));
          addLog('Lien supprimé', 'info');
          setIsEdgeModalOpen(false);
      } catch(err: any) {
          addLog(`Erreur suppression lien: ${err.message}`, 'error');
      }
  }, [selectedEdge, setEdges, addLog]);

  const handleAddServer = useCallback(async (e: React.FormEvent) => {
    e.preventDefault();
    setIsAdding(true);
    try {
      const res = await fetch('/api/inventory', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name: newName, type: newType, ip: newIp, user: newUser, password: newPassword, positionX: 100, positionY: 100 })
      });
      if (!res.ok) throw new Error(`Erreur réseau (${res.status})`);
      const data = await res.json();
      if(data.success) {
          addLog(`${data.server.name} ajouté sécuritairement en DB.`, 'success');
          fetchTopology();
          setIsModalOpen(false);
          setNewName(''); setNewIp(''); setNewPassword('');
      } else addLog(`Error: ${data.error}`, 'error');
    } catch (err: any) { 
        addLog(`Erreur ajout serveur: ${err.message}`, 'error'); 
    } finally {
        setIsAdding(false);
    }
  }, [newName, newType, newIp, newUser, newPassword, fetchTopology, addLog]);

  const handleGlobalRun = useCallback(async () => {
    setIsRunning(true);
    addLog(`Démarrage global de l'automatisation... (Scan de la topologie)`, 'info');
    try {
      const res = await fetch('/api/run', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: "{}"});
      if (!res.ok) throw new Error(`Echec de l'exécution réseau (${res.status})`);
      
      if (res.body) {
        const reader = res.body.getReader();
        const decoder = new TextDecoder();
        let done = false;
        let buffer = '';

        while (!done) {
          const { value, done: readerDone } = await reader.read();
          done = readerDone;
          if (value) {
            buffer += decoder.decode(value, { stream: true });
            const lines = buffer.split('\n');
            buffer = lines.pop() || ''; // Keep the incomplete line
            
            lines.forEach(l => {
              const trimmed = l.trim();
              if (trimmed) {
                const low = trimmed.toLowerCase();
                const type = (low.includes('échoué') || low.includes('erreur') || low.includes('error') || low.includes('failed') || low.includes('fatal')) ? 'error' : (low.includes('success') || low.includes('ok=')) ? 'success' : 'info';
                addLog(trimmed, type);
              }
            });
          }
        }
        if (buffer.trim()) {
           addLog(buffer.trim(), 'info');
        }
      }
      setLastUpdate(new Date().toLocaleString());
    } catch(err: any) { 
        addLog(`Erreur Exécution Globale: ${err.message}`, 'error'); 
    } finally {
        setIsRunning(false);
    }
  }, [addLog]);

  return (
    <div style={{ width: '100vw', height: '100vh', display: 'flex', flexDirection: 'column' }}>
       {/* Top Header */}
       <header style={{ padding: '15px 20px', background: '#0f172a', borderBottom: '1px solid #1e293b', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div>
            <h1 style={{ fontSize: '1.5rem', fontWeight: 'bold', margin:0, color: 'white' }}>Hardening Interface</h1>
          </div>
          <div style={{ display: 'flex', gap: '10px' }}>
             <button className="btn btn-secondary" onClick={() => setIsModalOpen(true)}>+ Ajouter Nœud</button>
             <button className="btn btn-run" onClick={handleGlobalRun} disabled={isRunning}>{isRunning ? 'Exécution...' : '🚀 Global RUN (Deploy)'}</button>
          </div>
       </header>

       {/* Canvas Area */}
       <div style={{ flex: 1, position: 'relative' }}>
        <ReactFlow
            nodes={nodes} edges={edges} onNodesChange={onNodesChange} onEdgesChange={onEdgesChange}
            onNodeDragStop={handleDragStop} onConnect={onConnect} onEdgeDoubleClick={onEdgeDoubleClick}
            nodeTypes={nodeTypes} colorMode="dark"
        >
            <Controls />
            <MiniMap 
                style={{background: '#0f172a', border: '1px solid #1e293b', borderRadius: '8px'}}
                nodeColor={(n: any) => {
                    switch(n.data?.type) {
                        case 'web_servers': return '#3b82f6';
                        case 'agent': return '#f59e0b';
                        case 'switch': return '#a855f7';
                        case 'router': return '#0ea5e9';
                        case 'firewall': return '#ef4444';
                        default: return '#10b981'; // db_servers
                    }
                }}
                nodeBorderRadius={4}
                maskColor="rgba(15, 23, 42, 0.7)"
            />
            <Background gap={20} size={1} color="#334155" />
        </ReactFlow>
       </div>

       {/* Terminal Logger */}
       <div style={{ height: '230px', background: '#000', borderTop: '2px solid #3b82f6', overflowY: 'auto', padding: '10px', fontSize: '13px', fontFamily: 'monospace' }}>
         <div style={{color: '#fff', marginBottom: '10px', display: 'flex', justifyContent: 'space-between'}}>
            <strong>Console d'Orchestration ({lastUpdate})</strong>
         </div>
         {logs.map((log, idx) => (
             <div key={idx} style={{ color: log.type === 'error' ? '#f87171' : log.type === 'success' ? '#34d399' : '#94a3b8', margin: '2px 0' }}>[{log.time}] {log.message}</div>
         ))}
       </div>

       {/* Edit Edge Modal */}
       {isEdgeModalOpen && (
        <div className="modal-overlay">
          <div className="modal">
            <h2 style={{marginBottom: '1rem', color: 'white'}}>Configurer la Ligne (Câble)</h2>
            <form onSubmit={handleSaveEdgeLabel}>
              <div className="form-group">
                <label>Nom de l'interface et IP (ex: eth1/2 - 192.168.1.10)</label>
                <input type="text" className="form-control" value={edgeLabel} onChange={(e) => setEdgeLabel(e.target.value)} placeholder="eth0..." />
              </div>
              <div className="modal-actions" style={{display: 'flex', justifyContent: 'space-between', marginTop: '1rem'}}>
                <button type="button" className="btn" style={{background: '#ef4444'}} onClick={handleDeleteEdge}>Corbeille (Supprimer)</button>
                <div style={{display: 'flex', gap: '10px'}}>
                   <button type="button" className="btn btn-secondary" onClick={() => setIsEdgeModalOpen(false)}>Annuler</button>
                   <button type="submit" className="btn btn-run">Sauvegarder</button>
                </div>
              </div>
            </form>
          </div>
        </div>
       )}

       {/* Add Server Modal */}
       {isModalOpen && (
        <div className="modal-overlay">
          <div className="modal">
            <h2 style={{marginBottom: '1rem', color: 'white'}}>Ajouter un Équipement</h2>
            <form onSubmit={handleAddServer}>
              <div className="form-group">
                <label>Nom de l'Équipement</label>
                <input type="text" required className="form-control" value={newName} onChange={(e) => setNewName(e.target.value)} placeholder="SW-CORE-01" />
              </div>
              <div className="form-group">
                <label>Adresse IP (Management)</label>
                <input type="text" required className="form-control" value={newIp} onChange={(e) => setNewIp(e.target.value)} placeholder="192.168.1.50" />
              </div>
              <div className="form-group">
                <label>Type d'Équipement</label>
                <select className="form-control" value={newType} onChange={(e) => setNewType(e.target.value)}>
                  <option value="router">Routeur (Router)</option>
                  <option value="switch">Switch L2/L3</option>
                  <option value="firewall">Firewall</option>
                  <option value="db_servers">Serveur Base de Données</option>
                  <option value="web_servers">Serveur Web</option>
                </select>
              </div>
              <div className="form-group">
                <label>Utilisateur SSH</label>
                <input type="text" required className="form-control" value={newUser} onChange={(e) => setNewUser(e.target.value)} placeholder="root" />
              </div>
              <div className="form-group">
                <label>Mot de passe SSH (Stocké crypté)</label>
                <input type="password" required className="form-control" value={newPassword} onChange={(e) => setNewPassword(e.target.value)} placeholder="••••••••" />
              </div>
              <div className="modal-actions">
                <button type="button" className="btn btn-secondary" onClick={() => setIsModalOpen(false)}>Annuler</button>
                <button type="submit" className="btn btn-run" disabled={isAdding}>{isAdding ? 'Chiffrement...' : 'Enregistrer'}</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
