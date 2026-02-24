import React from "react";
import ChatPanel from "./components/ChatPanel";
import MemoryTable from "./components/Memorypanel";
import SystemStats from "./components/stats";

function App() {
  return (
    <div>
      <h1>AI Brain Research Dashboard</h1>

      <ChatPanel />
      <SystemStats />
      <MemoryTable />
    </div>
  );
}

export default App;