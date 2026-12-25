#!/usr/bin/env python3
"""Tạo và kiểm tra thể thức .docx.  tao <json> <docx> | kiemtra <docx> <dang|hanhchinh>
Công văn: để "ten_loai": "" và ghi "trich_yeu" (Đảng: "về ...", hành chính: "V/v ...")."""
import json, re, sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_LINE_SPACING as LS
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt

FONT = "Times New Roman"
# Độ rộng chữ đậm Times New Roman (mm trên mỗi pt), đo bằng phông cùng kích thước Liberation Serif.
RONG_TIEU_NGU, RONG_DON_VI = 4.3125, 3.7046
RONG_TIEU_DE_DANG = 4.8483
SO_TRONG = "\u00a0" * 10
CFG = {"dang": dict(le=(20, 20, 30, 17), exact=None, het="."),
       "hanhchinh": dict(le=(20, 20, 30, 17), exact=None, het="./.")}

def para(c, text="", size=14, b=False, i=False, u=False, al=AL.CENTER, after=0, ind=0, exact=None, p=None):
    p = p if p is not None else c.add_paragraph()
    f = p.paragraph_format
    p.alignment, f.space_before, f.space_after = al, Pt(0), Pt(after)
    f.first_line_indent, f.left_indent, f.right_indent = Mm(ind), Mm(0), Mm(0)
    if exact: f.line_spacing_rule, f.line_spacing = LS.EXACTLY, Pt(exact)
    else: f.line_spacing = 1.0
    if text:
        r = p.add_run(text); r.font.size, r.bold, r.italic, r.underline = Pt(size), b, i, u
    return p

def add(p, text, size=14, b=False, i=False):
    r = p.add_run(text); r.font.size, r.bold, r.italic = Pt(size), b, i

def line(c, width, total, gap=4):
    """Đường kẻ liền, dài `width` mm, canh giữa trong vùng rộng `total` mm."""
    p = para(c)
    side = max((total - width) / 2, 0)
    f = p.paragraph_format
    f.left_indent = f.right_indent = Mm(side)
    f.line_spacing_rule, f.line_spacing = LS.EXACTLY, Pt(gap)
    bdr = OxmlElement("w:pBdr"); top = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "6"), ("space", "0"), ("color", "000000")):
        top.set(qn("w:" + k), v)
    bdr.append(top); p._p.get_or_add_pPr().insert(0, bdr)

def dai(text, size, hoa):
    """Ước lượng độ dài dòng chữ (mm)."""
    return len(text) * size * (0.66 if hoa else 0.47) * 0.3528

def table(doc, widths, rows=1):
    t = doc.add_table(rows=rows, cols=len(widths)); t.autofit = False
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for col, w in zip(t.columns, widths):
        col.width = Mm(w)
    cells = [c for r in t.rows for c in r.cells]
    for cell, w in zip(cells, list(widths) * rows):
        cell.width = Mm(w)
        mar = OxmlElement("w:tcMar")
        for side in ("left", "right"):
            e = OxmlElement("w:" + side); e.set(qn("w:w"), "0"); e.set(qn("w:type"), "dxa"); mar.append(e)
        cell._tc.get_or_add_tcPr().append(mar)
    return cells

def first(cell, *a, **k):
    return para(cell, *a, p=cell.paragraphs[0], **k)

def khong_le_tu(s):
    """Nối 2 từ cuối bằng khoảng trắng không ngắt để tránh dòng cuối 1 từ."""
    return " ".join(s.rsplit(" ", 1))

def page_number(sec):
    sec.different_first_page_header_footer = True
    sec.header_distance = Mm(10)
    p = sec.header.paragraphs[0]; p.alignment = AL.CENTER
    fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE"); p._p.append(fld)

def tao(data, out):
    d = lambda k, v="": data.get(k) or v
    loai = data["loai"]; cfg = CFG[loai]; dang = loai == "dang"; ex = cfg["exact"]
    doc = Document()
    st = doc.styles["Normal"]; st.font.name, st.font.size = FONT, Pt(14)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    s = doc.sections[0]; s.page_width, s.page_height = Mm(210), Mm(297)
    s.top_margin, s.bottom_margin, s.left_margin, s.right_margin = map(Mm, cfg["le"])
    page_number(s)
    W = 210 - cfg["le"][2] - cfg["le"][3]
    cv = not d("ten_loai")

    wl = 65; wr = W - wl
    L, R, L2, R2 = table(doc, (wl, wr), rows=2)
    so = d("so", SO_TRONG)
    if so.strip().isdigit(): so = so.strip().zfill(2)
    ngay, thang = d("ngay", "   "), d("thang", "   ")
    if ngay.strip().isdigit(): ngay = ngay.zfill(2)
    if thang.strip() in ("1", "2"): thang = "0" + thang
    date = f"An Hòa, ngày {ngay} tháng {thang} năm {d('nam', '    ')}"
    if dang:
        first(L, "ĐẢNG BỘ XÃ AN HÒA"); para(L, "CHI BỘ CÔNG AN XÃ", b=True); para(L, "*")
        first(L2, f"Số {so}-{data['ky_hieu']}")
        first(R, "ĐẢNG CỘNG SẢN VIỆT NAM", size=15, b=True)
        line(R, RONG_TIEU_DE_DANG * 15, wr)
        first(R2, date, i=True)
        if cv: para(L2, d("trich_yeu"), size=12, i=True)
    else:
        first(L, "CÔNG AN TỈNH GIA LAI", size=13); para(L, "CÔNG AN XÃ AN HÒA", size=13, b=True)
        line(L, RONG_DON_VI * 13 * 0.4, wl, gap=6); first(L2, f"Số: {so}/{data['ky_hieu']}", size=13)
        first(R, "CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", size=12 if wr < 100 else 13, b=True)
        nn = "Độc lập - Tự do - Hạnh phúc"
        co = 13 if wr < 100 else 14
        para(R, nn, size=co, b=True); line(R, RONG_TIEU_NGU * co, wr, gap=6)
        first(R2, date, i=True)
        if cv: para(L2, d("trich_yeu"), size=12).paragraph_format.space_before = Pt(6)

    if not cv:
        para(doc, "").paragraph_format.space_after = Pt(0)
        para(doc, data["ten_loai"], size=15 if dang else 14, b=True)
        para(doc, d("trich_yeu"), b=True)
        if dang: para(doc, "-----", after=12)
        else:
            line(doc, min(dai(d("trich_yeu"), 14, False) * 0.4, W * 0.5), W)
            para(doc, after=6)

    kg = d("kinh_gui", [])
    if kg:
        lead = "Kính trình:" if dang and data.get("ten_loai") == "TỜ TRÌNH" else "Kính gửi:"
        p = para(doc, al=AL.CENTER, after=6); p.paragraph_format.space_before = Pt(12)
        add(p, lead + " ", i=dang)
        if len(kg) == 1: add(p, kg[0] + ("" if dang else "."))
        else:
            for n, x in enumerate(kg):
                para(doc, f"- {x}" + (";" if n < len(kg) - 1 or dang else "."), al=AL.LEFT, ind=0).paragraph_format.left_indent = Mm(60)

    body = lambda **k: para(doc, al=AL.JUSTIFY, after=6, ind=10, exact=ex, **k)
    cc = d("can_cu", [])
    for n, x in enumerate(cc):
        x = x.rstrip(" ;.") + (";" if n < len(cc) - 1 else ".")
        body(text=khong_le_tu(("- " if dang else "") + x), i=not dang)
    items = data["noi_dung"]
    for n, x in enumerate(items):
        if isinstance(x, dict):
            body(text=x["muc"], b=True).paragraph_format.keep_with_next = True
            continue
        if n == len(items) - 1:
            x = x.rstrip(" ./") + cfg["het"]
        x = khong_le_tu(x)
        m = re.match(r"^(\d+\.)(\s.*)$", x, re.S)
        p = body()
        if m: add(p, m[1], b=True); add(p, m[2])
        else: add(p, x)

    L, R = table(doc, (W - 80, 80))
    first(L, "Nơi nhận:", size=14 if dang else 12, b=not dang, i=not dang, u=dang, al=AL.LEFT)
    nn = (["Như trên"] if kg else []) + data["noi_nhan"]
    for n, x in enumerate(nn):
        para(L, f"- {x.rstrip(' .;,')}" + (";" if n < len(nn) - 1 else "."), size=12 if dang else 11, al=AL.LEFT)
    first(R, data["quyen_han"], b=True)
    para(R, data["chuc_vu"], b=not dang)
    for _ in range(6): para(R)
    para(R, data["ho_ten"], b=True)
    tr = R._tc.getparent()
    tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    doc.save(out); print("Đã tạo:", out)

def kiemtra(path, loai):
    cfg = CFG[loai]; doc = Document(path); loi = []
    s = doc.sections[0]; mm = lambda v: round(v / 36000)
    if (mm(s.page_width), mm(s.page_height)) != (210, 297): loi.append("Khổ giấy không phải A4")
    le = tuple(map(mm, (s.top_margin, s.bottom_margin, s.left_margin, s.right_margin)))
    if loai == "dang" and le != cfg["le"]: loi.append(f"Lề {le}, yêu cầu {cfg['le']}")
    if loai == "hanhchinh" and not (20 <= le[0] <= 25 and 20 <= le[1] <= 25 and 30 <= le[2] <= 35 and 15 <= le[3] <= 20):
        loi.append(f"Lề {le} ngoài khung NĐ 30")
    if doc.styles["Normal"].font.name != FONT: loi.append("Phông mặc định không phải Times New Roman")
    fonts = {r.font.name for p in doc.paragraphs for r in p.runs if r.font.name} - {FONT}
    if fonts: loi.append(f"Có phông khác: {fonts}")
    for p in doc.paragraphs:
        if p.alignment == AL.JUSTIFY and p.text.strip():
            f = p.paragraph_format; t = p.text[:40]
            ok = (10,) if loai == "dang" else (10, 13)
            if f.first_line_indent is None or mm(f.first_line_indent) not in ok: loi.append(f"Thụt đầu dòng sai: {t}")
            if f.space_after is None or f.space_after < Pt(6): loi.append(f"Giãn đoạn dưới 6pt: {t}")
            if loai == "dang" and f.line_spacing != 1.0:
                loi.append(f"Giãn dòng không phải Single: {t}")
    cells = [p.text for t in doc.tables for r in t.rows for c in r.cells for p in c.paragraphs]
    text = "\n".join(cells + [p.text for p in doc.paragraphs])
    need = ["ĐẢNG CỘNG SẢN VIỆT NAM", "*", "Nơi nhận:"] if loai == "dang" else \
           ["CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", "Độc lập - Tự do - Hạnh phúc", "Nơi nhận:"]
    loi += [f"Thiếu: {x}" for x in need if x not in text]
    thieu = text.count("[CẦN BỔ SUNG")
    print("\n".join("LỖI: " + x for x in loi) or "Đạt các mục kiểm tra tự động.")
    print(f"Còn {thieu} chỗ [CẦN BỔ SUNG]. Vẫn cần xem lại bằng mắt: ngắt trang, khối ký, viết hoa.")
    return bool(loi)

if __name__ == "__main__":
    if sys.argv[1] == "tao":
        tao(json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3])
    else:
        sys.exit(kiemtra(sys.argv[2], sys.argv[3]))
