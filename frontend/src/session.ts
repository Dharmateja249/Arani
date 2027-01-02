export type Session = {
  actor_id: string;
  actor_label: string;
  actor_kind: "evaluator" | "student" | "owner" | "academic" | "curator";
  synthetic: true;
  permitted_switch_targets: { actor_id: string; label: string }[];
  expires_at: string;
  csrf_token: string;
};

export class SessionError extends Error {
  constructor(readonly status: number) {
    super("Session request failed");
  }
}

export async function sessionRequest(
  signal: AbortSignal,
  command?: { path: "/bootstrap" | "/switch" | "/logout"; body?: object; csrf?: string },
): Promise<Session | undefined> {
  const headers = new Headers({ "X-Arani-Client": "browser" });
  if (command?.body) headers.set("Content-Type", "application/json");
  if (command?.csrf) headers.set("X-CSRF-Token", command.csrf);
  const response = await fetch("/api/v1/session" + (command?.path ?? ""), {
    method: command ? "POST" : "GET",
    headers,
    body: command?.body ? JSON.stringify(command.body) : undefined,
    credentials: "same-origin",
    cache: "no-store",
    redirect: "error",
    signal: AbortSignal.any([signal, AbortSignal.timeout(1250)]),
  });
  if (!response.ok) throw new SessionError(response.status);
  return response.status === 204 ? undefined : await response.json() as Session;
}
