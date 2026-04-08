import Link from "next/link";

export default function Home() {
  return (
    <main style={{ minHeight: "100vh", display: "grid", placeItems: "center", padding: 24 }}>
      <div style={{ maxWidth: 820, width: "100%", background: "#111827", border: "1px solid #243041", borderRadius: 20, padding: 32 }}>
        <h1 style={{ fontSize: 42, margin: "0 0 12px" }}>AgentOps Evaluation Platform</h1>
        <p style={{ fontSize: 18, lineHeight: 1.6, color: "#cbd5e1" }}>
          Monitor LLM workflows, inspect failures, run prompt A/B tests, and review retrieval quality.
        </p>
        <div style={{ display: "flex", gap: 12, marginTop: 24, flexWrap: "wrap" }}>
          <Link href="/dashboard" style={{ padding: "12px 18px", borderRadius: 12, background: "#2563eb", color: "white", textDecoration: "none" }}>Open Dashboard</Link>
          <a href="http://localhost:8000/docs" target="_blank" rel="noreferrer" style={{ padding: "12px 18px", borderRadius: 12, background: "#1f2937", color: "white", textDecoration: "none" }}>API Docs</a>
        </div>
      </div>
    </main>
  );
}
