#!/usr/bin/env python3
"""Publish a local folder to a GitHub repo through the REST API (no git remote needed).

Useful where the sandbox owns no git remote: creates the repo if it is missing,
then writes every tracked file as one commit on main with the Git Data API.

Usage:
    python3 scripts/publish_repo.py <folder> <owner/repo> <token-file> [--private]

Creates the repo if missing, then writes every tracked file as one commit on
main using the Git Data API. Prints the repo URL and the commit sha. Never
prints the token.
"""
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"


def call(method, path, token, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header("Authorization", "token " + token)
    req.add_header("Accept", "application/vnd.github+json")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode()
            return resp.status, (json.loads(body) if body.strip() else {})
    except urllib.error.HTTPError as err:
        body = err.read().decode()
        try:
            return err.code, json.loads(body)
        except json.JSONDecodeError:
            return err.code, {"message": body}


def tracked_files(folder):
    out = subprocess.run(["git", "ls-files"], cwd=folder, capture_output=True, text=True)
    files = [line for line in out.stdout.splitlines() if line.strip()]
    if not files:
        for root, dirs, names in os.walk(folder):
            dirs[:] = [d for d in dirs if d != ".git"]
            for name in names:
                files.append(os.path.relpath(os.path.join(root, name), folder))
    return sorted(files)


def main():
    folder, slug, token_file = sys.argv[1], sys.argv[2], sys.argv[3]
    private = "--private" in sys.argv
    with open(token_file) as handle:
        token = handle.read().strip()
    owner, repo = slug.split("/")

    status, info = call("GET", f"/repos/{slug}", token)
    if status == 404:
        payload = {"name": repo, "private": private,
                   "description": "TITAN growth: research first with links, three named practitioners "
                                  "debate, one decision in a fixed 5H shape ending in what to do today."}
        status, info = call("POST", "/user/repos", token, payload)
        if status not in (200, 201):
            print("repo create failed:", status, info.get("message"))
            return 1
        print("created:", info["html_url"])
    else:
        print("exists:", info.get("html_url"), "private =", info.get("private"))


    status, ref = call("GET", f"/repos/{slug}/git/ref/heads/main", token)
    if status != 200:
        seed = base64.b64encode(b"# titan-growth\n").decode()
        status, seeded = call("PUT", f"/repos/{slug}/contents/README.md", token,
                              {"message": "init", "content": seed})
        if status not in (200, 201):
            print("seed failed:", status, seeded.get("message"))
            return 1
        parent = seeded["commit"]["sha"]
    else:
        parent = ref["object"]["sha"]

    tree = []
    for path in tracked_files(folder):
        with open(os.path.join(folder, path), "rb") as handle:
            content = base64.b64encode(handle.read()).decode()
        status, blob = call("POST", f"/repos/{slug}/git/blobs", token,
                            {"content": content, "encoding": "base64"})
        if status not in (200, 201):
            print("blob failed:", path, status, blob.get("message"))
            return 1
        tree.append({"path": path, "mode": "100644", "type": "blob", "sha": blob["sha"]})

    status, new_tree = call("POST", f"/repos/{slug}/git/trees", token, {"tree": tree})
    if status not in (200, 201):
        print("tree failed:", status, new_tree.get("message"))
        return 1

    message = ("TITAN growth: research-first, three-seat debate, one decision\n\n"
               "One skill that turns any business, offer, pricing, marketing or content question\n"
               "into a single decision: live research with links first, three named practitioners\n"
               "arguing from their own published principles, the real disagreement kept and the\n"
               "loser named, then a fixed 5H answer ending in three steps for today.\n\n"
               "Seven reference files, three runnable Python scripts and one worked run end to end.")
    status, commit = call("POST", f"/repos/{slug}/git/commits", token,
                          {"message": message, "tree": new_tree["sha"], "parents": [parent]})
    if status not in (200, 201):
        print("commit failed:", status, commit.get("message"))
        return 1

    status, ref = call("POST", f"/repos/{slug}/git/refs", token,
                       {"ref": "refs/heads/main", "sha": commit["sha"]})
    if status not in (200, 201):
        status, ref = call("PATCH", f"/repos/{slug}/git/refs/heads/main", token,
                           {"sha": commit["sha"], "force": True})
    if status not in (200, 201):
        print("ref failed:", status, ref.get("message"))
        return 1

    print("commit:", commit["sha"][:7], "files:", len(tree))
    print("url:", info.get("html_url"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
