import { Activity } from "lucide-react";

export default function NeuralCore() {
  return (
    <section className="core-stage" aria-label="MONA intelligence status">
      <div className="core-metric metric-left">
        <div className="eyebrow">VOICE INTERFACE</div>
        <strong>Standby</strong>
        <small>WAKE WORD ENABLED</small>
      </div>
      <div className="metric-line left-line"><span /></div>

      <div className="neural-wrap">
        <div className="orbit orbit-one" />
        <div className="orbit orbit-two" />
        <div className="orbit orbit-three" />
        <div className="neural-core">
          <div className="core-glow" />
          <div className="core-filament filament-a" />
          <div className="core-filament filament-b" />
          <div className="core-filament filament-c" />
          <div className="core-filament filament-d" />
          <div className="core-center" />
        </div>
        <div className="orbit-ticks" />
        <div className="core-caption"><span /> M O N A <b>/</b> CORE 01 <span /></div>
      </div>

      <div className="metric-line right-line"><span /></div>
      <div className="core-metric metric-right">
        <div className="eyebrow">NEURAL LOAD</div>
        <strong>12.8%</strong>
        <small>OPTIMAL CAPACITY</small>
        <div className="eyebrow response-label">RESPONSE TIME</div>
        <strong>0.24 s</strong>
        <small>REAL-TIME INFERENCE</small>
      </div>
      <div className="core-footnote"><Activity size={12} /> VISUALIZATION PREVIEW · LIVE AI METRICS NOT CONNECTED</div>
    </section>
  );
}
