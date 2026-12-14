# Araçlar

Başvuru formlarını bölüm dosyalarından üretmek için kullanılan betikler. Bölüm dosyaları değişmez; çıktılar yalnızca yazar onayıyla `birlestirilmis/` klasörüne kopyalanır (AGENTS.md §4).

1. `atif_cevir.py`: `[#N]` atıflarını `kaynaklar/dogrulanmis-kaynaklar-DES.md` listesine göre (Yazar vd., Yıl) biçimine çevirir; metinde atıf yapılan kaynaklardan alfabetik `ekler/ek-1-kaynaklar.md` üretir.
   `python3 araclar/atif_cevir.py kaynaklar/dogrulanmis-kaynaklar-DES.md kaynaklar/eski-numara-doi-haritasi.json`
2. `birlestir.py`: bölüm, tablo ve ekleri tek Markdown dosyasında toplar.
   `python3 araclar/birlestir.py . <birlesik.md>`
3. `doldur.py` (python-docx gerekir): ana formu ve EK-1'i doldurur. Şablon olarak git'teki önceki doldurulmuş form (resmî 1001-BF-01 şablonundan üretilmiştir) sıfırlanarak kullanılır; Word otomasyonu kullanılmaz.
   `python araclar/doldur.py <birlesik.md> <çıktı_klasörü> <temel_form.docx> <temel_ek1.docx> <depo_kökü> _v5`
   Temel dosyalar: `git show a6a3743:birlestirilmis/tubitak-formlari/PEDI-TWIN_1001_basvuru_formu.docx` ve `..._EK-1_kaynaklar.docx`.
4. `ek2_doldur.py`: TÜBİTAK sitesindeki resmî EK-2 şablonunu (.docx) doldurur; tutarlar [YAZAR] olarak kalır.
   `python araclar/ek2_doldur.py <ek-2_sablon.docx> <çıktı.docx>`
