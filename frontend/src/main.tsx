import { createRoot } from "react-dom/client";
import "./styles.css";
import { Evaluator } from "./Evaluator";

const isAbout = window.location.pathname === "/about";
const isEntry = window.location.pathname === "/entry";
const wordmark = "Arani";
document.title = isEntry ? "Evaluator entry · Arani" : isAbout ? "About Arani" : wordmark;

function App() {
  return (
    <>
      <a className="skip-link" href="#main">Skip to content</a>
      <header className="site-header">
        <div className="container header-content">
          <a className="wordmark" href="/" aria-label="Arani home">{wordmark}</a>
          <nav aria-label="Primary">
            <a href="/entry" aria-current={isEntry ? "page" : undefined}>Evaluator entry</a>
            <a href="/about" aria-current={isAbout ? "page" : undefined}>About Arani</a>
          </nav>
        </div>
      </header>
      <main className="container" id="main" tabIndex={-1}>
        {isEntry ? <Evaluator /> : <div className="intro">
          <h1>{isAbout ? "About Arani" : "Ignite what you know."}</h1>
          <p>
            {isAbout
              ? "Arani explores how students can connect academic knowledge with problems from businesses and communities."
              : "Bring what you learn into problems that matter to businesses and communities."}
          </p>
          <p className="status">Local foundation preview. Project workflows are pending.</p>
        </div>}
      </main>
    </>
  );
}

createRoot(document.getElementById("root")!).render(<App />);
