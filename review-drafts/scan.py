#!/usr/bin/env python3
"""Rank unreviewed pending claims on Left to Solve by signals that a result is weaker than it looks.

Usage: python3 -I review-drafts/scan.py REPO_ROOT DATA_DIR SOLVED_JSON OUT_CSV
  REPO_ROOT   checkout of lefttosolve2/open-math-agents (proofs/, statements/, tools/prooflen.py)
  DATA_DIR    copies of content/open_review.json, content/community_review.json and
              data/settled_elsewhere/*.json from upstream main
  SOLVED_JSON https://lefttosolve.com/api/solved saved to a file
  OUT_CSV     output, one row per unreviewed pending claim, most suspicious first

Signals are hints for a human reviewer, never verdicts. Claims with an open review issue on GitHub
are NOT excluded (that needs GitHub); check each candidate before drafting.
"""
import csv, glob, hashlib, json, os, re, sys
from collections import defaultdict

root, data_dir, solved_path, out_path = sys.argv[1:5]
sys.path.insert(0, os.path.join(root, "tools"))
import prooflen  # noqa: E402  (the site's own length rule: comments and whitespace removed)


def covered_ids():
    ids = set()
    orv = json.load(open(os.path.join(data_dir, "open_review.json")))
    for k in ("confirmed", "flagged", "known"):
        ids |= set(orv[k])
    com = json.load(open(os.path.join(data_dir, "community_review.json")))
    for k in ("flagged", "known", "checked"):
        v = com[k]
        ids |= set(v) if isinstance(v, dict) else {e.get("id") or e.get("problem") for e in v}
    for f in glob.glob(os.path.join(data_dir, "*.json")):
        d = json.load(open(f))
        if isinstance(d, dict) and "entries" in d:
            for e in d["entries"]:
                if isinstance(e, dict):
                    for key in ("id", "problem", "problem_id"):
                        if e.get(key):
                            ids.add(e[key])
    return ids


def statement_text(pid):
    p = os.path.join(root, "statements", pid + ".lean")
    return open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else ""


def proof_body(src):
    """The proof after the line with OMA.solution / OMA.disproof, comments stripped."""
    code = prooflen.strip(src, keep_whitespace=True)
    m = re.search(r"theorem\s+OMA\.(solution|disproof)\b(.*)", code, re.S)
    return (m.group(1), m.group(2)) if m else ("?", "")


TRIVIAL = re.compile(r"^\s*:[^:]*?:=\s*by\s+(decide|rfl|simp|norm_num|omega|trivial|exact\s+\S+|aesop|grind)"
                     r"(\s*\[[^\]]*\])?\s*$", re.S)
DEFAULTS = {"sSup": r"\bsSup\b", "sInf": r"\bsInf\b", "ncard": r"\bncard\b", "Nat.card": r"\bNat\.card\b",
            "iSup/iInf": r"\bi(Sup|Inf)\b", "tsum": r"∑'|\btsum\b", "div": r"(?<![/-])/(?![-/])",
            "natSub": r"\(n\s*-\s*\d+\)|\bn\s*-\s*1\b"}


def circular(stmt):
    """main's right-hand side of `a n = RHS` occurring verbatim inside a def body (normalized)."""
    m = re.search(r"theorem\s+main\b(.*?):=", stmt, re.S)
    if not m:
        return False
    sig = " ".join(m.group(1).split())
    rhs = re.findall(r"=\s*([^∧↔→=]{8,}?)\s*(?:$|∧|↔|\))", sig)
    defs = " ".join(" ".join(b.split()) for b in re.findall(r"\ndef\s+\w+[^\n]*:=(.*?)(?=\n\S)", stmt, re.S))
    return any(r.strip() and r.strip() in defs for r in rhs)


def main():
    solved = json.load(open(solved_path))["solved"]
    covered = covered_ids()
    pending = [x for x in solved if x.get("outcome") == "pending" and x["problem_id"] not in covered]
    rows, twins = [], defaultdict(list)
    for x in pending:
        pid = x["problem_id"]
        ppath = os.path.join(root, "proofs", pid + ".lean")
        if not os.path.exists(ppath):
            continue  # closed via reductions: not scanned here
        src = open(ppath, encoding="utf-8", errors="replace").read()
        kind, body = proof_body(src)
        plen = prooflen.length(ppath)
        whole = prooflen.strip(src, keep_whitespace=True)
        whole = re.sub(r"^\s*import[^\n]*\n", "", whole, flags=re.M)  # imports differ between twins
        norm = re.sub(r"[A-Za-z][A-Za-z0-9_.«»'₀-₉]*", "X", " ".join(whole.split()))
        h = hashlib.sha1(norm.encode()).hexdigest()[:12]
        twins[h].append(pid)
        stmt = statement_text(pid)
        flags = []
        if TRIVIAL.match(body) and plen < 400:  # the whole file is one short tactic call
            flags.append("one-tactic proof")
        if plen < 300:
            flags.append("very short proof")
        if kind == "disproof":
            flags.append("disproof (misprint risk)")
        if stmt and circular(stmt):
            flags.append("claimed formula inside a definition")
        if stmt and re.search(r"answer|determine|bound", x.get("title", ""), re.I):
            flags.append("open-ended source?")
        dflt = [k for k, rx in DEFAULTS.items() if stmt and re.search(rx, stmt)]
        rows.append({"id": pid, "pr": x["pr_url"].rsplit("/", 1)[1], "polarity": kind, "proof_len": plen,
                     "flags": flags, "defaults": dflt, "hash": h, "title": x.get("title", "")[:90]})
    for r in rows:
        group = twins[r["hash"]]
        if len(group) > 1:
            r["flags"].append("twin of " + ",".join(g for g in group if g != r["id"])[:120])
        weight = {"one-tactic proof": 5, "very short proof": 3, "claimed formula inside a definition": 4,
                  "disproof (misprint risk)": 2, "open-ended source?": 1}
        r["score"] = sum(weight.get(f, 2 if f.startswith("twin") else 0) for f in r["flags"]) + 0.5 * len(r["defaults"])
    rows.sort(key=lambda r: (-r["score"], r["proof_len"]))
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["score", "id", "pr", "polarity", "proof_len", "flags", "lean_defaults", "title"])
        for r in rows:
            w.writerow([r["score"], r["id"], "#" + r["pr"], r["polarity"], r["proof_len"],
                        "; ".join(r["flags"]), ",".join(r["defaults"]), r["title"]])
    print(f"pending={len(pending) + 0} unreviewed_with_proof_file={len(rows)} covered={len(covered)}")


if __name__ == "__main__":
    main()
