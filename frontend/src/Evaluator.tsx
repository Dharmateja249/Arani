import { useCallback, useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";
import { SessionError, sessionRequest } from "./session";
import type { Session } from "./session";

type Command = NonNullable<Parameters<typeof sessionRequest>[1]>;

export function Evaluator() {
  const [session, setSession] = useState<Session>();
  const [busy, setBusy] = useState(true);
  const [status, setStatus] = useState("Checking for an active session.");
  const [error, setError] = useState("");
  const [selected, setSelected] = useState("");
  const [invalidEntry, setInvalidEntry] = useState(false);
  const generation = useRef(0);
  const request = useRef<AbortController>(undefined);
  const channel = useRef<BroadcastChannel>(undefined);
  const errorSummary = useRef<HTMLParagraphElement>(null);
  const actorHeading = useRef<HTMLHeadingElement>(null);
  const entryField = useRef<HTMLInputElement>(null);
  const focusActor = useRef(false);

  const refresh = useCallback(async (command?: Command) => {
    const id = ++generation.current;
    request.current?.abort();
    const controller = new AbortController();
    request.current = controller;
    setSession(undefined);
    setSelected("");
    setBusy(true);
    setError("");
    setInvalidEntry(false);
    setStatus(command ? "Updating the evaluator session." : "Checking for an active session.");
    const current = () => generation.current === id && !controller.signal.aborted;
    const read = async () => sessionRequest(controller.signal);
    try {
      if (command) {
        await sessionRequest(controller.signal, command);
        if (!current()) return;
        channel.current?.postMessage("session-changed");
        if (command.path === "/logout") {
          const latest = await read().catch(() => undefined);
          if (current()) {
            setStatus(latest ? "Another tab changed the active session. Refresh to continue." : "Signed out.");
          }
          return;
        }
        focusActor.current = true;
      }
      const latest = await read();
      if (current()) {
        setSession(latest);
        setStatus(latest ? "Evaluator session active." : "Enter your operator-issued credential.");
      }
    } catch (problem) {
      if (!current()) return;
      const code = problem instanceof SessionError ? problem.status : 0;
      if (!command && code === 401) {
        setStatus("Enter an operator-issued credential to start or reenter.");
        return;
      }
      if (command?.path === "/bootstrap" && code === 401) {
        setInvalidEntry(true);
        setError("That entry credential is unavailable. Ask the operator for a fresh entry.");
        setStatus("");
        return;
      }
      if (command) {
        try {
          const latest = await read();
          if (current()) setSession(latest);
        } catch {
          // An unavailable context stays hidden. The action is never replayed.
        }
      }
      if (current()) {
        setStatus("");
        setError(command
          ? "The request could not be confirmed. Review the current actor before trying again, or ask the operator to reenter."
          : "The session is unavailable. Try refreshing or ask the operator for help.");
      }
    } finally {
      if (current()) setBusy(false);
    }
  }, []);

  useEffect(() => {
    const sync = () => { void refresh(); };
    if ("BroadcastChannel" in window) {
      const scope = new BroadcastChannel("arani-evaluator-session");
      channel.current = scope;
      scope.onmessage = (event) => { if (event.data === "session-changed") sync(); };
    }
    const onVisible = () => { if (document.visibilityState === "visible") sync(); };
    document.addEventListener("visibilitychange", onVisible);
    window.addEventListener("pageshow", sync);
    sync();
    return () => {
      ++generation.current;
      request.current?.abort();
      channel.current?.close();
      channel.current = undefined;
      document.removeEventListener("visibilitychange", onVisible);
      window.removeEventListener("pageshow", sync);
    };
  }, [refresh]);

  useEffect(() => {
    if (!session) return;
    const timer = window.setTimeout(() => { void refresh(); },
      Math.max(1000, Date.parse(session.expires_at) - Date.now()));
    return () => window.clearTimeout(timer);
  }, [session, refresh]);

  useEffect(() => {
    if (error) errorSummary.current?.focus();
    else if (session && focusActor.current) {
      focusActor.current = false;
      actorHeading.current?.focus();
    } else if (!session && status === "Signed out.") entryField.current?.focus();
  }, [error, session, status, busy]);

  function enter(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy || !entryField.current) return;
    const value = entryField.current.value.trim();
    entryField.current.value = "";
    void refresh({ path: "/bootstrap", body: { bootstrap_credential: value } });
  }

  function switchActor(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!session || !selected || busy) return;
    void refresh({ path: "/switch", body: { target_actor_id: selected }, csrf: session.csrf_token });
  }

  return (
    <section className="intro evaluator" aria-labelledby="evaluator-title">
      <h1 id="evaluator-title">Evaluator entry</h1>
      <p className="classification">Fictional demo</p>
      <p role="status" aria-live="polite">{status}</p>
      {error && <p className="entry-error" id="entry-error" ref={errorSummary} tabIndex={-1} role="alert">{error}</p>}
      {session ? (
        <>
          <h2 tabIndex={-1} ref={actorHeading}>{session.actor_label}</h2>
          <p>Session expires at <time dateTime={session.expires_at}>{new Date(session.expires_at).toLocaleTimeString()}</time>.</p>
          <form onSubmit={switchActor}>
            <label htmlFor="actor">Switch fictional actor</label>
            <select id="actor" required value={selected} onChange={(event) => setSelected(event.target.value)}>
              <option value="">Choose an actor</option>
              {session.permitted_switch_targets.filter((actor) => actor.actor_id !== session.actor_id)
                .map((actor) => <option value={actor.actor_id} key={actor.actor_id}>{actor.label}</option>)}
            </select>
            <button type="submit" disabled={!selected || busy}>Switch actor</button>
          </form>
          <button type="button" onClick={() => void refresh({ path: "/logout", csrf: session.csrf_token })}>Sign out</button>
        </>
      ) : (
        <form onSubmit={enter}>
          <label htmlFor="entry-credential">One-use entry credential</label>
          <input id="entry-credential" ref={entryField} type="password" autoComplete="off" spellCheck={false}
            maxLength={128} required disabled={busy} aria-invalid={invalidEntry || undefined}
            aria-describedby={invalidEntry ? "entry-error" : undefined} />
          <button type="submit" disabled={busy}>Enter demo</button>
        </form>
      )}
    </section>
  );
}
