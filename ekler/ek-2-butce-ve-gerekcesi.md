# EK-2: Bütçe ve Gerekçesi

<!-- Kurallar: AGENTS.md.
TASLAK v3 (14.12.2026): yeni kurgu (yalnızca DES; kamera çıktı). 36 ay, 6 İP, ticari simülasyon lisansı yok (yazar kararı). v1 git geçmişinde.
Tutarlar UYDURULMAZ: fiyat teklifi veya resmî tavan olmadan rakam yazılmaz. [YAZAR] = yazar dolduracak.
Doğrulanmış genel kurallar (kaynak: TÜBİTAK 1001 program sayfası ve üniversite duyuruları, Aralık 2026 itibarıyla):
- 2026 1. dönem için TÜBİTAK'tan talep edilebilecek üst limit 3.000.000 TL; burs dahil, PTİ ve kurum hissesi hariç; yıllık bütçe sınırı yok.
- Bursiyer aylık tavanları (01.01.2026'dan itibaren, ücretli çalışmayanlar): lisans 6.000 TL, yüksek lisans 22.500 TL, doktora 32.500 TL, doktora sonrası 43.500 TL. Ücretli çalışan YL/doktora: 6.000 / 8.500 TL.
Başvuru hangi dönemde yapılacaksa o dönemin tavanları TÜBİTAK sayfasından yeniden kontrol edilmeli [DOĞRULANACAK].
Kaynaklar: https://tubitak.gov.tr/en/funds/academic/national-support-programs/1001-scientific-and-technological-research-projects-funding-program -->

Bütçe, Yöntem (Bölüm 2) ve İş Paketleri (Bölüm 3) ile ilişkilendirilmiştir. Yürütücü kurumda bulunan olanaklar (HBYS, KTÜ Simülasyon Merkezi, bilgisayar laboratuvarı; bkz. Araştırma Olanakları Tablosu) bütçeye eklenmemiştir. Dijital ikiz ekibin kendi sistemiyle geliştirileceğinden ticari simülasyon yazılımı lisansı talep edilmemektedir.

## Bütçe Özeti

| Gider Kalemi | Tutar (TL) | İlgili İP |
|---|---|---|
| Personel (bursiyer) | [YAZAR] | İP1–İP6 |
| Makine-Teçhizat | [YAZAR: fiyat teklifine göre; kurumdaki olanaklar yeterliyse 0] | İP1–İP5 |
| Sarf Malzemesi | [YAZAR] | İP1, İP6 |
| Hizmet Alımı | [YAZAR] | İP5, İP6 |
| Seyahat | [YAZAR] | Sonuçların paylaşımı |
| **Toplam (TÜBİTAK'tan talep edilen)** | **[YAZAR] (≤ 3.000.000 TL)** | |

## Gider Kalemlerinin Gerekçesi

### 1. Personel (Bursiyer)

Zaman-hareket gözlemleri, veri hazırlama, dijital ikizin kodlanması ve çok sayıda senaryo deneyi sürekli emek gerektirdiğinden bursiyer çalıştırılması öngörülmektedir.

| Bursiyer | Süre (ay) | Aylık tavan (TL) | Toplam (TL) | Görev |
|---|---|---|---|---|
| Doktora bursiyeri (öneri; endüstri mühendisliği) | [YAZAR, ör. 30] | 32.500 | [süre × 32.500] | İP2–İP5: dijital ikiz geliştirme, kalibrasyon, stres testi, optimizasyon |
| Yüksek lisans bursiyeri (öneri) | [YAZAR, ör. 18] | 22.500 | [süre × 22.500] | İP1, İP4: HBYS verisinin hazırlanması, girdi analizi, senaryo deneyleri |
| Lisans bursiyeri (öneri) | [YAZAR, ör. 12] | 6.000 | [süre × 6.000] | İP1: zaman-hareket gözlemleri |

<!-- Örnek hesap (yalnızca resmî tavanla çarpım): 30 ay doktora = 975.000 TL; 18 ay yüksek lisans = 405.000 TL; 12 ay lisans = 72.000 TL. Sayı ve süreler yazarın kararıdır. -->

### 2. Makine-Teçhizat

- **Çok çekirdekli iş istasyonu:** Stres testi ve optimizasyonda çok sayıda senaryonun paralel çalıştırılması için (İP3, İP4, İP5). [YAZAR: kurumdaki bilgisayarlar yeterliyse çıkarılır; değilse fiyat teklifi]
- **Şifreli veri depolama birimi:** Kimliksizleştirilmiş veri setlerinin güvenli saklanması (İP1). [YAZAR: fiyat teklifi]

### 3. Sarf Malzemesi

Zaman-hareket gözlemleri için veri toplama malzemesi (ör. tablet uygulaması veya formlar), masa başı tatbikat materyalleri, kırtasiye. [YAZAR]

### 4. Hizmet Alımı

- Senaryo analiz arayüzü için barındırma hizmeti (İP5, İP6). [YAZAR]
- Açık erişim yayın ücreti (makale yayım ücretlerinin 1001 kapsamında desteklenip desteklenmediği kontrol edilmeli). [DOĞRULANACAK]

### 5. Seyahat

Sonuçların sunulacağı yurt içi ve yurt dışı kongre katılımı. Veri tek merkezden (KTÜ) toplanacağından veri toplama seyahati öngörülmemektedir. [YAZAR] [DOĞRULANACAK: seyahat kalemi için güncel üst sınır]
