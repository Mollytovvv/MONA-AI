import {
  Brain, ChevronDown, Grid2X2, MessageSquare, Plus, ShieldCheck,
  SlidersHorizontal, Workflow
} from "lucide-react";

type Props = { activeNav: string; onNavigate: (value: string) => void };

const navItems = [
  { label: "Command center", icon: Grid2X2 },
  { label: "Conversations", icon: MessageSquare, count: "08" },
  { label: "Memory", icon: Brain },
  { label: "Automations", icon: Workflow, count: "04" },
  { label: "Connections", icon: Grid2X2 },
];

export default function Sidebar({ activeNav, onNavigate }: Props) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-mark"><span>M</span></div>
        <div className="brand-copy">
          <strong>MONA</strong>
          <small>PERSONAL INTELLIGENCE</small>
        </div>
      </div>

      <div className="side-section">
        <div className="side-label">WORKSPACE</div>
        <nav className="nav-list">
          {navItems.map(({ label, icon: Icon, count }) => (
            <button
              key={label}
              className={`nav-item ${activeNav === label ? "active" : ""}`}
              onClick={() => onNavigate(label)}
            >
              <Icon size={16} strokeWidth={1.7} />
              <span>{label}</span>
              {count && <small>{count}</small>}
            </button>
          ))}
        </nav>
      </div>

      <div className="side-section pinned-section">
        <div className="side-label side-label-row">PINNED <button aria-label="Add pinned item"><Plus size={15} /></button></div>
        <button className="pinned-link" onClick={() => onNavigate("Morning briefing")}>↳ <span>My morning briefing</span></button>
        <button className="pinned-link" onClick={() => onNavigate("Deep work mode")}>↳ <span>Deep work mode</span></button>
        <button className="pinned-link" onClick={() => onNavigate("Weekly review")}>↳ <span>Weekly review</span></button>
      </div>

      <div className="sidebar-spacer" />

      <div className="security-card">
        <div className="security-title"><ShieldCheck size={14} /> Your space. Secured.</div>
        <p>End-to-end encryption.<br />Memory stays yours.</p>
        <div className="local-online"><span className="status-dot" /> LOCAL CORE ONLINE</div>
      </div>

      <button className="settings-link" onClick={() => onNavigate("Settings")}>
        <SlidersHorizontal size={16} /> Settings
      </button>
      <div className="account">
        <div className="avatar">AC</div>
        <div className="account-copy"><strong>Alex Carter</strong><small>PERSONAL ACCOUNT</small></div>
        <ChevronDown size={14} />
      </div>
    </aside>
  );
}
