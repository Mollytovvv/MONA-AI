import { Cpu, Database, ShieldCheck } from "lucide-react";

export default function StatusBar() {
  return (
    <footer className="status-bar">
      <div><ShieldCheck size={12} /> SECURE CONNECTION <i /> <Cpu size={12} /> CPU 12% <i /> <Database size={12} /> MEM 2.4 GB <span className="mini-meter">{Array.from({ length: 18 }, (_, i) => <b key={i} />)}</span></div>
      <div>5 SERVICES CONNECTED <i /> MONA OS v0.1.0</div>
    </footer>
  );
}
