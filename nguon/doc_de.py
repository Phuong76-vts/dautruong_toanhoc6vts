# Đọc 9 file đề Word (đề + hướng dẫn chấm) -> danh sách khối: ["p", chữ] | ["t", hàng] | ["h", ảnh base64]
import base64, pathlib, re, sys, zipfile, html
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
THU_MUC = pathlib.Path(__file__).resolve().parents[2]
FILE = ["Toan6_CKI_De-va-Dap-an_nop.docx"] + [f"Toan6_CKI_De{i}-va-Dap-an_nop.docx" for i in range(2, 10)]


def chu(p):
    ra = ""
    for r in p.iter(W + "r"):
        t = "".join((c.text or "") if c.tag == W + "t" else " " if c.tag == W + "tab" else "\n" if c.tag == W + "br" else ""
                    for c in r)
        t = html.escape(t, quote=False)
        v = r.find(f"{W}rPr/{W}vertAlign")
        if t and v is not None:
            the = {"superscript": "sup", "subscript": "sub"}.get(v.get(W + "val"))
            if the:
                t = f"<{the}>{t}</{the}>"
        ra += t
    return ra.strip()


def doc(f):
    z = zipfile.ZipFile(THU_MUC / f)
    rel = {x.get("Id"): x.get("Target") for x in ET.fromstring(z.read("word/_rels/document.xml.rels"))}
    khoi = []
    for e in ET.fromstring(z.read("word/document.xml")).find(W + "body"):
        if e.tag == W + "tbl":
            khoi.append(["t", [["\n".join(filter(None, map(chu, o.findall(W + "p")))) for o in h.findall(W + "tc")]
                               for h in e.findall(W + "tr")]])
        elif e.tag == W + "p":
            if chu(e):
                khoi.append(["p", chu(e)])
        for b in e.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
            anh = z.read("word/" + rel[b.get(R + "embed")])
            khoi.append(["h", "data:image/png;base64," + base64.b64encode(anh).decode()])
    return khoi


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for i in map(int, sys.argv[1:]):
        print(f"===== ĐỀ {i}")
        for n, (loai, nd) in enumerate(doc(FILE[i - 1])):
            print(n, loai, "(ảnh)" if loai == "h" else nd)
