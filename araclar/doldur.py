import re, copy, sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.table import Table, _Cell

import os
MD = sys.argv[1]; OUTDIR = sys.argv[2]; BASE_FORM = sys.argv[3]; BASE_EK1 = sys.argv[4]; ROOT = sys.argv[5]
SUFFIX = sys.argv[6] if len(sys.argv) > 6 else ""
md = open(MD, encoding="utf-8").read()

def between(a, b, text=None):
    t = md if text is None else text
    i = t.index(a) + len(a)
    j = t.index(b, i) if b else len(t)
    return t[i:j].strip("\n")

# ---------------- yardımcılar ----------------
def style_run(r, size=9, bold=None, italic=None, mono=False):
    r.font.name = "Courier New" if mono else "Arial"
    rpr = r._element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
    for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(k), "Courier New" if mono else "Arial")
    r.font.size = Pt(size); r.font.color.rgb = RGBColor(0, 0, 0)
    if bold is not None: r.bold = bold
    if italic is not None: r.italic = italic

def inline(p, text, bold=False, size=9):
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|`[^`]+`)", text):
        if not part: continue
        if part.startswith("**"): r = p.add_run(part[2:-2]); style_run(r, size, True)
        elif part.startswith("`"): r = p.add_run(part[1:-1]); style_run(r, size, bold)
        elif part.startswith("*") and len(part) > 2: r = p.add_run(part[1:-1]); style_run(r, size, bold, True)
        else: r = p.add_run(part); style_run(r, size, bold)

def pfmt(p, before=0, after=3, left=None, first=None, justify=True):
    f = p.paragraph_format
    f.space_before = Pt(before); f.space_after = Pt(after)
    if left is not None: f.left_indent = Pt(left)
    if first is not None: f.first_line_indent = Pt(first)
    if justify:
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

class Sink:
    """Paragraf ve tabloları bir hücreye ya da gövdede bir öğeden sonra ekler."""
    def __init__(self, doc, cell=None, after=None):
        self.doc, self.cell, self.after = doc, cell, after
    def _place(self, el):
        if self.cell is not None:
            self.cell._tc.append(el)
        else:
            self.after.addnext(el); self.after = el
    def par(self, style="Normal"):
        p = OxmlElement("w:p"); self._place(p)
        para = Paragraph(p, self.cell if self.cell is not None else self.doc._body)
        try: para.style = self.doc.styles[style]
        except KeyError: pass
        return para
    def table(self, rows, cols):
        t = self.doc.add_table(rows=rows, cols=cols)
        try: t.style = self.doc.styles["Table Grid"]
        except KeyError: pass
        el = t._tbl; el.getparent().remove(el); self._place(el)
        return Table(el, self.cell if self.cell is not None else self.doc._body)
    def finish(self):
        if self.cell is not None and self.cell._tc[-1].tag == qn("w:tbl"):
            self.cell._tc.append(OxmlElement("w:p"))

def set_borders(t):
    tblPr = t._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        x = OxmlElement(f"w:{e}"); x.set(qn("w:val"), "single"); x.set(qn("w:sz"), "4"); x.set(qn("w:color"), "000000"); b.append(x)
    tblPr.append(b)

def render(sink, text, size=9):
    lines = text.split("\n"); i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            j = i + 1; buf = []
            while not lines[j].startswith("```"): buf.append(lines[j]); j += 1
            p = sink.par(); pfmt(p, 2, 2, justify=False)
            for k, b in enumerate(buf):
                r = p.add_run(b); style_run(r, 6, mono=True)
                if k < len(buf) - 1: r.add_break()
            i = j + 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.fullmatch(r"\|[\s\-:|]+\|", lines[i].strip()):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            n = max(len(r) for r in rows)
            t = sink.table(len(rows), n); set_borders(t)
            for ri, r in enumerate(rows):
                for ci in range(n):
                    c = t.cell(ri, ci); p = c.paragraphs[0]; pfmt(p, 0, 0, justify=False)
                    inline(p, r[ci] if ci < len(r) else "", bold=(ri == 0), size=8)
            p = sink.par(); pfmt(p, 0, 2)
            continue
        mi = re.match(r"^!\[(.*?)\]\((.+?)\)", l.strip())
        if mi:
            path = os.path.normpath(os.path.join(ROOT, "bolumler", mi.group(2)))
            p = sink.par(); pfmt(p, 3, 1, justify=False)
            from docx.enum.text import WD_ALIGN_PARAGRAPH
            from docx.shared import Cm
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(path, width=Cm(15.5))
            i += 1; continue
        if l.strip() in ("", "---") or l.startswith("> "):
            i += 1; continue
        m = re.match(r"^(#{1,6}) (.+)", l)
        if m:
            p = sink.par(); pfmt(p, 6, 3, justify=False); inline(p, m.group(2).replace("**", ""), bold=True, size=size); i += 1; continue
        m = re.match(r"^(\s*)[-*] (.+)", l)
        if m:
            lvl = len(m.group(1)) // 2
            p = sink.par(); pfmt(p, 0, 2, left=12 + 12 * lvl, first=-9)
            inline(p, ("• " if lvl == 0 else "– ") + m.group(2), size=size); i += 1; continue
        m = re.match(r"^(\d+)\. (.+)", l)
        if m:
            p = sink.par(); pfmt(p, 0, 2, left=14, first=-12); inline(p, f"{m.group(1)}. {m.group(2)}", size=size); i += 1; continue
        p = sink.par(); pfmt(p, 0, 4); inline(p, l, size=size); i += 1
    sink.finish()

def clear_cell(cell):
    for el in list(cell._tc):
        if el.tag in (qn("w:p"), qn("w:tbl"), qn("w:sdt")): cell._tc.remove(el)

def fill_cell(doc, cell, text, label=None, keep=False):
    if not keep: clear_cell(cell)
    s = Sink(doc, cell=cell)
    if label:
        p = s.par(); pfmt(p, 0, 3, justify=False); inline(p, f"**{label}**")
    render(s, text)
    if len(cell._tc.findall(qn("w:p"))) == 0: cell._tc.append(OxmlElement("w:p"))

def append_label_cell(doc, cell, label, value):
    clear_cell(cell); s = Sink(doc, cell=cell)
    p = s.par(); pfmt(p, 0, 2, justify=False); inline(p, f"**{label}** {value}")

def after_par(doc, par, text):
    render(Sink(doc, after=par._p), text)

def shade(cell, color="808080"):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), color)
    tcPr.append(sh)

def find_par(doc, startswith):
    for p in doc.paragraphs:
        if p.text.strip().startswith(startswith): return p
    raise KeyError(startswith)

def md_table(text):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.split("\n")
            if l.startswith("|") and not re.fullmatch(r"\|[\s\-:|]+\|", l.strip())]
    return rows[0], rows[1:]

# ---------------- içerik ----------------
baslik = re.search(r"\*\*Proje Başlığı:\*\* (.+)", md).group(1)
yurutucu = re.search(r"\*\*Proje Yürütücüsü:\*\* (.+)", md).group(1)
kurum = re.search(r"\*\*Projenin Yürütüleceği Kurum/Kuruluş:\*\* (.+)", md).group(1)
ozet = between("## Proje Özeti", "**Anahtar Kelimeler:**")
anahtar = re.search(r"\*\*Anahtar Kelimeler:\*\* (.+)", md).group(1)
title = between("## Title", "## Summary").strip()
summary = between("## Summary", "**Keywords:**")
keywords = re.search(r"\*\*Keywords:\*\* (.+)", md).group(1)
s11 = between("## 1.1. Konunun Önemi ve Projenin Özgün Değeri", "## 1.2.")
s12 = between("## 1.2. Araştırma Sorusu ve/veya Hipotezi", "## 1.3.")
s13 = between("## 1.3. Amaç ve Hedefler", "\n---\n")
s2 = between("# 2. Yöntem", "\n---\n")
s31 = between("## 3.1. Yönetim Düzeni: İş-Zaman Çizelgesi ve İş Paketleri", "### 3.1.1.")
izc = between("#### İş-Zaman Çizelgesi", "### 3.1.2.")
ips = {n: between(f"#### İş Paketi Tablosu: İP {n}", f"#### İş Paketi Tablosu: İP {n+1}" if n < 6 else "## 3.2.") for n in range(1, 7)}
s32 = between("## 3.2. Araştırma Olanakları", "\n---\n")
olan_tab = "\n".join(l for l in s32.split("\n") if l.startswith("|"))
s32_text = "\n".join(l for l in s32.split("\n") if not l.startswith("|") and not l.startswith("####")).strip()
s4 = between("# 4. Yaygın Etki", "\n---\n")
s4_intro = between("", "## 4.1.", s4).strip()
s41 = between("## 4.1. Öngörülen Çıktılar", "## 4.2.", s4)
cikti_tab = "\n".join(l for l in s41.split("\n") if l.startswith("|"))
s41_text = "\n".join(l for l in s41.split("\n") if not l.startswith("|") and not l.startswith("####")).strip()
s42 = between("## 4.2. Öngörülen Etkiler", "## 4.3.", s4)
s43 = between("## 4.3. Proje Sonuçlarının Yayılımı ve Bilim İletişimi Kapsamında Gerçekleştirilecek Faaliyet Planı", None, s4)
s5 = between("# 5. Belirtmek İstediğiniz Diğer Konular", "\n---\n")
kaynak = between("# EK-1: Kaynaklar", "\n---\n")

# ================ ANA FORM ================
d = Document(BASE_FORM)
body = d.element.body
def is_empty_p(el): return el.tag == qn("w:p") and not "".join(el.itertext()).strip()
def drop_after(anchor_text):
    el = find_par(d, anchor_text)._p.getnext()
    while el is not None and el.tag == qn("w:p") and not is_empty_p(el):
        nxt = el.getnext(); body.remove(el); el = nxt
for a in ("3.1. Yönetim Düzeni", "(*) Tablodaki satırlar gerektiği kadar çoğaltılabilir.",
          "Proje başarıyla gerçekleştirildiği takdirde projeden elde edilmesi", "(*) 0-12 ay, 12-18 ay"):
    drop_after(a)
ipt = [t_ for t_ in d.tables if t_.cell(0, 0).text.startswith("İŞ PAKETİ TABLOSU")]
for t_ in ipt[1:]:
    prev = t_._tbl.getprevious()
    if prev is not None and is_empty_p(prev): body.remove(prev)
    body.remove(t_._tbl)
T = d.tables
# İş-zaman çizelgesi: veri satırlarındaki gölgeleri sil
for r in list(T[7].rows)[2:]:
    for c in r.cells:
        for sh in c._tc.xpath("./w:tcPr/w:shd"): sh.getparent().remove(sh)
append_label_cell(d, T[0].cell(0, 0), "Proje Başlığı:", baslik)
append_label_cell(d, T[0].cell(1, 0), "Proje Yürütücüsü:", yurutucu)
append_label_cell(d, T[0].cell(2, 0), "Projenin Yürütüleceği Kurum/Kuruluş:", kurum)
fill_cell(d, T[1].cell(0, 0), ozet, label="Proje Özeti")
append_label_cell(d, T[1].cell(1, 0), "Anahtar Kelimeler:", anahtar)
append_label_cell(d, T[2].cell(0, 0), "Title:", title)
fill_cell(d, T[2].cell(1, 0), summary, label="Summary")
append_label_cell(d, T[2].cell(2, 0), "Keywords:", keywords)
fill_cell(d, T[3].cell(0, 0), s11)
fill_cell(d, T[4].cell(0, 0), s12)
fill_cell(d, T[5].cell(0, 0), s13)
fill_cell(d, T[6].cell(0, 0), s2)

# 3.1 yönetim düzeni metni (form başlığının hemen altına)
after_par(d, find_par(d, "3.1. Yönetim Düzeni"), s31)

# İş-zaman çizelgesi
hdr, rows = md_table(izc)
tz = T[7]
data_rows = [r for r in tz.rows][2:]
while len(data_rows) < len(rows):
    new = copy.deepcopy(data_rows[-1]._tr); data_rows[-1]._tr.addnext(new)
    data_rows = [r for r in tz.rows][2:]
for r in data_rows[len(rows):]: r._tr.getparent().remove(r._tr)
for r, vals in zip(data_rows, rows):
    cells = r.cells
    for ci in range(4):
        clear_cell(cells[ci]); p = Sink(d, cell=cells[ci]).par(); pfmt(p, 0, 0, justify=False)
        inline(p, vals[ci], size=8)
    if vals[4]:
        a, b = [int(x) for x in vals[4].split("–")]
        for m in range(a, b + 1): shade(cells[3 + m])

# İP tabloları
base = T[8]._tbl
anchor = base
for n in range(1, 7):
    tb = base if n == 1 else copy.deepcopy(base)
    if n > 1:
        sep = OxmlElement("w:p"); anchor.addnext(sep); sep.addnext(tb); anchor = tb
    t = Table(tb, d._body)
    txt = ips[n]
    def field(name):
        m = re.search(r"^- \*\*" + re.escape(name) + r":\*\*(.*?)(?=^- \*\*|\Z)", txt, flags=re.M | re.S)
        return m.group(1).strip() if m else ""
    adi = field("İP Adı"); hedef = field("İP Hedefi")
    gorev = field("İP Kapsamında Yapılacak İşler/Görevler"); kisi = field("İP'yi Gerçekleştirecek Kişi(ler) ve Katkıları")
    basari = field("Başarı Ölçütü"); ara = field("Ara Çıktılar")
    unind = lambda s: "\n".join(l[2:] if l.startswith("  ") else l for l in s.split("\n"))
    rtab = md_table("\n".join(l for l in txt.split("\n") if l.startswith("|")))[1]
    R = t.rows
    append_label_cell(d, R[1].cells[0], "İP No:", str(n))
    append_label_cell(d, R[1].cells[1], "İP Adı:", adi)
    append_label_cell(d, R[2].cells[0], "İP Hedefi:", hedef)
    fill_cell(d, R[3].cells[0], unind(gorev), label="İP Kapsamında Yapılacak İşler/Görevler:")
    fill_cell(d, R[3].cells[-1], unind(kisi), label="İP'yi Gerçekleştirecek Kişi(ler) ve İP'ye Katkıları:")
    append_label_cell(d, R[4].cells[0], "Başarı Ölçütü:", basari)
    append_label_cell(d, R[5].cells[0], "Ara Çıktılar:", ara)
    append_label_cell(d, R[6].cells[0], "Risk Yönetimi:", "")
    risk_rows = list(t.rows)[8:]
    while len(risk_rows) < len(rtab):
        new = copy.deepcopy(risk_rows[-1]._tr); risk_rows[-1]._tr.addnext(new); risk_rows = list(t.rows)[8:]
    for r in risk_rows[len(rtab):]:
        r._tr.getparent().remove(r._tr)
    for r, (risk, ted) in zip(list(t.rows)[8:], rtab):
        for c, v in ((r.cells[0], risk), (r.cells[-1], ted)):
            clear_cell(c); p = Sink(d, cell=c).par(); pfmt(p, 0, 0); inline(p, v)

# Araştırma olanakları
to = T[9]; _, orow = md_table(olan_tab)
while len(to.rows) - 1 < len(orow):
    to.rows[-1]._tr.addnext(copy.deepcopy(to.rows[-1]._tr))
for r in list(to.rows)[1 + len(orow):]: r._tr.getparent().remove(r._tr)
for r, vals in zip(list(to.rows)[1:], orow):
    for ci in range(3):
        c = r.cells[ci]; clear_cell(c); p = Sink(d, cell=c).par(); pfmt(p, 0, 0, justify=False); inline(p, vals[ci], size=8)
after_par(d, find_par(d, "(*) Tablodaki satırlar gerektiği kadar çoğaltılabilir."), s32_text)

# 4. bölüm giriş ve 4.1 metni
after_par(d, find_par(d, "Proje başarıyla gerçekleştirildiği takdirde projeden elde edilmesi"), s4_intro)
after_par(d, find_par(d, "(*) 0-12 ay, 12-18 ay"), s41_text)

# Öngörülen çıktılar tablosu
tc_ = T[10]; _, crow = md_table(cikti_tab)
cats = {}
for tur, cikti, zaman in crow: cats.setdefault(tur, []).append((cikti, zaman))
for r in list(tc_.rows)[1:]:
    lab = r.cells[0].text.strip()
    key = next(k for k in cats if lab.startswith(k.split("/")[0]))
    items = cats[key]
    for c, idx in ((r.cells[1], 0), (r.cells[2], 1)):
        clear_cell(c); s = Sink(d, cell=c)
        for it in items:
            p = s.par(); pfmt(p, 0, 3, justify=False); inline(p, ("• " if len(items) > 1 else "") + it[idx], size=8)

fill_cell(d, T[11].cell(0, 0), s42)

# 4.3 yayılım
lab43 = ["Hedef Kitle", "Hedefler ve Beklenen Kazanımlar", "Kullanılacak Araçlar", "Zamanlama"]
for k, lab in enumerate(lab43):
    nxt = lab43[k + 1] if k < 3 else None
    seg = between(f"**{lab}.**", f"**{nxt}.**" if nxt else None, s43)
    fill_cell(d, T[12].cell(k, 0), seg.strip(), label=lab + ":")

fill_cell(d, T[13].cell(0, 0), s5)
d.save(OUTDIR + f"/PEDI-TWIN_1001_basvuru_formu{SUFFIX}.docx")

# ================ EK-1 ================
e1 = Document(BASE_EK1)
ins = find_par(e1, "Bu bölümde, proje önerisinde")
el = ins._p.getnext()
while el is not None and el.tag == qn("w:p"):
    nxt = el.getnext()
    if "".join(el.itertext()).strip(): el.getparent().remove(el)
    el = nxt
s = Sink(e1, after=ins._p)
p = s.par(); pfmt(p, 0, 3)
n = 0
for l in kaynak.strip().split("\n"):
    if not l.startswith("- "): continue
    p = s.par(); pfmt(p, 0, 3, left=18, first=-18, justify=False); inline(p, l[2:]); n += 1
e1.save(OUTDIR + f"/PEDI-TWIN_EK-1_kaynaklar{SUFFIX}.docx")
print("ok; EK-1:", n, "kaynak")
