import { useState } from "react";
import { ArrowUpRight, CalendarDays, Check, CloudSun, MapPin, RefreshCw, SlidersHorizontal, Sparkles } from "lucide-react";

const initialTasks = [
  { label: "Send proposal to James", meta: "TODAY · HIGH PRIORITY" },
  { label: "Review Q4 budget", meta: "TODAY · BEFORE 5 PM" },
  { label: "Book dentist appointment", meta: "PERSONAL · THIS WEEK" },
];

export default function RightPanel() {
  const [completed, setCompleted] = useState<number[]>([0]);
  return (
    <aside className="right-panel">
      <div className="right-heading"><span className="eyebrow">YOUR DAY, IN FOCUS</span><button aria-label="Customize panel"><SlidersHorizontal size={14} /></button></div>

      <div className="weather-card">
        <div className="weather-location"><MapPin size={11} /> San Francisco, CA <span className="demo-tag">DEMO</span></div>
        <div className="weather-main"><strong>18°</strong><div><span>Mostly clear</span><small>H: 21° / L: 14°</small></div><CloudSun className="weather-icon" size={34} strokeWidth={1.2} /></div>
      </div>

      <section className="right-section up-next">
        <div className="section-title"><strong>Up next</strong><span>03</span><ArrowUpRight size={14} /></div>
        <div className="event-row"><time>10:00<small>AM</small></time><div><strong>Product sync</strong><small>Google Meet · 30 min</small></div><span>IN 19 MIN</span></div>
        <div className="event-row"><time>12:30<small>PM</small></time><div><strong>Lunch with Sarah</strong><small>Blue Bottle · 1 hour</small></div></div>
        <div className="event-row"><time>03:00<small>PM</small></time><div><strong>Design review</strong><small>Figma · 45 min</small></div></div>
      </section>

      <div className="brief-ready"><Sparkles size={13} /> Your 10:00 brief is ready to open</div>

      <section className="right-section radar-section">
        <div className="section-title"><strong>On your radar</strong><span>{completed.length} / 3 DONE</span></div>
        {initialTasks.map((task, index) => {
          const done = completed.includes(index);
          return (
            <label className={`task-row ${done ? "task-done" : ""}`} key={task.label}>
              <input type="checkbox" checked={done} onChange={() => setCompleted((items) => done ? items.filter((item) => item !== index) : [...items, index])} />
              <span className="fake-check"><Check size={10} /></span>
              <span className="task-copy"><strong>{task.label}</strong><small>{task.meta}</small></span>
              {index === 0 && <i className="priority-dot" />}
            </label>
          );
        })}
      </section>

      <section className="right-section working-section">
        <div className="section-title"><strong>WORKING FOR YOU</strong><span className="live-label">● LIVE</span></div>
        <div className="working-row"><div className="working-icon"><RefreshCw size={14} /></div><div><strong>Inbox organized</strong><small>12 emails sorted · 2 need a reply</small></div><time>09:38</time></div>
        <div className="working-row"><div className="working-icon"><CalendarDays size={14} /></div><div><strong>Knowledge synchronized</strong><small>Calendar, notes & tasks up to date</small></div><time>09:35</time></div>
        <p className="demo-disclaimer">Illustrative dashboard data · Not connected to personal accounts</p>
      </section>
    </aside>
  );
}
