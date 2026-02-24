import React, { useEffect, useState } from "react";
import { getStats } from "../api";

function SystemStats() {
  const [stats, setStats] = useState({});

  useEffect(() => {
    async function loadStats() {
      const res = await getStats();
      setStats(res.data);
    }
    loadStats();
  }, []);

  return (
    <div>
      <h2>System Stats</h2>
      <p>Total Vectors: {stats.total_vectors}</p>
      <p>Dimension: {stats.dimension}</p>
    </div>
  );
}

export default SystemStats;