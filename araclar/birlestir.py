"""Bölüm, tablo ve ek dosyalarını tek bir Markdown metninde birleştirir (form doldurma girdisi).
Atıflar bölüm dosyalarında zaten (Yazar vd., Yıl) biçimindedir; EK-1 ekler/ek-1-kaynaklar.md'den alınır.
Kullanım: python3 araclar/birlestir.py <depo_kökü> <çıktı.md>"""
import re, os, sys
R, OUT = sys.argv[1], sys.argv[2]
rd = lambda p: open(os.path.join(R, p), encoding="utf-8").read()
nocom = lambda t: re.sub(r"<!--.*?-->\n?", "", t, flags=re.S)

def tablo(path, level="####"):
    t = nocom(rd(path)).strip()
    return re.sub(r"^# (.+)$", lambda m: f"{level} {m.group(1).replace(' — ', ': ')}", t, count=1, flags=re.M)

b = lambda p: nocom(rd(p)).strip()
parts = [b("bolumler/bolum-0-proje-bilgileri-ve-ozet.md"), b("bolumler/bolum-1-ozgun-deger.md"), b("bolumler/bolum-2-yontem.md")]
b3 = b("bolumler/bolum-3-proje-yonetimi.md")
b3 = re.sub(r"Tablo: `tablolar/tablo-is-zaman-cizelgesi.md`\n\n(\|.*\n)+", lambda m: tablo("tablolar/tablo-is-zaman-cizelgesi.md") + "\n", b3)
b3 = re.sub(r"(- İP\d: `tablolar/tablo-ip-0\d.md`\n?)+", lambda m: "\n\n".join(tablo(f"tablolar/tablo-ip-0{i}.md") for i in range(1, 7)) + "\n", b3)
b3 = b3.replace("Tablo: `tablolar/tablo-arastirma-olanaklari.md`", tablo("tablolar/tablo-arastirma-olanaklari.md"))
b3 = b3.replace(" ayrı tablolarda verilmiştir:", " aşağıdaki tablolarda verilmiştir:")
parts.append(b3)
parts.append(b("bolumler/bolum-4-yaygin-etki.md").replace("Tablo: `tablolar/tablo-ongorulen-ciktilar.md`", tablo("tablolar/tablo-ongorulen-ciktilar.md")))
parts.append(b("bolumler/bolum-5-belirtmek-istenen-diger-konular.md"))
govde = "\n\n---\n\n".join(parts)
if re.search(r"\[#\d", govde): raise SystemExit("Çevrilmemiş [#N] atıfı var: önce araclar/atif_cevir.py")
ek1 = b("ekler/ek-1-kaynaklar.md")
ek2 = b("ekler/ek-2-butce-ve-gerekcesi.md")
ek3 = "# EK-3: Proje Ekibinin Diğer Projeleri ve Güncel Yayınları\n\nBu ek, TÜBİTAK Proje Başvuru Sistemi (PBS) tarafından otomatik olarak oluşturulur."
open(OUT, "w", encoding="utf-8").write(govde + "\n\n---\n\n" + ek1 + "\n\n---\n\n" + ek2 + "\n\n---\n\n" + ek3 + "\n")
print("ok", OUT)
