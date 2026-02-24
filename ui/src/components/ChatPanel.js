import React, { useState } from "react";
import { askQuestion } from "../api";

function ChatPanel() {
  const [query, setQuery] = useState("");
  const [response, setResponse] = useState("");

  const sendQuestion = async () => {
    const res = await askQuestion(query, "user1");
    setResponse(res.data.answer);
  };

  return (
    <div>
      <h2>AI Chat</h2>
      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Ask something..."
      />
      <button onClick={sendQuestion}>Ask</button>

      <p><b>Answer:</b> {response}</p>
    </div>
  );
}

export default ChatPanel;