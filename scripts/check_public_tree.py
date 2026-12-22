import ast, json, re, subprocess
from pathlib import Path
errors = 0
for name in subprocess.check_output(["git","ls-files","-z"]).decode().split("\0"):
    p = Path(name)
    if not name or not p.is_file() or p.resolve() == Path(__file__).resolve():
        continue
    if p.suffix.lower() not in {".py",".md",".csv",".json",".ipynb",".html",".r",".txt",".yml",".yaml"}:
        continue
    try:
        s = p.read_text(encoding="utf-8")
        if p.suffix == ".py": ast.parse(s)
        if p.suffix == ".ipynb":
            cells = json.loads(s)["cells"]
            n = sum(bool(c.get("outputs")) for c in cells)
            if n: print(f"REVIEW notebook outputs: {name} ({n} cells)")
        for kind, pattern in {
            "credential": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-[A-Za-z0-9_-]{30,})\b",
            "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            "local path": r"(?:/home/|/Users/)[A-Za-z0-9._-]+",
        }.items():
            n = len(re.findall(pattern,s))
            if n:
                print(f"REVIEW {kind}: {name} ({n}; values suppressed)")
                errors += int(kind == "credential")
    except (ValueError, SyntaxError, KeyError) as e:
        print(f"ERROR {name}: {type(e).__name__}")
        errors += 1
raise SystemExit(bool(errors))
