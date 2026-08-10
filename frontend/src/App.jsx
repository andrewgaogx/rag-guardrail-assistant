import { useState } from "react";

export default function App() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState(null);
  const [status, setStatus] = useState("");

  async function upload(e) {
    const file = e.target.files[0];
    if (!file) return;
    setStatus("Uploading…");
    const form = new FormData();
    form.append("file", file);
    const r = await fetch("/api/upload", { method: "POST", body: form });
    const j = await r.json();
    setStatus(`Indexed ${j.chunks_added} chunks from ${j.filename}`);
  }

  async function ask() {
    setResult(null);
    const r = await fetch("/api/query", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });
    setResult(await r.json());
  }

  return (
    <div style={{ maxWidth: 640, margin: "40px auto", fontFamily: "system-ui" }}>
      <h2>RAG Guardrail Assistant</h2>
      <input type="file" onChange={upload} />
      <p style={{ color: "#666" }}>{status}</p>
      <textarea rows={3} style={{ width: "100%" }} value={question}
        onChange={e => setQuestion(e.target.value)} placeholder="Ask about your document…" />
      <button onClick={ask} disabled={!question}>Ask</button>
      {result && (
        <div style={{ marginTop: 20 }}>
          <div style={{ padding: 12, background: result.refused ? "#fff3cd" : "#f1f5f9" }}>
            {result.answer}
          </div>
          {result.citations?.length > 0 && (
            <p style={{ color: "#666", fontSize: 13 }}>
              Sources: {result.citations.map(c => c.source).join(", ")}
            </p>
          )}
        </div>
      )}
    </div>
  );
}
