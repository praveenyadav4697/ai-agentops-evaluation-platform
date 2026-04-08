"use client";

import { useEffect, useState } from "react";

type LogRow = {
  query_id: number;
  query: string;
  response: string;
  overall: number;
  faithfulness: number;
  relevance: number;
  failure_type: string;
  ab_variant?: string | null;
  latency_ms: number;
};

export default function Dashboard() {
  const [logs, setLogs] = useState<LogRow[]>([]);
  const [metrics, setMetrics] = useState<{ total_evaluations: number; average_overall: number; failure_rate: number } | null>(null);

  useEffect(() => {
    const base = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";
    fetch(`${base}/logs`).then(r => r.json()).then(setLogs).catch(() => setLogs([]));
    fetch(`${base}/metrics`).then(r => r.json()).then(setMetrics).catch(() => setMetrics(null));
  }, []);

  return (
    <main style={{ padding: 24 }}>
      <h1 style={{ fontSize: 32, marginBottom: 16 }}>Dashboard</h1>

      <section style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))", gap: 16, marginBottom: 24 }}>
        <Card label="Total evaluations" value={metrics?.total_evaluations ?? 0} />
        <Card label="Average score" value={(metrics?.average_overall ?? 0).toFixed(2)} />
        <Card label="Failure rate" value={((metrics?.failure_rate ?? 0) * 100).toFixed(1) + "%"} />
      </section>

      <div style={{ overflowX: "auto", border: "1px solid #223043", borderRadius: 16 }}>
        <table style={{ width: "100%", borderCollapse: "collapse", background: "#111827" }}>
          <thead>
            <tr style={{ textAlign: "left", background: "#0f172a" }}>
              <th style={th}>Query</th>
              <th style={th}>Response</th>
              <th style={th}>Score</th>
              <th style={th}>Failure</th>
              <th style={th}>Variant</th>
            </tr>
          </thead>
          <tbody>
            {logs.map((row) => (
              <tr key={row.query_id} style={{ borderTop: "1px solid #223043" }}>
                <td style={td}>{row.query}</td>
                <td style={td}>{row.response}</td>
                <td style={td}>{row.overall.toFixed(2)}</td>
                <td style={{ ...td, color: row.failure_type === "ok" ? "#22c55e" : "#f97316" }}>{row.failure_type}</td>
                <td style={td}>{row.ab_variant ?? "-"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </main>
  );
}

function Card({ label, value }: { label: string; value: string | number }) {
  return (
    <div style={{ background: "#111827", border: "1px solid #223043", borderRadius: 16, padding: 18 }}>
      <div style={{ color: "#94a3b8", marginBottom: 8 }}>{label}</div>
      <div style={{ fontSize: 28, fontWeight: 700 }}>{value}</div>
    </div>
  );
}

const th: React.CSSProperties = { padding: 12, color: "#cbd5e1", fontWeight: 600 };
const td: React.CSSProperties = { padding: 12, verticalAlign: "top", color: "#e5e7eb", maxWidth: 360 };
