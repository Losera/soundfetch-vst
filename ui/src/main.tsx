import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

function App() {
  return (
    <main>
      <header>
        <span className="eyebrow">SOUNDFETCH</span>
        <h1>Find the sound you meant.</h1>
        <p>Deterministic provider search with reviewable AI assistance.</p>
      </header>
      <section aria-label="Search">
        <input aria-label="Sample description" placeholder="Dusty one-shot kick…" />
        <button type="button" disabled>Search foundation</button>
      </section>
      <footer>The helper connection will appear here in the first vertical slice.</footer>
    </main>
  );
}

const root = document.getElementById("root");
if (!root) throw new Error("missing UI root");
createRoot(root).render(<StrictMode><App /></StrictMode>);
