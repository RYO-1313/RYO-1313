"""Writes the latest commits from the project repos into README.md."""
import json, os, re, urllib.request

OWNER = "RYO-1313"
REPOS = ["Phishing-Investigation", "Event-viewr-investigations", "Yara_rules"]

def commits(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{OWNER}/{repo}/commits?per_page=3")
    if os.getenv("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def main():
    rows = []
    for repo in REPOS:
        for c in commits(repo):
            msg = (c["commit"]["message"].splitlines() or [""])[0][:70]
            msg = re.sub(r"[|<>\[\]`]", " ", msg)
            rows.append((c["commit"]["committer"]["date"], repo, msg, c["html_url"]))
    rows.sort(reverse=True)
    table = "| Date | Case file | Entry |\n|---|---|---|\n" + "\n".join(
        f"| {d[:10]} | {repo} | [{msg}]({url}) |" for d, repo, msg, url in rows[:5])
    with open("README.md", encoding="utf-8") as f:
        text = f.read()
    new = re.sub(r"(<!-- ACTIVITY:START -->\n).*?(\n<!-- ACTIVITY:END -->)",
                 lambda m: m[1] + table + m[2], text, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(new)

if __name__ == "__main__":
    main()
