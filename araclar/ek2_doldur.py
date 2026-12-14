import sys, copy
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

SABLON = sys.argv[1]; OUT = sys.argv[2]
d = Document(SABLON)  # TÜBİTAK sitesindeki resmî EK-2 şablonu (.docx)
T = d.tables

def put(cell, text, bold=False):
    ps = cell.paragraphs
    for p in ps[1:]: p._p.getparent().remove(p._p)
    p = ps[0]
    for r in list(p.runs): r._r.getparent().remove(r._r)
    r = p.add_run(text); r.font.name = "Arial"; r.font.size = Pt(8); r.bold = bold
    r.font.color.rgb = RGBColor(0, 0, 0)

def ensure_rows(t, first_data, n, last_fixed=0):
    """first_data: ilk veri satırı indeksi; last_fixed: sondaki TOPLAM gibi sabit satır sayısı."""
    while len(t.rows) - first_data - last_fixed < n:
        src = t.rows[len(t.rows) - 1 - last_fixed]._tr
        src.addnext(copy.deepcopy(src))
    return list(t.rows)[first_data:len(t.rows) - last_fixed]

Y = "[YAZAR]"
# 0: Genel bütçe tablosu — yalnızca TÜBİTAK satırı; tutarlar yazar tarafından girilecek
for ci in range(1, 9):
    put(T[0].cell(1, ci), Y)

# 1: Makine-teçhizat
rows = ensure_rows(T[1], 2, 2)
mak = [
    ("Çok çekirdekli iş istasyonu, 1 adet [YAZAR: marka/model]",
     "Stres testi ve optimizasyonda çok sayıda senaryonun ve tekrarın paralel çalıştırılması (İP3, İP4, İP5). Kurumdaki yüksek performanslı bilgisayarlar yeterli olursa bu kalem çıkarılacaktır.",
     "[YAZAR: proforma faturadaki teknik özellikler]", Y),
    ("Şifreli veri depolama birimi, 1 adet [YAZAR: marka/model]",
     "Kimliksizleştirilmiş HBYS ve zaman-hareket veri setlerinin KVKK'ya uygun, erişimi proje ekibiyle sınırlı biçimde saklanması (İP1–İP6).",
     "[YAZAR: proforma faturadaki teknik özellikler]", Y),
]
for r, v in zip(rows, mak):
    for c, x in zip(r.cells, v): put(c, x)
for r in rows[len(mak):]: r._tr.getparent().remove(r._tr)

# 2: Sarf
rows = ensure_rows(T[2], 2, 3)
sarf = [
    ("Zaman-hareket gözlemi için veri toplama malzemesi (tablet uygulaması veya basılı formlar)", "HBYS'de zaman damgası bulunmayan süreç adımlarının farklı vardiya ve günlerde kaydedilmesi (İP1).", Y),
    ("Masa başı tatbikat materyalleri", "Klinik ekiple yapılacak masa başı tatbikatlarında senaryo kartları ve değerlendirme formları (İP6).", Y),
    ("Kırtasiye", "Proje yürütümü ve tatbikatlar için genel kırtasiye gereksinimi (İP1–İP6).", Y),
]
for r, v in zip(rows, sarf):
    for c, x in zip(r.cells, v): put(c, x)

# 3: Hizmet alımı
rows = ensure_rows(T[3], 2, 2)
hiz = [
    ("Sunucu barındırma hizmeti", Y,
     "Senaryo analiz arayüzünün klinik ekip tarafından erişilebilmesi ve masa başı tatbikatlarda kullanılması (İP5, İP6). Arayüz kişisel veri içermez.", Y),
    ("Açık erişim yayın ücreti", "İlgili dergi",
     "Proje makalelerinin açık erişimle yayımlanması. [DOĞRULANACAK: yayın ücretinin 1001 kapsamında desteklenip desteklenmediği]", Y),
]
for r, v in zip(rows, hiz):
    for c, x in zip(r.cells, v): put(c, x)
for r in rows[len(hiz):]: r._tr.getparent().remove(r._tr)

# 4: Temsil ve tanıtma (satır etiketleri formda hazır)
tt = {
    "Web Sitesi": (Y, "Proje web sayfası; sonuçların, rehberin ve infografiklerin geniş kitleyle paylaşılması (Bölüm 4.3)."),
    "Çalıştay/Toplantılarda İkram": (Y, "Proje sonunda uygulayıcılara yönelik çalıştay ve sonuç toplantısı (Bölüm 4.3)."),
    "Kırtasiye/Sarf": (Y, "Kullanım rehberi, politika notu ve tatbikat senaryo setinin basımı (Bölüm 4.3)."),
}
for r in T[4].rows[2:-1]:
    lab = r.cells[0].text.strip()
    for k, (kim, ger) in tt.items():
        if lab.startswith(k):
            put(r.cells[1], kim); put(r.cells[2], ger); put(r.cells[3], Y)

# Saha çalışması tabloları (5–10): projede saha çalışması öngörülmediği için boş bırakılır.

# 11: Saha dışı seyahat
for r in T[11].rows[2:]:
    if r.cells[0].text.strip().startswith("Yurt İçi / Yurt Dışı Seyahat"):
        put(r.cells[-1], "[YAZAR] (sonuçların ulusal ve uluslararası kongrelerde sunulması)")

# 12: Bursiyer
rows = ensure_rows(T[12], 2, 3, last_fixed=1)
burs = [
    ("Doktora (endüstri mühendisliği; İP2–İP5: dijital ikiz geliştirme, kalibrasyon, stres testi, optimizasyon)", "[YAZAR] (öneri: 30)", "32.500", Y),
    ("Yüksek Lisans (İP1, İP4: HBYS verisinin hazırlanması, girdi analizi, senaryo deneyleri)", "[YAZAR] (öneri: 18)", "22.500", Y),
    ("Lisans (İP1: zaman-hareket gözlemleri)", "[YAZAR] (öneri: 12)", "6.000", Y),
]
for r, v in zip(rows, burs):
    for c, x in zip(r.cells, v): put(c, x)
put(T[12].rows[-1].cells[-1], Y)

# 14: Yardımcı personel öngörülmemektedir (boş bırakılır).
d.save(OUT)
print("ok")
