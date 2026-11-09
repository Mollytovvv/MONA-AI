import { useEffect, useState } from "react";
import { Bell, Command, Maximize2 } from "lucide-react";

export default function Topbar() {
  const [now, setNow] = useState(new Date());
  useEffect(() => {
    const timer = window.setInterval(() => setNow(new Date()), 30_000);
    return () => window.clearInterval(timer);
  }, []);

  return (
    <header className="topbar">
      <div className="breadcrumbs"><Command size={14} /><span>Workspace</span><b>/</b><strong>Command center</strong></div>
      <div className="system-pill"><span className="status-dot" /> ALL SYSTEMS OPERATIONAL <i /> <small>24 ms</small></div>
      <div className="topbar-right">
        <div className="clock"><strong>{now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}</strong><small>{now.toLocaleDateString([], { month: "short", day: "2-digit" }).toUpperCase()} · LOCAL</small></div>
        <button className="icon-button" aria-label="Notifications"><Bell size={17} /></button>
        <button className="icon-button" aria-label="Fullscreen" onClick={() => document.documentElement.requestFullscreen?.()}><Maximize2 size={16} /></button>
      </div>
    </header>
  );
}
