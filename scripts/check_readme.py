#!/usr/bin/env python3
"""
Automated validator for awesome-codex-cli README.md and PR submissions.
Uses Python 3 standard library only (no third-party dependencies).
"""
import argparse
import base64
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

MIN_STARS = int(os.environ.get("MIN_STARS", "10"))
MAX_STALE_DAYS = int(os.environ.get("MAX_STALE_DAYS", "180"))
TRACKING_PARAMS = {"utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "ref", "referrer"}
GH_REPO_RE = re.compile(r"^https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)(?:[/?#].*)?$")
ENTRY_RE = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\)(.*)$")
BADGE_RE = re.compile(r"img\.shields\.io/github/stars/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)\?style=flat-square")


def gh_api_json(path: str) -> tuple[int, dict | None]:
    url = f"https://api.github.com{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-codex-cli-pr-check",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception:
        return 0, None


def has_tracking_params(url: str) -> list[str]:
    parsed = urllib.parse.urlparse(url)
    qs = urllib.parse.parse_qs(parsed.query)
    return sorted(k for k in qs if k.lower() in TRACKING_PARAMS or k.lower().startswith("utm_"))


def parse_entries(readme_text: str) -> list[dict]:
    entries = []
    section = ""
    in_contents = False
    for idx, line in enumerate(readme_text.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
            in_contents = (section == "Contents")
            continue
        if in_contents or section in ("Contributing", ""):
            continue
        m = ENTRY_RE.match(line)
        if not m:
            continue
        label, url, rest = m.group(1), m.group(2), m.group(3)
        repo = None
        gh_m = GH_REPO_RE.match(url)
        if gh_m and "/discussions" not in url:
            repo = f"{gh_m.group(1)}/{gh_m.group(2).removesuffix('.git')}"
        badge_m = BADGE_RE.search(rest)
        entries.append({
            "line": idx,
            "section": section,
            "label": label,
            "url": url,
            "repo": repo,
            "badge_repo": badge_m.group(1) if badge_m else None,
            "raw": line,
        })
    return entries


def extract_added_entries(base_ref: str, readme_path: str) -> list[dict]:
    cmd = ["git", "diff", "--unified=0", f"{base_ref}...HEAD", "--", readme_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        # Fallback to two-dot diff if merge-base unavailable (shallow clone)
        cmd = ["git", "diff", "--unified=0", base_ref, "HEAD", "--", readme_path]
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)

    added = []
    for line in res.stdout.splitlines():
        if not line.startswith("+") or line.startswith("+++"):
            continue
        content = line[1:]
        m = ENTRY_RE.match(content)
        if not m:
            continue
        label, url, rest = m.group(1), m.group(2), m.group(3)
        if url.startswith("#"):
            continue
        repo = None
        gh_m = GH_REPO_RE.match(url)
        if gh_m and "/discussions" not in url:
            repo = f"{gh_m.group(1)}/{gh_m.group(2).removesuffix('.git')}"
        badge_m = BADGE_RE.search(rest)
        added.append({
            "label": label,
            "url": url,
            "repo": repo,
            "badge_repo": badge_m.group(1) if badge_m else None,
            "raw": content,
        })
    return added


def check_new_github_repo(repo: str) -> tuple[list[str], list[str], dict]:
    errors = []
    warnings = []
    code, data = gh_api_json(f"/repos/{repo}")
    if code != 200 or not data:
        errors.append(f"`{repo}`: GitHub repository not accessible (HTTP {code}).")
        return errors, warnings, {}

    canon = data.get("full_name", repo)
    stars = int(data.get("stargazers_count", 0))
    archived = bool(data.get("archived", False))
    pushed_at = data.get("pushed_at") or ""
    info = {"canon": canon, "stars": stars, "archived": archived, "pushed_at": pushed_at[:10]}

    if canon.lower() != repo.lower():
        errors.append(f"`{repo}`: repository redirected/renamed to `{canon}`. Use the canonical URL and star badge.")
    if archived:
        errors.append(f"`{canon}`: repository is archived.")
    if pushed_at:
        try:
            pushed_dt = dt.datetime.fromisoformat(pushed_at.replace("Z", "+00:00"))
            age_days = (dt.datetime.now(dt.timezone.utc) - pushed_dt).days
            if age_days > MAX_STALE_DAYS:
                errors.append(f"`{canon}`: last push was {age_days} days ago ({pushed_at[:10]}), exceeding the {MAX_STALE_DAYS}-day activity guideline.")
        except ValueError:
            pass
    if stars < MIN_STARS:
        errors.append(
            f"`{canon}`: currently has {stars} stars (baseline threshold is {MIN_STARS}+ stars; "
            f"maintainers may grant exceptions for official or uniquely Codex-native tools)."
        )

    # Check upstream README for Codex mention
    rcode, rdata = gh_api_json(f"/repos/{canon}/readme")
    if rcode == 200 and rdata and rdata.get("content"):
        try:
            readme_body = base64.b64decode(rdata["content"]).decode("utf-8", errors="ignore")
            desc = data.get("description") or ""
            if not re.search(r"\bcodex\b", f"{canon}\n{desc}\n{readme_body}", re.I):
                errors.append(
                    f"`{canon}`: upstream README.md does not mention Codex. "
                    f"Entries must explicitly document Codex CLI integration."
                )
        except Exception:
            warnings.append(f"`{canon}`: could not decode upstream README for Codex verification.")
    else:
        warnings.append(f"`{canon}`: upstream README.md not found (HTTP {rcode}); verify Codex CLI docs manually.")

    return errors, warnings, info


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--readme", default="README.md")
    parser.add_argument("--base-ref", default="", help="Base git ref for PR diff validation")
    parser.add_argument("--strict-count", action="store_true", help="Fail if badge/intro counts differ from actual entry count")
    args = parser.parse_args()

    readme_path = Path(args.readme)
    readme_text = readme_path.read_text(encoding="utf-8")
    entries = parse_entries(readme_text)

    errors: list[str] = []
    warnings: list[str] = []
    checked_repos: list[dict] = []

    # 1. Full README structural invariants
    seen_urls: dict[str, int] = {}
    seen_repos: dict[str, int] = {}
    for e in entries:
        u_norm = e["url"].rstrip("/").lower()
        if u_norm in seen_urls:
            errors.append(f"Line {e['line']}: duplicate URL `{e['url']}` (first seen on line {seen_urls[u_norm]}).")
        else:
            seen_urls[u_norm] = e["line"]

        bad_params = has_tracking_params(e["url"])
        if bad_params:
            errors.append(f"Line {e['line']}: URL `{e['url']}` contains disallowed tracking parameters ({', '.join(bad_params)}).")

        if e["repo"]:
            r_low = e["repo"].lower()
            if r_low in seen_repos:
                errors.append(f"Line {e['line']}: duplicate GitHub repository `{e['repo']}` (first seen on line {seen_repos[r_low]}).")
            else:
                seen_repos[r_low] = e["line"]

            if not e["badge_repo"]:
                errors.append(f"Line {e['line']}: `{e['repo']}` is missing the required `flat-square` GitHub star badge.")
            elif e["badge_repo"].lower() != r_low:
                errors.append(f"Line {e['line']}: star badge `{e['badge_repo']}` does not match repository `{e['repo']}`.")

    # Count check
    badge_m = re.search(r"img\.shields\.io/badge/resources-(\d+)-blue", readme_text)
    intro_m = re.search(r"\*\*(\d+) resources\*\*", readme_text)
    actual_count = len(entries)
    if badge_m and int(badge_m.group(1)) != actual_count:
        msg = f"Resource count badge says {badge_m.group(1)}, actual entry count is {actual_count}."
        (errors if args.strict_count else warnings).append(msg)
    if intro_m and int(intro_m.group(1)) != actual_count:
        msg = f"Intro resource count says {intro_m.group(1)}, actual entry count is {actual_count}."
        (errors if args.strict_count else warnings).append(msg)

    # 2. PR diff validation for newly added entries
    if args.base_ref:
        added = extract_added_entries(args.base_ref, args.readme)
        if len(added) > 25:
            warnings.append(f"PR adds {len(added)} entries; skipping per-repo API checks above 25 entries.")
        else:
            for item in added:
                if item["repo"]:
                    errs, warns, info = check_new_github_repo(item["repo"])
                    errors.extend(errs)
                    warnings.extend(warns)
                    if info:
                        checked_repos.append(info)
                else:
                    warnings.append(f"Non-GitHub entry added (`{item['url']}`): requires manual maintainer review for free-tier/non-promotional value.")

    # Build summary report
    summary = ["## Awesome Codex CLI — Automated Check Summary", ""]
    summary.append(f"- **Total README entries**: {actual_count}")
    summary.append(f"- **Errors**: {len(errors)}")
    summary.append(f"- **Warnings**: {len(warnings)}")
    if checked_repos:
        summary.append("")
        summary.append("### Newly Added GitHub Repositories Checked")
        summary.append("")
        summary.append("| Repository | Stars | Last Push | Archived |")
        summary.append("| --- | ---: | --- | --- |")
        for r in checked_repos:
            summary.append(f"| `{r['canon']}` | {r['stars']} | {r['pushed_at']} | {r['archived']} |")
    if errors:
        summary.append("")
        summary.append("### Errors")
        for err in errors:
            summary.append(f"- {err}")
    if warnings:
        summary.append("")
        summary.append("### Warnings")
        for w in warnings:
            summary.append(f"- {w}")

    report = "\n".join(summary) + "\n"
    print(report)

    gh_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if gh_summary:
        with open(gh_summary, "a", encoding="utf-8") as f:
            f.write(report)

    for err in errors:
        print(f"::error::{err}")
    for w in warnings:
        print(f"::warning::{w}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
