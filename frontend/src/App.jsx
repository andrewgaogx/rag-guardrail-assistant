import { useState } from "react";

const CITATION_GROUP = /(\[#\d+(?:\s*,\s*#\d+)*\])/;

function AnswerText({ text }) {
  return text.split(CITATION_GROUP).map((part, i) => {
    if (i % 2 === 0) return <span key={i}>{part}</span>;
    const ids = part.match(/\d+/g);
    return ids.map(id => (
      <a key={`${i}-${id}`} href={`#source-${id}`} style={{ marginLeft: 2 }}>[{id}]</a>
    ));
  });
}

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
          <div style={{ padding: 12, whiteSpace: "pre-wrap", background: result.refused ? "#fff3cd" : "#f1f5f9" }}>
            <AnswerText text={result.answer} />
          </div>
          {result.citations?.length > 0 && (
            <div style={{ marginTop: 12, fontSize: 13 }}>
              <strong>Sources</strong>
              {result.citations.map(c => (
                <details key={c.id} id={`source-${c.id}`} style={{ marginTop: 6 }}>
                  <summary>[{c.id}] {c.source} · chunk {c.chunk_index}</summary>
                  <p style={{ color: "#666", whiteSpace: "pre-wrap" }}>{c.text}</p>
                </details>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
