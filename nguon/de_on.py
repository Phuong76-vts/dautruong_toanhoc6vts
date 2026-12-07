# Soạn 3 đề ôn cuối kì I theo khung ma trận bản "(1)" -> ../de-on.json. Đáp số do máy tính từ số liệu.
import json, math, pathlib, sys
from doc_de import doc, FILE

goc = pathlib.Path(__file__).resolve().parent.parent
so = lambda n: ("−" if n < 0 else "") + f"{abs(n):,}".replace(",", " ")
ng = lambda n: f"({so(n)})" if n < 0 else so(n)
ds = lambda a: "; ".join(map(so, a))


def tach(n):
    r, p = [], 2
    while n > 1:
        m = 0
        while n % p == 0:
            n, m = n // p, m + 1
        if m:
            r.append(f"{p}<sup>{m}</sup>" if m > 1 else str(p))
        p += 1
    return " . ".join(r)


def de(ten, P):
    cau = []
    def them(**k):
        cau.append(k)
    for i, (hoi, dung, sai, giai, hinh) in enumerate(P["tn"], 1):
        them(nhan=f"Câu {i}", phan="Trắc nghiệm nhiều lựa chọn", diem="0,25", de=[hoi], dung=dung, sai=sai,
             giai=[["", [giai], "0,25"]], h=hinh)
    boi_canh, y, hinh = P["ds"]
    them(nhan="Câu 5", phan="Trắc nghiệm đúng sai", diem="1,0", de=[boi_canh],
         y=[[a, b] for a, b, _ in y], h=hinh,
         giai=[[c + ")", [g], "Đúng" if b else "Sai"] for c, (a, b, g) in zip("abcd", y)],
         ghi="Đúng 1 ý: 0,1 điểm · 2 ý: 0,25 · 3 ý: 0,5 · cả 4 ý: 1,0 điểm.")
    for i, (hoi, kq, giai, hinh) in enumerate(P["tln"], 6):
        them(nhan=f"Câu {i}", phan="Trả lời ngắn", diem="0,5", de=[hoi], kq=so(kq), giai=[["", [giai], "0,5"]], h=hinh)

    a = P["b1"]
    am, duong = [x for x in a if x < 0], [x for x in a if x > 0]
    them(nhan="Bài 1", phan="Tự luận", diem="1,0", h=["truc", a],
         de=[f"Cho các số: {ds(a)}.", "a) Số nào là số nguyên âm? Số nào là số nguyên dương?", "b) Sắp xếp các số trên theo thứ tự tăng dần."],
         giai=[["1a", [f"Số nguyên âm: {ds(am)}.", f"Số nguyên dương: {ds(duong)}."], "0,5"],
               ["1b", [f"Tăng dần: {ds(sorted(a))}.", "(Đúng thứ tự ba số âm được 0,25 điểm.)"], "0,5"]])

    x, yy, z, m, p, q = P["b2"]
    k1, k2 = x + yy - z, m * (p + q)
    them(nhan="Bài 2", phan="Tự luận", diem="1,0", h=["thutu"],
         de=["Thực hiện phép tính:", f"a) {ng(x)} + {so(yy)} − {ng(z)}", f"b) {ng(m)} . {p} + {ng(m)} . {q}"],
         giai=[["2a", [f"= {ng(x)} + {so(yy)} + {so(-z)}", f"= {so(k1)}"], "0,5"],
               ["2b", [f"= {ng(m)} . ({p} + {q})", f"= {ng(m)} . {p + q} = {so(k2)}"], "0,5"]])

    b, lo, hi, he, hs, vp = P["b3"]
    tap = [k for k in range(lo + 1, hi) if k % b == 0]
    assert (vp - hs) % he == 0
    nghiem = (vp - hs) // he
    dau = f"+ {hs}" if hs > 0 else f"− {-hs}"
    doi = f"− {hs}" if hs > 0 else f"+ {-hs}"
    them(nhan="Bài 3", phan="Tự luận", diem="1,0", h=["can", f"{he}x {dau}", so(vp)],
         de=["Tìm x, biết:", f"a) x ∈ B({b}) và {lo} &lt; x &lt; {hi}", f"b) {he} . x {dau} = {so(vp)} (x ∈ ℤ)"],
         giai=[["3a", [f"B({b}) = {{{ds(range(0, tap[-1] + b + 1, b))}; …}}", f"Vì {lo} &lt; x &lt; {hi} nên x ∈ {{{ds(tap)}}}"], "0,5"],
               ["3b", [f"{he} . x = {so(vp)} {doi} = {so(vp - hs)}", f"x = {ng(vp - hs)} : {he} = {so(nghiem)}"], "0,5"]])

    loi, hang, lo, hi, don_vi, ten_x = P["b4"]
    bc = math.lcm(*hang)
    chon = [k for k in range(bc, hi + 1, bc) if k >= lo]
    assert len(chon) == 1, (ten, chon)
    them(nhan="Bài 4", phan="Tự luận", diem="1,25", de=[loi], h=["bo", *map(str, hang)],
         giai=[["4", [f"Gọi {ten_x} là x (x ∈ ℕ*, {lo} ≤ x ≤ {hi}).",
                      f"Vì xếp theo {', '.join(map(str, hang))} đều vừa đủ nên x ∈ BC({', '.join(map(str, hang))}).",
                      "; ".join(f"{h} = {tach(h)}" for h in hang),
                      f"BCNN({', '.join(map(str, hang))}) = {tach(bc)} = {bc}",
                      f"x ∈ B({bc}); vì {lo} ≤ x ≤ {hi} nên x = {chon[0]}.",
                      f"Vậy {ten_x} là {chon[0]} {don_vi}."], "1,25"]])

    loai, c1, c2 = P["b51"]
    ten_hinh = f"hình vuông ABCD cạnh {c1} cm" if loai == "vuong" else f"hình chữ nhật ABCD có AB = {c1} cm, AD = {c2} cm"
    truc = ("4 trục: hai đường chéo và hai đường thẳng đi qua trung điểm hai cạnh đối diện (đúng 2 hoặc 3 trục được 0,25 điểm)."
            if loai == "vuong" else "2 trục đi qua trung điểm hai cạnh đối diện (mỗi trục 0,25 điểm). Đường chéo không phải trục đối xứng.")
    them(nhan="Bài 5.1", phan="Tự luận", diem="1,0", h=["ve_hinh", loai, c1, c2],
         de=[f"a) Vẽ {ten_hinh}.", "b) Vẽ tất cả các trục đối xứng của hình vừa vẽ."],
         giai=[["5.1a", [f"Vẽ đúng {ten_hinh}."], "0,5"], ["5.1b", [truc], "0,5"]])

    loi, dai, rong, cua, ten_bon, phep, s_bon, con = P["b52"]
    them(nhan="Bài 5.2", phan="Tự luận", diem="1,25", h=["manh", f"{dai} m", f"{rong} m", ten_bon],
         de=[loi, f"a) Rào xung quanh và chừa lại một cửa ra vào rộng {cua} m. Tính độ dài hàng rào.", f"b) Tính diện tích {con}."],
         giai=[["5.2a", [f"Chu vi: ({dai} + {rong}) . 2 = {(dai + rong) * 2} (m)", f"Hàng rào: {(dai + rong) * 2} − {cua} = {(dai + rong) * 2 - cua} (m)"], "0,5"],
               ["5.2b", [f"Diện tích cả mảnh: {dai} . {rong} = {dai * rong} (m²)", f"Diện tích {ten_bon}: {phep} = {s_bon} (m²)",
                         f"Diện tích {con}: {dai * rong} − {s_bon} = {dai * rong - s_bon} (m²)"], "0,75"]])

    loi, giai, day, kq = P["b6"]
    assert sum(day) == kq, (ten, sum(day))
    them(nhan="Bài 6", phan="Tự luận", diem="0,5", de=[loi], h=["truc", [0]], giai=[["6", giai, "0,5"]])
    return {"ten": ten, "cau": cau}


def van(i, dung, sai, loi, hinh):
    return (i, dung, sai, loi, hinh)


A = {
 "tn": [
  ("Tập hợp B = {x ∈ ℕ* | x ≤ 5} được viết là", "{1; 2; 3; 4; 5}", ["{0; 1; 2; 3; 4; 5}", "{1; 2; 3; 4}", "{0; 1; 2; 3; 4}"], "ℕ* không có số 0; x ≤ 5 nên lấy cả 5.", ["tap", []]),
  ("Số nào sau đây là ước của 42?", "14", ["84", "8", "9"], "42 : 14 = 3. Số 84 là bội của 42.", ["chia", "42"]),
  ("Hình nào sau đây có tâm đối xứng?", "Hình thoi", ["Hình tam giác đều", "Hình thang cân", "Hình ngũ giác đều"], "Tâm đối xứng của hình thoi là giao điểm hai đường chéo.", ["quay"]),
  ("Hình ảnh nào sau đây trong tự nhiên thể hiện rõ tính đối xứng?", "Bông tuyết", ["Vũng nước đổ trên sàn", "Mảnh giấy xé dở", "Đống cát"], "Bông tuyết có trục đối xứng và tâm đối xứng.", ["guong"])],
 "ds": ("Quy ước tầng trệt của một toà nhà là tầng 0. Bác An gửi xe ở tầng hầm thứ hai và làm việc ở tầng 7.", [
  ("Tầng hầm thứ hai được biểu diễn bởi số nguyên −2.", True, "Tầng dưới tầng 0 dùng số âm."),
  ("Số đối của số −2 là −2.", False, "Số đối của −2 là 2."),
  ("Trên trục số nằm ngang, điểm −2 nằm bên trái điểm 7.", True, "Vì −2 < 7."),
  ("Từ tầng 7 đi xuống 9 tầng thì đến tầng −2.", True, "7 − 9 = −2.")], ["truc", [-2, 7]]),
 "tln": [("Tìm số nguyên âm lớn nhất là bội của 13.", -13, "Bội nguyên âm của 13: −13; −26; … Lớn nhất là −13.", ["truc", [0]]),
         ("Cho lục giác đều ABCDEF có đường chéo chính BE = 7 cm. Tính tổng độ dài ba đường chéo chính (đơn vị: cm).", 3 * 7, "Ba đường chéo chính bằng nhau: 7 . 3 = 21.", ["da", 6])],
 "b1": [8, -13, 0, -4, 6, -20],
 "b2": (-52, 19, -12, -36, 73, 27),
 "b3": (7, 30, 65, 5, -8, -43),
 "b4": ("Số cây một trường chuẩn bị trồng trong khoảng từ 150 đến 200 cây. Xếp thành từng bó 9 cây, 12 cây hoặc 15 cây đều vừa đủ. Tính số cây.", [9, 12, 15], 150, 200, "cây", "số cây"),
 "b51": ("cn", 6, 4),
 "b52": ("Một mảnh vườn hình chữ nhật dài 14 m, rộng 9 m. Trong vườn có bồn hoa hình vuông cạnh 4 m, phần còn lại trồng rau.", 14, 9, 2, "bồn hoa", "4 . 4", 4 * 4, "phần đất trồng rau"),
 "b6": ("Một rô-bốt xuất phát từ vạch 0 trên đường ray thẳng: lần 1 sang phải 1 m, lần 2 sang trái 2 m, lần 3 sang phải 3 m, lần 4 sang trái 4 m, cứ như vậy. Sau lần đi thứ 75, rô-bốt cách vạch 0 bao nhiêu mét, ở bên nào?",
        ["Sang phải là số dương, sang trái là số âm.", "(1 − 2) + (3 − 4) + … + (73 − 74) + 75", "= (−1) . 37 + 75 = 38. Rô-bốt cách vạch 0 là 38 m, ở bên phải."],
        [k if k % 2 else -k for k in range(1, 76)], 38)}

B = {
 "tn": [
  ("Cho tập hợp A = {x ∈ ℕ | 3 &lt; x &lt; 8}. Cách viết nào đúng?", "A = {4; 5; 6; 7}", ["A = {3; 4; 5; 6; 7}", "A = {4; 5; 6; 7; 8}", "A = {3; 4; 5; 6; 7; 8}"], "Không lấy 3 và 8.", ["tap", []]),
  ("Trong các số sau, số nào là số nguyên tố?", "37", ["51", "49", "57"], "51 = 3 . 17; 49 = 7 . 7; 57 = 3 . 19.", ["sang"]),
  ("Chữ cái in hoa nào sau đây có tâm đối xứng?", "S", ["U", "V", "K"], "Quay chữ S nửa vòng vẫn được chữ S.", ["quay"]),
  ("Hình ảnh nào sau đây thể hiện tính đối xứng trong kiến trúc?", "Cổng tam quan cân đối nhìn từ chính diện", ["Bức tường bị nứt", "Đống gạch vỡ", "Mảng vữa bong tróc"], "Hai nửa cổng đối xứng nhau qua một trục thẳng đứng.", ["guong"])],
 "ds": ("Ở một vùng núi, nhiệt độ buổi sáng là 3 °C dưới 0 °C, đến trưa là 4 °C.", [
  ("Nhiệt độ buổi sáng được viết là −3 °C.", True, "Dưới 0 °C dùng số âm."),
  ("Số đối của số 4 là −4.", True, "4 và −4 là hai số đối nhau."),
  ("Nhiệt độ buổi sáng cao hơn nhiệt độ buổi trưa.", False, "−3 < 4."),
  ("Từ 4 °C, nếu giảm 9 °C thì nhiệt độ là −13 °C.", False, "4 − 9 = −5 (°C).")], ["nhietke"]),
 "tln": [("Tìm số nguyên lớn nhất là ước của −18.", 18, "Các ước của −18 gồm cả số dương; lớn nhất là 18.", ["truc", [0]]),
         ("Cho hình chữ nhật ABCD có đường chéo AC = 9 cm. Tính tổng độ dài hai đường chéo (đơn vị: cm).", 2 * 9, "Hai đường chéo bằng nhau: 9 . 2 = 18.", ["cn", "", ""])],
 "b1": [-6, 11, -18, 0, 2, -3],
 "b2": (-64, 28, -16, -53, 81, 19),
 "b3": (11, 40, 80, 6, 11, -37),
 "b4": ("Một tủ sách có khoảng từ 200 đến 300 quyển. Xếp thành từng bó 10 quyển, 16 quyển hoặc 20 quyển đều vừa đủ. Tính số sách.", [10, 16, 20], 200, 300, "quyển", "số sách"),
 "b51": ("vuong", 5, 5),
 "b52": ("Một sân chơi hình chữ nhật dài 18 m, rộng 11 m. Trong sân có bồn cây hình thoi hai đường chéo 8 m và 5 m, phần còn lại lát gạch.", 18, 11, 4, "bồn cây", "(8 . 5) : 2", 8 * 5 // 2, "phần sân lát gạch"),
 "b6": ("Bạn Bình bắt đầu với 0 điểm: lượt 1 bị trừ 2 điểm, lượt 2 được cộng 4 điểm, lượt 3 bị trừ 6 điểm, lượt 4 được cộng 8 điểm, cứ như vậy. Sau lượt thứ 75, Bình có bao nhiêu điểm?",
        ["(−2 + 4) + (−6 + 8) + … + (−146 + 148) − 150", "= 2 . 37 − 150 = −76. Vậy Bình có −76 điểm."],
        [2 * k if k % 2 == 0 else -2 * k for k in range(1, 76)], -76)}

C = {
 "tn": [
  ("Tập hợp các chữ cái trong từ “SONG SONG” là", "{S; O; N; G}", ["{S; O; N; G; S; O; N; G}", "{S; O; N}", "{SONG}"], "Mỗi phần tử chỉ viết một lần.", ["tap", []]),
  ("Số nào sau đây là bội của 15?", "45", ["5", "3", "55"], "45 = 15 . 3. Còn 3 và 5 là ước của 15.", ["chia", "15"]),
  ("Hình nào sau đây có tâm đối xứng?", "Hình lục giác đều", ["Hình tam giác đều", "Hình thang cân", "Hình ngũ giác đều"], "Tâm đối xứng là giao điểm ba đường chéo chính.", ["quay"]),
  ("Hình ảnh nào sau đây trong tự nhiên thể hiện rõ tính đối xứng?", "Con chuồn chuồn đang dang cánh", ["Đám mây trên trời", "Hòn đá ven đường", "Vết bùn bắn trên tường"], "Hai nửa thân và cánh đối xứng nhau.", ["guong"])],
 "ds": ("Một cửa hàng tháng Một lỗ 12 triệu đồng, tháng Hai lãi 20 triệu đồng.", [
  ("Tiền lỗ tháng Một được biểu diễn bởi số −12 (triệu đồng).", True, "Lỗ dùng số âm."),
  ("Số đối của số 20 là 20.", False, "Số đối của 20 là −20."),
  ("Số −12 nhỏ hơn số 0.", True, "Mọi số nguyên âm đều nhỏ hơn 0."),
  ("Tính cả hai tháng, cửa hàng lãi 8 triệu đồng.", True, "(−12) + 20 = 8.")], ["truc", [-12, 20]]),
 "tln": [("Tính tổng tất cả các số nguyên là ước của 10.", 0, "Các ước đi thành từng cặp số đối nhau nên tổng bằng 0.", ["truc", [0]]),
         ("Cho hình vuông ABCD có đường chéo BD = 11 cm. Tính tổng độ dài hai đường chéo (đơn vị: cm).", 2 * 11, "Hai đường chéo bằng nhau: 11 . 2 = 22.", ["da", 4])],
 "b1": [9, -2, -17, 0, 14, -8],
 "b2": (-81, 46, -21, -62, 45, 55),
 "b3": (13, 20, 70, 7, -5, -54),
 "b4": ("Số học sinh tham gia đồng diễn trong khoảng từ 300 đến 400 em. Xếp hàng 8, hàng 10 hoặc hàng 12 đều vừa đủ. Tính số học sinh.", [8, 10, 12], 300, 400, "học sinh", "số học sinh"),
 "b51": ("cn", 7, 4),
 "b52": ("Một khu đất hình chữ nhật dài 16 m, rộng 10 m. Trên đó có bồn hoa hình bình hành cạnh đáy 6 m, chiều cao 3 m, phần còn lại trồng cỏ.", 16, 10, 3, "bồn hoa", "6 . 3", 6 * 3, "phần đất trồng cỏ"),
 "b6": ("Một chú kiến xuất phát từ vạch 0 trên thước thẳng: lần 1 bò sang trái 1 cm, lần 2 sang phải 2 cm, lần 3 sang trái 3 cm, lần 4 sang phải 4 cm, cứ như vậy. Sau lần bò thứ 121, kiến cách vạch 0 bao nhiêu xăng-ti-mét, ở bên nào?",
        ["Sang phải là số dương, sang trái là số âm.", "(−1 + 2) + (−3 + 4) + … + (−119 + 120) − 121", "= 1 . 60 − 121 = −61. Kiến cách vạch 0 là 61 cm, ở bên trái."],
        [k if k % 2 == 0 else -k for k in range(1, 122)], -61)}

ra = [de("Đề ôn A", A), de("Đề ôn B", B), de("Đề ôn C", C)]
for d in ra:
    tong = sum(float(c["diem"].replace(",", ".")) for c in d["cau"])
    assert abs(tong - 10) < 1e-9, tong

# không được trùng bài tính, bài tìm x, bài toán thực tế với 9 đề để nộp
def gon(s):
    return "".join(s.split())
nop = gon(" ".join(json.dumps(doc(f)[:45], ensure_ascii=False) for f in FILE))
trung = [f"{d['ten']} {c['nhan']}: {l}" for d in ra for c in d["cau"] if c["nhan"] in ("Bài 2", "Bài 3", "Bài 4", "Bài 5.2", "Bài 6")
         for l in c["de"] if len(gon(l)) > 14 and gon(l.split(") ", 1)[-1] if l[1:3] == ") " else l) in nop and "Rào xung quanh" not in l]
(goc / "de-on.json").write_text(json.dumps(ra, ensure_ascii=False, indent=1), encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print("3 đề, mỗi đề", len(ra[0]["cau"]), "câu, tổng 10 điểm. Dòng trùng với đề nộp:", trung or "không")
