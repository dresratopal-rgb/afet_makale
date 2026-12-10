# Karşılaştırma: PEDI-TWIN v3 (önceki taslak) ve depo taslağı v1

Tarih: 10.12.2026. Karşılaştırılan dosyalar: `PEDI-TWIN_v3_Final.docx` (yazarın önceki taslağı) ve `birlestirilmis/basvuru-taslak-v1.md` (3 Aralık taslağı).

## 1. Form sürümü (en önemli bulgu)

| | PEDI-TWIN v3 | Depo taslağı v1 |
|---|---|---|
| Form | 1001-BF-01, güncelleme **28/01/2025** (TÜBİTAK sitesindeki güncel form) | 1001BF-01, güncelleme 02/01/2024 (**eski form**) |
| Bölüm 1 | 1.1 Önem ve özgün değer · 1.2 Araştırma sorusu/hipotez · 1.3 Amaç ve hedefler | 1.1 ve 1.2 (eski düzen) |
| Risk | Her iş paketi tablosunun içinde | Ayrı "3.2 Risk Yönetimi" tablosu (eski düzen) |
| Bölüm 4 | 4.1 Çıktılar · 4.2 Etkiler (Uygulama Alanları, Sosyo-ekonomik/Kültürel Katkı) · 4.3 Yayılım ve Bilim İletişimi (Hedef Kitle, Hedefler, Araçlar, Zamanlama) | Çıktılar, paylaşım tablosu, etki tablosu (eski düzen) |

**Sonuç:** Güncel formu v3 doğru kullanıyor. Yeni çalışmada güncel form (28/01/2025) esas alınacak; depo taslağının bölüm yapısı buna göre değiştirilecek.

## 2. İçerik

| Konu | PEDI-TWIN v3 | Depo taslağı v1 | Yeni çalışmada |
|---|---|---|---|
| Başlık | Kitlesel yaralanmalarda pediatrik acil servis yönetimi için dijital ikiz tabanlı karar destek sistemi (pilot simülasyon) | Deprem kaynaklı pediatrik kitlesel yaralanma, hibrit simülasyon, çok amaçlı optimizasyon | Pediatrik kitlesel yaralanma; deprem vb. afetler yalnızca test senaryosu |
| Ana kavram | Dijital ikiz (PEDI-TWIN) | Hibrit simülasyon (dijital ikiz yok) | **Dijital ikiz korunacak** |
| Pilot alan / ekip | KTÜ Tıp Fakültesi Çocuk Acil; yürütücü ve 5 araştırmacı adıyla, mühendisler, bursiyerler | `[YAZAR]` | v3'teki ekip ve kurum (yazarın verdiği bilgi) |
| Model | ABM + DES; hasta, refakatçi, personel ajanları; personel yorgunluğu; 3B mekân modeli | DES + ABS; refakatçi ve yorgunluk yok | v3 mantığı |
| Yazılım | AnyLogic Professional | Belirtilmedi | **AnyLogic çıkarılacak**; endüstri mühendislerinin sistemi `[YAZAR: sistemin adı]` |
| Veri | Son 2 yıl HBYS, zaman-hareket analizi, kamera (YOLOv8 + DeepSORT), modifiye Delphi (≥12 uzman, %70 uzlaşı) | 2023 deprem kayıtları, literatür, uzman görüşü | v3 veri planı |
| Senaryolar | Deprem, patlama, KBRN; düşük/orta/yüksek | Yalnızca deprem | Deprem gibi afetler test senaryosu |
| Optimizasyon | NSGA-II; mortalite riski/kritik müdahale süresi, personel yükü, alan kullanımı | NSGA-II önerisi; erişim süresi, bekleme, maliyet | v3 amaçları |
| Özgün çıktı | Pediatrik Afet Kapasite İndeksi (PAKİ) | Yok | PAKİ korunacak (yazar onayıyla) |
| Süre / İP | 36 ay, 7 İP | 24 ay, 4 İP | v3: 36 ay, 7 İP (yazar onayıyla) |
| Doğrulama | K-S, Anderson-Darling, Welch t / Mann-Whitney U, RMSE, MAPE ≤ %15, n ≥ 30 tekrar, ±%20 duyarlılık | Benzer, eşikler `[YAZAR]` | v3 eşikleri |

## 3. v3'teki kaynak ve veri sorunları (AGENTS.md kurallarına göre)

Crossref ile 10.12.2026'da kontrol edildi.

| Kaynak (v3) | Sorun |
|---|---|
| Benli ve ark. 2018 (AFAD yayını) | Kitap/kurum yayını; Q1/Q2 dergi değil |
| DeNolf ve Kahwaji 2022 (StatPearls) | Çevrim içi kitap; dergi değil |
| Chen ve Wang 2016 | v3'teki DOI (10.1057/jos.2015.8) **başka bir makaleye** çıkıyor; doğrusu 10.1057/jos.2014.39 |
| Gbadamosi ve ark. 2022 (BMC HSR) | DOI **ilgisiz bir makaleye** (Hindistan'da anne sağlığı) çıkıyor; kaynak doğrulanamadı |
| Nistor ve ark. 2025 (Future Internet) | DOI gerçek ama **yazarlar farklı** (Murarețu, Vultureanu-Albiși, Ilie) |
| Lirk ve ark. 2024 (Discovery Health Systems) | DOI Crossref'te bulunamadı |
| Nasa ve ark. 2021 (World J Methodology) | DOI Crossref'te bulunamadı |
| Tan ve ark. 2023 (Cureus) | Derginin Q1/Q2 olması beklenmiyor; kontrol edilmeli |
| Gausche-Hill ve ark. 2015 | Makale acil servislerin pediatrik hazırlığı üzerine; v3'te ona dayandırılan "afet yaralanmalarının %25–30'u çocuk" bilgisi özetinde yok |
| Donahue 2022; Needle 2021 | v3'te bunlara dayandırılan "1,5–2,2 kat hekim/hemşire mesaisi" ve "%400 sarf çeşitliliği" rakamları bu makalelerin konusuyla uyuşmuyor; doğrulanamadı |
| Ekström ve Ottersen 2023 (PNAS) | Salgın izleme için veri paylaşımı üzerine görüş yazısı; v3'teki "hastane kapasite planlaması uygulamaları" iddiasını desteklemiyor olabilir |
| 12. Kalkınma Planı alıntıları | Tırnak içindeki hedef ifadeleri Plan metninden kontrol edilmedi |
| Kaynaksız iddialar | YOLOv8+DeepSORT'un kalabalıkta yüksek hassasiyeti, "yerleşik yorgunluk modelleme çerçevesi", "Türkiye'de bir ilk" ifadeleri kaynaksız |

DOI'si doğrulananlar (çeyreklik ayrıca kontrol edilecek): Deb ve ark. 2002 (NSGA-II), Laubenbacher ve ark. 2024, Penverne ve ark. 2024. v3'te DOI'si verilmeyen Tao ve ark. 2022, Watson ve ark. 2013 ve Marcozzi ve ark. 2021 ayrıca kontrol edilecek. Gausche-Hill ve ark. 2015 literatür taramamızda (#22) doğrulanmış durumda.

## 4. Yeni çalışma planı

1. Güncel form (28/01/2025) yapısına göre bölüm dosyaları yeniden kurulacak; her bölüm, tablo ve ek ayrı dosyada.
2. Başlık deprem yerine pediatrik kitlesel yaralanma; deprem, patlama, KBRN gibi afetler test senaryosu.
3. v3'ün dijital ikiz kurgusu, ekip, kurum, veri planı ve iş paketleri korunacak; AnyLogic yerine endüstri mühendislerinin sistemi.
4. Literatür: mevcut 60 kayıt + yeni **dijital ikiz** taraması; yalnızca Q1/Q2, DOI'si doğrulanmış dergi makaleleri. v3'teki sorunlu kaynaklar ve doğrulanamayan rakamlar kullanılmayacak.
5. Yazar onayı olmadan birleştirme yapılmayacak.
