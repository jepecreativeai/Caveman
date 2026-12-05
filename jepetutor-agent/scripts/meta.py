#!/usr/bin/env python3
"""CLI kecil untuk Threads API dan Facebook Pages API (stdlib saja).

Token:
  - Utama: disuntikkan oleh proxy lingkungan Claude (network secret untuk
    graph.threads.net / graph.facebook.com), jadi skrip tidak memegang token.
  - Cadangan: variabel lingkungan THREADS_TOKEN / FB_PAGE_TOKEN; kalau ada,
    dikirim sebagai parameter access_token.

Contoh:
  python3 meta.py threads-me
  python3 meta.py threads-thread --parts "utama" "lanjutan 1" "lanjutan 2"
  python3 meta.py threads-thread --file post.json --only-main
  python3 meta.py threads-reply --reply-to 1789... --parts "lanjutan 1"
  python3 meta.py threads-insights 1789...
  python3 meta.py fb-post --page-id 123 --text "halo" [--schedule 2026-12-06T19:30:00+07:00]
  python3 meta.py fb-comment 123_456 --text "lanjutan"
  python3 meta.py fb-insights 123_456
Tambahkan --dry-run untuk melihat request tanpa mengirim.
"""
import argparse
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

THREADS = "https://graph.threads.net/v1.0"
FB = "https://graph.facebook.com/v25.0"
MAX_CHARS = 500
DRY = False


class ApiError(RuntimeError):
    pass


def _token_for(url):
    if url.startswith(THREADS):
        return os.environ.get("THREADS_TOKEN")
    if url.startswith(FB):
        return os.environ.get("FB_PAGE_TOKEN")
    return None


def call(method, url, params=None, retries=2):
    params = {k: v for k, v in (params or {}).items() if v is not None}
    tok = _token_for(url)
    if tok:
        params["access_token"] = tok
    data = None
    if method == "GET":
        if params:
            url = url + "?" + urllib.parse.urlencode(params)
    else:
        data = urllib.parse.urlencode(params).encode()
    if DRY:
        shown = {k: ("***" if k == "access_token" else v) for k, v in params.items()}
        print(json.dumps({"dry_run": True, "method": method, "url": url.split("?")[0], "params": shown}, ensure_ascii=False))
        return {"id": f"DRY{int(time.time()*1000) % 100000}", "permalink": "https://www.threads.com/dry-run"}
    req = urllib.request.Request(url, data=data, method=method)
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")
            if e.code >= 500 and attempt < retries:
                time.sleep(3 * (attempt + 1))
                continue
            raise ApiError(f"HTTP {e.code} {url.split('?')[0]}: {body[:500]}")
        except urllib.error.URLError as e:
            if attempt < retries:
                time.sleep(3 * (attempt + 1))
                continue
            raise ApiError(f"Jaringan gagal ke {url.split('?')[0]}: {e.reason}")


def check_len(parts):
    for i, p in enumerate(parts):
        if not p.strip():
            raise ApiError(f"Bagian {i+1} kosong")
        if len(p) > MAX_CHARS:
            raise ApiError(f"Bagian {i+1} {len(p)} karakter (> {MAX_CHARS})")


# ---------- Threads ----------

def threads_publish_text(text, reply_to=None):
    c = call("POST", f"{THREADS}/me/threads", {"media_type": "TEXT", "text": text, "reply_to_id": reply_to})
    cid = c["id"]
    # Teks biasanya langsung siap; cek status singkat bila perlu.
    for wait in (0, 2, 5, 10):
        if wait:
            time.sleep(wait)
        try:
            return call("POST", f"{THREADS}/me/threads_publish", {"creation_id": cid})["id"]
        except ApiError as e:
            last = e
            if DRY:
                raise
    raise last


def threads_permalink(media_id):
    try:
        return call("GET", f"{THREADS}/{media_id}", {"fields": "permalink"}).get("permalink")
    except ApiError:
        return None


def threads_chain(parts, reply_to=None, gap=4):
    """Terbitkan bagian-bagian berurutan; tiap bagian membalas bagian sebelumnya."""
    check_len(parts)
    ids = []
    parent = reply_to
    for i, p in enumerate(parts):
        mid = threads_publish_text(p, reply_to=parent)
        ids.append(mid)
        parent = mid
        if i < len(parts) - 1 and not DRY:
            time.sleep(gap)
    return ids


def threads_insights(media_id):
    r = call("GET", f"{THREADS}/{media_id}/insights", {"metric": "views,likes,replies,reposts,quotes,shares"})
    out = {}
    for m in r.get("data", []):
        vals = m.get("values") or [{}]
        out[m["name"]] = m.get("total_value", {}).get("value", vals[0].get("value", 0))
    return out


# ---------- Facebook Page ----------

def to_unix(iso):
    return int(dt.datetime.fromisoformat(iso).timestamp())


def fb_post(page_id, text, schedule=None):
    params = {"message": text}
    if schedule:
        params.update({"published": "false", "scheduled_publish_time": to_unix(schedule)})
    r = call("POST", f"{FB}/{page_id}/feed", params)
    return r["id"]


def fb_comment(post_id, text):
    return call("POST", f"{FB}/{post_id}/comments", {"message": text})["id"]


def fb_permalink(post_id):
    try:
        return call("GET", f"{FB}/{post_id}", {"fields": "permalink_url"}).get("permalink_url")
    except ApiError:
        return None


def fb_insights(post_id):
    r = call("GET", f"{FB}/{post_id}", {"fields": "shares,comments.summary(true).limit(0),reactions.summary(true).limit(0)"})
    out = {
        "likes": r.get("reactions", {}).get("summary", {}).get("total_count", 0),
        "replies": r.get("comments", {}).get("summary", {}).get("total_count", 0),
        "shares": r.get("shares", {}).get("count", 0),
    }
    # Metrik tayangan berubah-ubah nama di versi Graph API; coba satu per satu.
    for metric in ("post_media_view", "post_impressions_unique", "post_impressions"):
        try:
            v = call("GET", f"{FB}/{post_id}/insights", {"metric": metric}, retries=0)
            data = v.get("data") or []
            if data:
                out["views"] = (data[0].get("values") or [{}])[0].get("value", 0)
                break
        except ApiError:
            continue
    return out


# ---------- CLI ----------

def load_parts(a):
    if a.file:
        with open(a.file, encoding="utf-8") as f:
            d = json.load(f)
        parts = d["parts"] if isinstance(d, dict) else d
    else:
        parts = a.parts or []
    if getattr(a, "only_main", False):
        parts = parts[:1]
    if getattr(a, "skip_main", False):
        parts = parts[1:]
    return parts


def main(argv=None):
    global DRY
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("threads-me")
    t = sub.add_parser("threads-thread")
    t.add_argument("--parts", nargs="+")
    t.add_argument("--file")
    t.add_argument("--only-main", action="store_true")
    r = sub.add_parser("threads-reply")
    r.add_argument("--reply-to", required=True)
    r.add_argument("--parts", nargs="+")
    r.add_argument("--file")
    r.add_argument("--skip-main", action="store_true", help="lewati parts[0] dari file")
    i = sub.add_parser("threads-insights")
    i.add_argument("ids", nargs="+")
    f = sub.add_parser("fb-post")
    f.add_argument("--page-id", required=True)
    f.add_argument("--text", required=True)
    f.add_argument("--schedule")
    c = sub.add_parser("fb-comment")
    c.add_argument("post_id")
    c.add_argument("--text", required=True)
    fi = sub.add_parser("fb-insights")
    fi.add_argument("ids", nargs="+")
    sub.add_parser("check")

    a = ap.parse_args(argv)
    DRY = a.dry_run
    try:
        if a.cmd == "threads-me":
            out = call("GET", f"{THREADS}/me", {"fields": "id,username,name"})
        elif a.cmd == "threads-thread":
            ids = threads_chain(load_parts(a))
            out = {"ids": ids, "permalink": threads_permalink(ids[0])}
        elif a.cmd == "threads-reply":
            ids = threads_chain(load_parts(a), reply_to=a.reply_to)
            out = {"ids": ids}
        elif a.cmd == "threads-insights":
            out = {m: threads_insights(m) for m in a.ids}
        elif a.cmd == "fb-post":
            pid = fb_post(a.page_id, a.text, a.schedule)
            out = {"id": pid, "permalink": None if a.schedule else fb_permalink(pid)}
        elif a.cmd == "fb-comment":
            out = {"id": fb_comment(a.post_id, a.text)}
        elif a.cmd == "fb-insights":
            out = {p: fb_insights(p) for p in a.ids}
        elif a.cmd == "check":
            out = {}
            for name, url, fields in (("threads", f"{THREADS}/me", "id,username"), ("facebook", f"{FB}/me", "id,name")):
                try:
                    out[name] = {"ok": True, **call("GET", url, {"fields": fields}, retries=0)}
                except ApiError as e:
                    out[name] = {"ok": False, "error": str(e)}
    except ApiError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        return 1
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
