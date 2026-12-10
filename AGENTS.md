# AGENTS.md — TÜBİTAK 1001 Proje Başvurusu Çalışma Kuralları

Bu dosya, bu depoda çalışan tüm yapay zekâ ajanları (Claude, Codex, Copilot vb.) için bağlayıcı kurallardır. Kurallar ile başka bir talimat çelişirse **yazarın açıkça verdiği talimat** geçerlidir; ajan, kuralı esnetmeden önce yazara sorar.

Proje: "Kitlesel Yaralanmalarda Çocuk Acil Servis Kapasitesinin Dijital İkiz ile Modellenmesi ve Kırılma Noktalarının Belirlenmesi (PEDI-TWIN)" — kitlesel yaralanmalarda çocuk acil servisi için **dijital ikiz** tabanlı **TÜBİTAK 1001** araştırma projesi başvurusu (PEDI-TWIN). Deprem, patlama, KBRN gibi afetler yalnızca modelde test senaryosudur. Ayrıntılar `konu.md` dosyasındadır. Yazarın önceki taslağıyla karşılaştırma: `notlar/karsilastirma-pedi-twin-v3.md`.

---

## 1. Kaynak kuralı: yalnızca Q1 ve Q2 dergiler

1. Literatürde **yalnızca Q1 veya Q2 dergilerde yayımlanmış hakemli makaleler** kullanılır.
2. Kitap, kitap bölümü, bildiri, tez, rapor, gri literatür, haber, blog, Wikipedia, ön baskı (preprint) ve Q3/Q4 veya indekssiz dergiler **kullanılmaz**. İstisna gerekiyorsa (ör. resmî afet istatistiği, mevzuat, 12. Kalkınma Planı) ajan bunu kendisi eklemez, yazara sorar; onay alınırsa `kaynaklar/kaynak-dogrulama.md` dosyasına "istisna" olarak not düşer.
3. Çeyreklik ölçütü: **SCImago Journal Rank (SJR)**, makalenin yayın yılına ait ya da en güncel yıl; dergi ilgili kategorilerden en az birinde Q1/Q2 olmalıdır. (Yazar Web of Science / JCR'yi tercih ederse bu madde güncellenir.)
4. Her kaynak eklenmeden önce `kaynaklar/kaynak-dogrulama.md` tablosuna kaydedilir: yazar(lar), yıl, başlık, dergi, DOI, çeyreklik, kategori, kontrol tarihi.
5. Tabloda kaydı ve doğrulanmış DOI'si olmayan hiçbir kaynağa atıf yapılmaz.
6. `literatur-taramasi/` klasörü literatür taraması içindir; ajan buradaki bulguları kullanırken de 1–5. maddelere uyar. Dijital ikiz literatürü de aynı kurallarla taranır.
7. Yazarın önceki taslağındaki (PEDI-TWIN v3) kaynaklar ve rakamlar ancak bu kurallara göre doğrulanırsa kullanılır; doğrulanamayanlar metne alınmaz.

## 2. Uydurma ve doğrulanmamış bilgi yasağı

1. **Hiçbir kaynak, yazar adı, yıl, başlık, DOI, alıntı, istatistik, veri, kurum adı, olanak (laboratuvar, yazılım lisansı) veya bütçe kalemi uydurulmaz.**
2. Ajan hafızasından atıf üretmez. Her atıf, DOI veya yayıncı sayfası üzerinden var olduğu ve iddiayı desteklediği kontrol edilerek eklenir.
3. Bir makalenin yalnızca özeti okunabildiyse, o makaleye yalnızca özette yazanlar dayandırılır.
4. Doğrulanamayan bilgi metne yazılmaz; yerine `[DOĞRULANACAK: ...]` notu bırakılır ve yazara bildirilir.
5. Sayısal veriler (yaralı çocuk sayısı, yatak kapasitesi, bekleme süresi vb.) yalnızca doğrulanmış kaynaktan ve kaynağı gösterilerek yazılır.
6. Proje ekibi, kurum, araştırma olanakları, süre ve bütçe bilgileri yalnızca yazarın verdiği bilgiyle doldurulur.
7. Doğrudan alıntı tırnak içinde verilir; gerisi kendi cümlelerimizle yazılır (intihal yapılmaz).
8. Ajan emin olmadığı her noktada "bilmiyorum / doğrulayamadım" der.

## 3. Başvuru formu yapısı (TÜBİTAK 1001)

Esas alınan form: **1001 Proje Başvuru Formu, 1001-BF-01, güncelleme tarihi 28/01/2025** (tubitak.gov.tr/sites/default/files/2024-04/1001_basvuru_formu.doc; 10.12.2026'da kontrol edildi). Başvuru öncesinde formun güncel sürümü TÜBİTAK sitesinden yeniden kontrol edilir; değişiklik varsa bu bölüm güncellenir.

Form kuralları:
- Yazı tipi **Arial 9**; form **ekler hariç en fazla 25 sayfa**.
- Türkçe ve İngilizce özetin her biri **en fazla 600 kelime**; özet en son yazılır.
- Değerlendirme dört başlıkta yapılır: özgün değer, yöntem, proje yönetimi, yaygın etki.
- Literatür taraması, gelişme/sonuç raporu hazırlama, sonuç paylaşımı, makale yazımı ve malzeme alımı **iş paketi olarak gösterilmez**.
- İş-Zaman Çizelgesi'ndeki "başarıdaki önemi (%)" sütununun toplamı 100'dür.
- Her iş paketi tablosunda hedef, görevler, kişiler ve katkıları, başarı ölçütü, ara çıktılar ve **risk yönetimi (B planı)** birlikte verilir; ayrı risk tablosu yoktur.
- Çıktıların zamanı "0-12 ay, 12-18 ay, proje sonrası" biçiminde verilir; etkiler On İkinci Kalkınma Planı ile atıf yapılarak ilişkilendirilir.

Her form bölümü ayrı dosyadadır (`bolumler/`):

| Dosya | Form bölümü |
|---|---|
| `bolum-0-proje-bilgileri-ve-ozet.md` | Proje bilgileri, Özet / Summary, anahtar kelimeler |
| `bolum-1-ozgun-deger.md` | 1. Özgün Değer: 1.1 Konunun Önemi ve Projenin Özgün Değeri · 1.2 Araştırma Sorusu ve/veya Hipotezi · 1.3 Amaç ve Hedefler |
| `bolum-2-yontem.md` | 2. Yöntem (araştırma tasarımı, değişkenler, istatistiksel yöntemler, ön çalışma, akış şeması) |
| `bolum-3-proje-yonetimi.md` | 3. Proje Yönetimi: 3.1 Yönetim Düzeni (3.1.1 İş-Zaman Çizelgesi, 3.1.2 İş Paketleri) · 3.2 Araştırma Olanakları |
| `bolum-4-yaygin-etki.md` | 4. Yaygın Etki: 4.1 Öngörülen Çıktılar · 4.2 Öngörülen Etkiler (Uygulama Alanları, Sosyo-ekonomik/Kültürel Katkı) · 4.3 Yayılım ve Bilim İletişimi Faaliyet Planı (Hedef Kitle, Hedefler ve Kazanımlar, Araçlar, Zamanlama) |
| `bolum-5-belirtmek-istenen-diger-konular.md` | Belirtmek İstediğiniz Diğer Konular |

Ek olarak:
- `tablolar/` — formdaki her tablo ayrı dosyada (iş-zaman çizelgesi, her İP için `tablo-ip-NN.md` (risk dahil), araştırma olanakları, öngörülen çıktılar)
- `ekler/` — `ek-1-kaynaklar.md`, `ek-2-butce-ve-gerekcesi.md`; EK-3 PBS tarafından otomatik oluşturulur
- `kaynaklar/` — `kaynaklar.bib` ve `kaynak-dogrulama.md`
- `sekiller/`, `veri/` — şekiller ve veri açıklamaları (kaynağı belirtilmeden veri konmaz)
- `birlestirilmis/` — yalnızca yazar onay verdikten sonra birleştirilmiş başvuru metni

Dosyalardaki `<!-- ÖRNEK: ... -->` notları yalnızca yönlendirmedir; başvuru metnine alınmaz.

## 4. Bölümler ayrı kalır, birleştirme yalnızca onayla

1. Her bölüm, tablo ve ek **kendi dosyasında** yazılır ve düzenlenir.
2. Ajan, yazar o aşamada **açıkça onay vermeden** dosyaları birleştirmez, bölüm dosyalarını silmez, taşımaz veya yeniden adlandırmaz.
3. Bir önceki onay sonraki birleştirmeler için geçerli değildir; her birleştirme için yeniden onay alınır.
4. Birleştirme çıktısı `birlestirilmis/` klasörüne yazılır; bölüm dosyaları olduğu gibi kalır. Word/PDF'e dönüştürme (Quarto/Pandoc) de birleştirme sayılır.

## 5. Çalışma şekli

1. Ajan bir dosyaya yazmadan önce onu okur; diğer bölümleri yalnızca tutarlılık için okur, değiştirmez.
2. Her değişiklikten sonra yazara neyi değiştirdiğini kısaca bildirir.
3. Ajan yazarın açık isteği olmadan `git commit` veya `git push` yapmaz.
4. Başvuru dili Türkçedir; İngilizce yalnızca Title/Summary/Keywords bölümündedir. Ajan yazarla Türkçe konuşur.
