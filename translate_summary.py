import os, re
from pathlib import Path
from openai import OpenAI

MODEL = os.getenv("MODEL", "deepseek-v4.1-flash")
client = OpenAI(api_key=os.environ["API_KEY"],
                base_url=os.getenv("BASE_URL", "https://api.thirtystore.com/v1"))

orig = Path("src/SUMMARY.md").read_text(encoding="utf-8").replace("\r\n", "\n")
SYSTEM = (Path("aturan.md").read_text(encoding="utf-8") + "\n\n" +
          Path("glosarium.md").read_text(encoding="utf-8") +
          "\n\nIni file daftar isi (SUMMARY.md). Terjemahkan HANYA teks judul di dalam [ ]. "
          "Path di dalam ( ) dan struktur indentasi harus identik.")

r = client.chat.completions.create(
    model=MODEL, temperature=0.2, max_tokens=4000,
    messages=[{"role": "system", "content": SYSTEM},
              {"role": "user", "content": orig}])
new = r.choices[0].message.content.strip().replace("\r\n", "\n") + "\n"

paths = lambda t: re.findall(r"\]\(([^)]*)\)", t)
if paths(orig) != paths(new):
    Path("gagal").mkdir(exist_ok=True)
    Path("gagal/SUMMARY.md").write_text(new, encoding="utf-8", newline="\n")
    print("GAGAL: path berubah, hasil di gagal/SUMMARY.md")
else:
    Path("src-id/SUMMARY.md").write_text(new, encoding="utf-8", newline="\n")
    print("OK")