#!/usr/bin/env python3
"""The organization profile's release line, and a check of its links.

  profile_release.py update <tag> <YYYY-MM-DD> [--readme profile/README.md] [--allow-rollback]
  profile_release.py links [--readme profile/README.md]

`update` rewrites only the block between `<!-- fission-release:begin ... -->`
and `<!-- fission-release:end -->`; it writes nothing when the block already
names the release, and refuses an older release unless --allow-rollback.

`links` fetches every http(s) link and image in the README. A broken link to
Fission's own sites, repositories or releases fails; a broken third-party link
(chat, sponsorship, badges) is reported as a warning, since those services
often refuse automated requests.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO = "https://github.com/fission-systems/Fission"
DOCS = "https://docs.fission-systems.dev"
BADGE = "https://img.shields.io/github/v/release/fission-systems/Fission?sort=semver&label=release"
TAG = re.compile(r"^v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
BLOCK = re.compile(r"<!-- fission-release:begin (\S+) [^\n]*-->\n.*?<!-- fission-release:end -->\n", re.S)
URL = re.compile(r"""https?://[^\s"'<>)\]]+""")
FIRST_PARTY = re.compile(
    r"^https://(([a-z]+\.)?fission-systems\.dev|github\.com/fission-systems/|raw\.githubusercontent\.com/fission-systems/)"
)


def version_key(tag: str) -> tuple[int, int, int]:
    m = TAG.match(tag)
    if not m:
        raise SystemExit(f"not a final release tag: {tag!r}")
    return tuple(int(g) for g in m.groups())


def block(tag: str, date: str) -> str:
    return (
        f"<!-- fission-release:begin {tag} (scripts/profile_release.py writes this block) -->\n"
        f"[![Latest release]({BADGE})]({REPO}/releases/latest) "
        f"Current release: **[{tag}]({REPO}/releases/tag/{tag})** ({date}) · "
        f"[release notes]({DOCS}/changelog/{tag}/) · "
        f"[checksums]({REPO}/releases/download/{tag}/SHA256SUMS)\n"
        f"<!-- fission-release:end -->\n"
    )


def update(text: str, tag: str, date: str, allow_rollback: bool = False) -> str:
    version_key(tag)
    if not DATE.match(date):
        raise SystemExit(f"not a YYYY-MM-DD date: {date!r}")
    found = BLOCK.findall(text)
    if len(found) != 1:
        raise SystemExit(f"expected one fission-release block, found {len(found)}")
    if version_key(found[0]) > version_key(tag) and not allow_rollback:
        raise SystemExit(f"the profile shows {found[0]}, newer than {tag}; pass --allow-rollback to go back")
    return BLOCK.sub(lambda _m: block(tag, date), text)


def links(text: str) -> list[str]:
    seen = []
    for url in URL.findall(text):
        url = url.rstrip(".,")
        if url not in seen:
            seen.append(url)
    return seen


def fetch(url: str) -> int:
    req = urllib.request.Request(url, headers={"User-Agent": "fission-profile-link-check"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:  # noqa: S310 (links from our own README)
                return r.status
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                return e.code
            status = e.code
        except (urllib.error.URLError, TimeoutError):
            status = 0
        time.sleep(5 * (attempt + 1))
    return status


def check_links(text: str) -> int:
    failed = 0
    for url in links(text):
        status = fetch(url)
        if 200 <= status < 400:
            print(f"ok   {status} {url}")
        elif FIRST_PARTY.match(url):
            failed += 1
            print(f"::error title=Broken profile link::{url} answered {status or 'no response'}")
        else:
            print(f"::warning title=Third-party profile link::{url} answered {status or 'no response'}")
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    u = sub.add_parser("update")
    u.add_argument("tag")
    u.add_argument("date")
    u.add_argument("--allow-rollback", action="store_true")
    u.add_argument("--readme", default="profile/README.md")
    k = sub.add_parser("links")
    k.add_argument("--readme", default="profile/README.md")
    args = ap.parse_args(argv)
    path = Path(args.readme)
    text = path.read_text(encoding="utf-8")
    if args.cmd == "links":
        return check_links(text)
    new = update(text, args.tag, args.date, args.allow_rollback)
    if new != text:
        path.write_text(new, encoding="utf-8")
        print(f"{path}: {args.tag} ({args.date})")
    else:
        print(f"{path}: already {args.tag}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
