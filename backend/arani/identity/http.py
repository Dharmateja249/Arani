"""The four same-origin evaluator session routes."""

import json
from time import monotonic
from uuid import UUID

from fastapi import FastAPI, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse, Response

from .policy import COOKIE, exact_origin
from .service import Rejected, unauthorized

PREFIX = "/api/v1/session"
MAX_BODY = 64 * 1024


def cookie_value(request):
    matches = [
        part.strip().partition("=")[2]
        for line in request.headers.getlist("cookie")
        for part in line.split(";")
        if part.strip().partition("=")[0] == COOKIE
    ]
    if len(matches) != 1:
        raise unauthorized()
    return matches[0]


def browser(request, *, write):
    if not exact_origin(request.headers.getlist("origin"), required=write):
        raise Rejected(403, "csrf_rejected")
    fetch_site = request.headers.getlist("sec-fetch-site")
    if fetch_site not in ([], ["same-origin"]):
        raise Rejected(403, "csrf_rejected")
    if not write and request.headers.getlist("x-arani-client") != ["browser"]:
        raise Rejected(403, "action_forbidden")
    if request.url.query:
        raise Rejected(400, "malformed_request")


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON field")
    return result


async def exact_body(request, name=None):
    if name is not None:
        content = request.headers.getlist("content-type")
        media = content[0].lower().split(";") if len(content) == 1 else []
        if (
            not media or media[0].strip() != "application/json"
            or len(media) > 2 or (len(media) == 2 and media[1].strip() not in ('charset=utf-8', 'charset="utf-8"'))
            or request.headers.getlist("content-encoding") not in ([], ["identity"])
        ):
            raise Rejected(415, "unsupported_media")
    buf = bytearray()
    async for chunk in request.stream():
        if len(buf) + len(chunk) > MAX_BODY:
            raise Rejected(413, "request_too_large")
        if name is None and chunk:
            raise Rejected(400, "malformed_request")
        buf.extend(chunk)
    if name is None:
        return None
    try:
        payload = json.loads(buf.decode("utf-8"), object_pairs_hook=unique_fields)
    except (ValueError, RecursionError):
        raise Rejected(400, "malformed_request") from None
    if not isinstance(payload, dict) or set(payload) != {name} or not isinstance(payload[name], str):
        raise Rejected(422, "invalid_fields")
    return payload[name]


def csrf_header(request):
    values = request.headers.getlist("x-csrf-token")
    if len(values) != 1:
        raise Rejected(403, "csrf_rejected")
    return values[0]


def session_response(result, status):
    response = JSONResponse(result.view, status_code=status)
    response.set_cookie(COOKIE, result.cookie, secure=True, httponly=True, samesite="strict", path="/")
    return response


def register(app: FastAPI):
    from ..app import problem

    @app.exception_handler(Rejected)
    async def reject(request: Request, exc: Rejected):
        return problem(request, exc.status, exc.code)

    @app.post(PREFIX + "/bootstrap")
    async def enter(request: Request):
        deadline = monotonic() + 0.6
        browser(request, write=True)
        value = await exact_body(request, "bootstrap_credential")
        if len(value) > 128:
            raise Rejected(422, "invalid_fields")
        result = await run_in_threadpool(
            app.state.identity.bootstrap, value, UUID(request.state.request_id), deadline
        )
        return session_response(result, 201)

    @app.get(PREFIX)
    async def current(request: Request):
        deadline = monotonic() + 0.6
        browser(request, write=False)
        await exact_body(request)
        view = await run_in_threadpool(app.state.identity.current, cookie_value(request), deadline)
        return JSONResponse(view)

    @app.post(PREFIX + "/switch")
    async def switch(request: Request):
        deadline = monotonic() + 0.6
        browser(request, write=True)
        cookie = cookie_value(request)
        csrf = csrf_header(request)
        raw = await exact_body(request, "target_actor_id")
        try:
            actor = UUID(raw)
        except ValueError:
            raise Rejected(422, "invalid_fields") from None
        result = await run_in_threadpool(
            app.state.identity.change, cookie, csrf, UUID(request.state.request_id), deadline, target=actor
        )
        return session_response(result, 200)

    @app.post(PREFIX + "/logout")
    async def logout(request: Request):
        deadline = monotonic() + 0.6
        browser(request, write=True)
        cookie = cookie_value(request)
        csrf = csrf_header(request)
        await exact_body(request)
        await run_in_threadpool(app.state.identity.change, cookie, csrf, UUID(request.state.request_id), deadline)
        response = Response(status_code=204)
        response.delete_cookie(COOKIE, secure=True, httponly=True, samesite="strict", path="/")
        return response
