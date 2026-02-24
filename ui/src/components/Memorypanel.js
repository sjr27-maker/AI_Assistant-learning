import React, { useEffect, useState } from "react";
import { getMemories } from "../api";

function MemoryTable() {
  const [memories, setMemories] = useState([]);

  useEffect(() => {
    async function loadMemories() {
      const res = await getMemories();
      setMemories(res.data);
    }
    loadMemories();
  }, []);

  return (
    <div>
      <h2>Stored Memories</h2>
      <table border="1">
        <thead>
          <tr>
            <th>User</th>
            <th>Content</th>
          </tr>
        </thead>
        <tbody>
          {memories.map((m, i) => (
            <tr key={i}>
              <td>{m.user_id}</td>
              <td>{m.content}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default MemoryTable;