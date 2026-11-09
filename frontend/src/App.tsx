import { useState } from "react";

import Sidebar from "./components/Sidebar";
import Topbar from "./components/Topbar";
import NeuralCore from "./components/NeuralCore";
import AssistantPanel from "./components/AssistantPanel";
import RightPanel from "./components/RightPanel";
import StatusBar from "./components/StatusBar";

import { useAssistant } from "./hooks/useAssistant";

import "./styles/dashboard.css";

export default function App() {
  const [activeNav, setActiveNav] = useState("Command center");

  const assistant = useAssistant();

  return (
    <div className="app-shell">
      <Sidebar
        activeNav={activeNav}
        onNavigate={setActiveNav}
      />

      <main className="main-column">
        <Topbar />

        <div className="workspace">
          <div className="workspace-heading">
            <div>
              <div className="eyebrow mobile-eyebrow">
                PERSONAL INTELLIGENCE / WORKSPACE
              </div>

              <h1>
                Good morning, <span>Alex.</span>
              </h1>

              <p>
                A clear mind. A head start. I'm ready when you are.
              </p>
            </div>

            <div className="awaiting">
              <span className="status-dot" />
              {assistant.isLoading ? "PROCESSING REQUEST" : "AWAITING COMMAND"}
            </div>
          </div>

          <NeuralCore />

          <AssistantPanel
            messages={assistant.messages}
            message={assistant.message}
            isLoading={assistant.isLoading}
            isRecording={assistant.isRecording}
            onMessageChange={assistant.setMessage}
            onSend={assistant.sendMessage}
            onQuickAction={assistant.setMessage}
            onToggleRecording={assistant.toggleRecording}
          />
        </div>

        <StatusBar />
      </main>

      <RightPanel />
    </div>
  );
}
