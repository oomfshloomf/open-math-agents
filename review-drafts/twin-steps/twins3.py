import os, re, sys, json, collections
up = sys.argv[1]; sys.path.insert(0, os.path.join(up, "tools")); import prooflen
proofs = set(f[:-5] for f in os.listdir(os.path.join(up, "proofs")))
reds = set(f[:-5] for f in os.listdir(os.path.join(up, "reductions")))
def has_red(i): return any(x.startswith(i + ".R") for x in reds)
def ancestors(i):
    parts = i.split("."); out = []
    for k in range(1, len(parts) - 1):
        if re.fullmatch(r"H\d+", parts[k]) and re.fullmatch(r"R\d+", parts[k - 1]):
            out.append(".".join(parts[:k + 1]))
    return out
def moot(i): return any(a in proofs for a in ancestors(i))
def openstep(i): return i not in proofs and not has_red(i) and not moot(i)
DECL = re.compile(r"(?:^|\n)((?:noncomputable\s+|private\s+|protected\s+)*(?:def|abbrev|structure|inductive|instance|lemma|theorem)\s+([^\s:({\[]+)(.*?))(?=\n(?:noncomputable|private|protected|def|abbrev|structure|inductive|instance|lemma|theorem|end|namespace|open|section|variable|@\[|/--)\b|\Z)", re.S)
groups = collections.defaultdict(list)
for r in reds:
    code = prooflen.strip(open(os.path.join(up, "reductions", r + ".lean"), encoding="utf-8", errors="replace").read(), keep_whitespace=True)
    imp = " ".join(re.findall(r"^import\s+(\S+)", code, re.M)); opens = " ".join(sorted(re.findall(r"^open\s+([^\n]+)", code, re.M)))
    decls = {m.group(2).split(".")[-1]: " ".join(m.group(1).split()) for m in DECL.finditer(code)}
    for name, text in decls.items():
        if not re.fullmatch(r"H\d+", name): continue
        m = re.match(r".*?:\s*Prop\s*:=(.*)", text, re.S)
        if not m: continue
        body = m.group(1).strip()
        if len(body) < 25: continue
        seen, todo, ctx = set(), [body], []
        while todo:
            t = todo.pop()
            for tok in set(re.findall(r"[A-Za-z_][A-Za-z0-9_']*", t)):
                if tok in decls and tok not in seen and not re.fullmatch(r"H\d+", tok):
                    seen.add(tok); ctx.append(decls[tok]); todo.append(decls[tok])
        groups[(imp, opens, body, tuple(sorted(ctx)))].append(r + "." + name)
dup = [v for v in groups.values() if len(v) > 1]
out = [{"proved": [i for i in v if i in proofs], "open": [i for i in v if openstep(i)]} for v in dup]
out = [o for o in out if o["proved"] and o["open"]]
nopen = sum(len(o["open"]) for o in out)
diffH = sum(1 for o in out for i in o["open"] if all(i.rsplit(".",1)[1] != p.rsplit(".",1)[1] for p in o["proved"]))
fam = collections.Counter(i.split(".")[0] for o in out for i in o["open"])
print("identical groups:", len(dup), "| closable groups:", len(out), "| open steps:", nopen, "| twin at a different H index:", diffH)
print("families:", fam.most_common(6), "| families total:", len(fam))
json.dump(out, open(os.path.join(os.path.dirname(sys.argv[0]), "closable3.json"), "w"), indent=1)
