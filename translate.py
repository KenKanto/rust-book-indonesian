import os, re, sys, json, time, shutil
from pathlib import Path
from openai import OpenAI

MODEL = os.getenv("MODEL", "deepseek-v4.1-flash")
client = OpenAI(api_key=os.environ["API_KEY"],
                base_url=os.getenv("BASE_URL", "https://api.thirtystore.com/v1"))

SRC, OUT, LOG, FAIL = Path("src"), Path("src-id"), Path("progress.json"), Path("gagal")
SYSTEM = (Path("aturan.md").read_text(encoding="utf-8") + "\n\n" +
          Path("glosarium.md").read_text(encoding="utf-8"))

CODE = re.compile(r"^```.*?^```", re.M | re.S)
DIRECTIVE = re.compile(r"\{\{#.*?\}\}")
MAX_RETRY = 3

def norm(t):
    return t.replace("\r\n", "\n")

def check(orig, new):
    errs = []
    if CODE.findall(orig) != CODE.findall(new):
        errs.append("code block berubah/jumlahnya beda")
    if DIRECTIVE.findall(orig) != DIRECTIVE.findall(new):
        errs.append("directive {{#...}} berubah")
    if len(re.findall(r"^#+ ", orig, re.M)) != len(re.findall(r"^#+ ", new, re.M)):
        errs.append("jumlah heading beda")
    ratio = len(new) / max(len(orig), 1)
    if not 0.7 < ratio < 1.8:
        errs.append(f"panjang tidak wajar (rasio {ratio:.2f})")
    return errs

def first_diff(orig, new):
    a, b = CODE.findall(orig), CODE.findall(new)
    if len(a) != len(b):
        return f"jumlah code block: asli {len(a)}, hasil {len(b)}"
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return (f"code block ke-{i+1} beda:\n--- ASLI\n{x[:300]}\n"
                    f"--- HASIL\n{y[:300]}")
    return ""

def restore_code(orig, new):
    a, b = CODE.findall(orig), CODE.findall(new)
    if len(a) != len(b):
        return new  # jumlah beda, biarkan check() yang menolak
    it = iter(a)
    return CODE.sub(lambda m: next(it), new)

def translate(text):
    r = client.chat.completions.create(
        model=MODEL, temperature=0.2, max_tokens=8192,
        messages=[{"role": "system", "content": SYSTEM},
                  {"role": "user", "content": text}])
    if r.choices[0].finish_reason == "length":
        raise RuntimeError("output terpotong (kena max_tokens)")
    out = norm(r.choices[0].message.content).strip()
    # buang pembungkus ```markdown ... ``` kalau model menambahkannya
    if re.match(r"^```(markdown|md)\n", out) and out.endswith("```"):
        out = re.sub(r"^```(markdown|md)\n", "", out)[:-3].rstrip()
    return out + "\n"

def split_chunks(text, limit=6000):
    parts, cur, in_code = [], [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            in_code = not in_code
        if not in_code and line.startswith("## ") and cur:
            parts.append("\n".join(cur))
            cur = []
        cur.append(line)
    parts.append("\n".join(cur))
    chunks, buf = [], ""
    for p in parts:
        if buf and len(buf) + len(p) > limit:
            chunks.append(buf)
            buf = p
        else:
            buf = buf + "\n" + p if buf else p
    if buf:
        chunks.append(buf)
    return chunks

def ordered_files():
    summary = (SRC / "SUMMARY.md").read_text(encoding="utf-8")
    files = re.findall(r"\]\(([^)]+\.md)\)", summary)
    return [f for f in files if (SRC / f).exists()]

def main():
    if not OUT.exists():
        shutil.copytree(SRC, OUT)  # salin semua (gambar, dll) dulu
    done = json.loads(LOG.read_text()) if LOG.exists() else {}
    targets = sys.argv[1:] or ordered_files()

    for name in targets:
        if done.get(name) == "ok":
            continue
        orig = norm((SRC / name).read_text(encoding="utf-8"))
        new = None
        for attempt in range(1, MAX_RETRY + 1):
            try:
                new = "\n\n".join(translate(c).strip() for c in split_chunks(orig)) + "\n"
                new = restore_code(orig, new)
                errs = check(orig, new)
            except Exception as e:
                errs = [str(e)]
            if not errs:
                (OUT / name).write_text(new, encoding="utf-8", newline="\n")
                done[name] = "ok"
                print(f"[OK]    {name}")
                break
            print(f"[RETRY {attempt}] {name}: {errs}")
            if attempt == MAX_RETRY and new:
                d = first_diff(orig, new)
                if d:
                    print(d)
            time.sleep(2)
        else:
            done[name] = "gagal"
            if new:
                FAIL.mkdir(exist_ok=True)
                (FAIL / name).write_text(new, encoding="utf-8", newline="\n")
            print(f"[GAGAL] {name} -> cek manual (hasil disimpan di gagal/)")
        LOG.write_text(json.dumps(done, indent=2))

main()