# EK-2: Bütçe ve Gerekçesi

<!-- Kurallar: AGENTS.md.
TASLAK v1 (03.12.2026).
Tutarlar UYDURULMAZ: fiyat teklifi veya resmî tavan olmadan rakam yazılmaz. [YAZAR] = yazar dolduracak.
Doğrulanmış genel kurallar (kaynak: TÜBİTAK 1001 program sayfası ve üniversite duyuruları, Aralık 2026 itibarıyla):
- 2026 1. dönem için TÜBİTAK'tan talep edilebilecek üst limit 3.000.000 TL; burs dahil, PTİ ve kurum hissesi hariç; yıllık bütçe sınırı yok.
- Bursiyer aylık tavanları (01.01.2026'dan itibaren, ücretli çalışmayanlar): lisans 6.000 TL, yüksek lisans 22.500 TL, doktora 32.500 TL, doktora sonrası 43.500 TL. Ücretli çalışan YL/doktora: 6.000 / 8.500 TL.
Başvuru hangi dönemde yapılacaksa o dönemin tavanları TÜBİTAK sayfasından yeniden kontrol edilmeli [DOĞRULANACAK].
Kaynaklar: https://tubitak.gov.tr/en/funds/academic/national-support-programs/1001-scientific-and-technological-research-projects-funding-program -->

Bütçe, Yöntem (Bölüm 2) ve İş Paketleri (Bölüm 3) ile doğrudan ilişkilendirilmiştir. Yürütücü kurumda bulunan olanaklar (bkz. Araştırma Olanakları Tablosu) bütçeye eklenmemiştir.

## Bütçe Özeti

| Gider Kalemi | Tutar (TL) | İlgili İP |
|---|---|---|
| Personel (bursiyer) | [YAZAR] | İP1–İP4 |
| Makine-Teçhizat (yazılım lisansı dahil) | [YAZAR: fiyat teklifine göre] | İP2, İP3 |
| Sarf Malzemesi | [YAZAR] | İP1–İP4 |
| Hizmet Alımı | [YAZAR] | İP1, İP4 |
| Seyahat | [YAZAR] | İP1, İP4 |
| **Toplam (TÜBİTAK'tan talep edilen)** | **[YAZAR] (≤ 3.000.000 TL)** | |

## Gider Kalemlerinin Gerekçesi

### 1. Personel (Bursiyer)

Simülasyon modelinin kodlanması, veri derleme ve optimizasyon deneyleri yoğun ve sürekli emek gerektirdiğinden proje boyunca bursiyer çalıştırılması öngörülmektedir.

| Bursiyer | Süre (ay) | Aylık tavan (TL) | Toplam (TL) | Görev |
|---|---|---|---|---|
| Doktora bursiyeri (öneri) | [YAZAR, ör. 24] | 32.500 | [süre × 32.500] | İP2 ve İP3: modelleme ve optimizasyon |
| Yüksek lisans bursiyeri (öneri) | [YAZAR, ör. 18] | 22.500 | [süre × 22.500] | İP1 ve İP4: veri derleme, senaryo analizi, karar destek aracı |

<!-- Örnek hesap (yalnızca resmî tavanla çarpım): 24 ay doktora = 780.000 TL; 18 ay yüksek lisans = 405.000 TL. Bursiyer sayısı ve süresi yazarın kararıdır. -->

### 2. Makine-Teçhizat

- **Simülasyon yazılımı lisansı:** DES ve ABS bileşenlerini birlikte destekleyen bir yazılımın akademik lisansı (İP2). [YAZAR: yazılım adı ve fiyat teklifi; kurumda lisans varsa bu kalem çıkarılır]
- **İş istasyonu / hesaplama sunucusu:** Simülasyon tabanlı optimizasyon çok sayıda simülasyon tekrarı gerektirdiğinden çok çekirdekli bir iş istasyonu (İP3). [YAZAR: kurumda yüksek başarımlı hesaplama olanağı varsa çıkarılır; yoksa fiyat teklifi]

### 3. Sarf Malzemesi

Veri depolama için şifreli harici disk, kırtasiye ve çalıştay materyalleri. [YAZAR]

### 4. Hizmet Alımı

- Uzman çalıştayı ve sonuç çalıştayı organizasyonu (İP2, İP4). [YAZAR]
- Karar destek aracının web arayüzü için barındırma hizmeti (İP4). [YAZAR]
- Açık erişim yayın ücreti (makale yayım ücretlerinin 1001 kapsamında desteklenip desteklenmediği kontrol edilmeli). [DOĞRULANACAK]

### 5. Seyahat

- Veri derleme ve uzman görüşmeleri için veri sağlayan hastane(ler)e yurt içi seyahat (İP1). [YAZAR: hastane yeri, kişi ve gün sayısı]
- Sonuçların sunulacağı yurt içi ve yurt dışı kongre katılımı. [YAZAR] [DOĞRULANACAK: seyahat kalemi için güncel üst sınır]
