# Ghép du-lieu.json vào khung.html -> Dau-Truong-Toan-6.html; soát đáp số có trường "kt".
import json, re, pathlib

goc = pathlib.Path(__file__).resolve().parent.parent
dl = json.loads((goc / "du-lieu.json").read_text(encoding="utf-8"))
loi, so_kt, tong = [], 0, 0
for ch in dl["chuong"]:
    for q in ch["cau"]:
        tong += 1
        if len(set(q["a"])) != 4:
            loi.append("Phương án trùng/thiếu: " + q["q"])
        if "kt" in q:
            so_kt += 1
            so = re.sub(r"[^0-9−]", "", q["a"][0].split("²")[0]).replace("−", "-")
            if int(so) != eval(q["kt"]):
                loi.append(f"Sai đáp số: {q['q']} -> {q['a'][0]} / máy tính {eval(q['kt'])}")
if loi:
    raise SystemExit("\n".join(loi))
html = (goc / "nguon" / "khung.html").read_text(encoding="utf-8")
html = html.replace("/*DULIEU*/null", json.dumps(dl, ensure_ascii=False))
html = html.replace("/*DEON*/null", (goc / "de-on.json").read_text(encoding="utf-8"))
(goc / "Dau-Truong-Toan-6.html").write_text(html, encoding="utf-8")
print(f"Xong: {tong} câu, {so_kt} câu soát đáp số bằng máy, đều khớp.")
