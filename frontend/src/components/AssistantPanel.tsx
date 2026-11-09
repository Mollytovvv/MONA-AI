import type { FormEvent } from "react";

import {
  ArrowRight,
  ArrowUp,
  Check,
  ChevronDown,
  History,
  Mail,
  Mic,
  MicOff,
  Paperclip,
  Sparkles,
  Volume2,
  Waves,
  Zap,
} from "lucide-react";

import type { Message } from "../types/assistant";

type Props = {
  messages: Message[];
  message: string;
  isLoading: boolean;
  isRecording: boolean;
  onMessageChange: (value: string) => void;
  onSend: () => void;
  onQuickAction: (value: string) => void;
  onToggleRecording: () => void;
};

export default function AssistantPanel({
  messages,
  message,
  isLoading,
  isRecording,
  onMessageChange,
  onSend,
  onQuickAction,
  onToggleRecording,
}: Props) {
  const latestUser = [...messages]
    .reverse()
    .find((item) => item.role === "user");

  const latestMona = [...messages]
    .reverse()
    .find((item) => item.role === "mona");

  const submit = (event: FormEvent) => {
    event.preventDefault();
    onSend();
  };

  return (
    <section className="assistant-section">
      <div className="session-header">
        <div>
          <span className="eyebrow">CURRENT SESSION</span>
          <span className="session-id"> / 0048</span>
        </div>

        <button className="history-link">
          <History size={13} /> View history <ArrowRight size={13} />
        </button>
      </div>

      {latestUser && (
        <div className="user-message">
          <div className="avatar small-avatar">AC</div>
          <p>{latestUser.text}</p>
          <time>NOW</time>
        </div>
      )}

      <div className="mona-response">
        <div className="response-heading">
          <Sparkles size={13} />
          <strong>MONA</strong>
          <span>PERSONAL ASSISTANT</span>

          <button aria-label="Read response aloud" type="button">
            <Volume2 size={14} />
          </button>
        </div>

        <p>
          {isRecording
            ? "I'm listening. Speak whenever you're ready."
            : isLoading
              ? "I'm processing your request..."
              : latestMona?.text ?? "I'm ready when you are."}
        </p>

        <div className="response-footer">
          <span>
            <Check size={12} />
            {isRecording
              ? "Listening"
              : isLoading
                ? "Processing"
                : "Assistant response"}
          </span>

          <button
            type="button"
            onClick={() => onQuickAction("Help me prepare for my day.")}
          >
            Let's get prepared <ArrowRight size={13} />
          </button>
        </div>
      </div>

      <div className="quick-actions">
        <button type="button" onClick={() => onQuickAction("Brief my day")}>
          <Sparkles size={13} /> Brief my day
        </button>

        <button type="button" onClick={() => onQuickAction("Start focus mode")}>
          <Zap size={13} /> Start focus mode
        </button>

        <button
          type="button"
          onClick={() => onQuickAction("Summarize my inbox")}
        >
          <Mail size={13} /> Summarize my inbox
        </button>

        <button type="button" onClick={() => onQuickAction("Create a task")}>
          <span>＋</span> Create a task
        </button>
      </div>

      <form className="composer" onSubmit={submit}>
        <div className="composer-top">
          <Waves size={17} />

          <input
            value={message}
            onChange={(event) => onMessageChange(event.target.value)}
            placeholder={'Ask anything, or say “Hey Mona”…'}
            aria-label="Message MONA"
            disabled={isLoading || isRecording}
          />

          <kbd>⌘ K</kbd>
        </div>

        <div className="composer-bottom">
          <button
            type="button"
            className="composer-icon"
            aria-label="Attach file"
          >
            <Paperclip size={16} />
          </button>

          <button type="button" className="model-select">
            MONA 0.1 <ChevronDown size={12} />
          </button>

          <span className="composer-spacer" />

          <button
            type="button"
            className={`composer-icon mic-button ${isRecording ? "recording" : ""}`}
            aria-label={isRecording ? "Stop recording" : "Start recording"}
            aria-pressed={isRecording}
            onClick={onToggleRecording}
            disabled={isLoading}
            title={isRecording ? "Stop recording" : "Start voice input"}
          >
            {isRecording ? <MicOff size={17} /> : <Mic size={17} />}
          </button>

          <button
            type="submit"
            className="send-button"
            aria-label="Send message"
            disabled={!message.trim() || isLoading || isRecording}
          >
            <ArrowUp size={19} />
          </button>
        </div>
      </form>

      <div className="composer-hint">
        <span>PRIVATE BY DESIGN. ALWAYS UNDER YOUR CONTROL.</span>
        <span>
          {isRecording
            ? "CLICK MICROPHONE TO STOP"
            : "CLICK MICROPHONE TO TALK"}
        </span>
      </div>
    </section>
  );
}