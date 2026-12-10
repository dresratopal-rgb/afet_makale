# 3. Proje Yönetimi

<!-- Kurallar: AGENTS.md. Form: 1001-BF-01 (28/01/2025).
TASLAK v3 (10.12.2026): 2. tur dil düzeltmesi. Tablolar ayrı dosyalardadır; birleştirme aşamasında buraya yerleştirilecektir.
Süre 36 ay ve ekip yazarın PEDI-TWIN v3 taslağından alındı [YAZAR: onay]. Yazar kararı (10.12.2026): İP sayısı yeni kurguya göre belirlendi; PAKİ ve Delphi yok. -->

## 3.1. Yönetim Düzeni: İş-Zaman Çizelgesi ve İş Paketleri

Proje 36 ay sürecek ve birbirini izleyen, kısmen örtüşen altı iş paketiyle yürütülecektir. İş paketleri, Yöntem bölümünde tanımlanan aşamalara karşılık gelmektedir (Bölüm 2.1, Şekil 2.1). Proje yürütücüsü Doç. Dr. Esra Türe, tüm iş paketlerinin yürütülmesinden sorumludur. Proje ekibi, çocuk acil ve acil tıp alanlarından klinisyen araştırmacılar ile modelleme ve yazılım geliştirmeden sorumlu endüstri mühendislerinden [YAZAR: ad, unvan, kurum] ve bursiyerlerden oluşmaktadır.

İş paketleri birbirine şu şekilde bağlıdır. İP2'nin kavramsal model aşaması, İP1'de veri toplama sürerken başlayacaktır. İP3'te, İP2'de geliştirilen ikiz İP1 verisiyle kalibre edilecek ve geçerlenecektir. İP4 yalnızca geçerlenmiş ikiz üzerinde yürütülecek, İP5 ise İP4'te belirlenen kırılma noktalarını iyileştiren politikaları arayacaktır. İP6'da bu politikalar klinik ekiple masa başı tatbikatlarda sınanacaktır. İş paketleri arasındaki kısmi örtüşmeler, bir paketteki gecikmenin projenin tamamını durdurmaması için planlanmıştır. Form kuralları gereğince literatür taraması, raporlama, yayın ve malzeme alımı iş paketi olarak gösterilmemiştir.

Ekip, ilerlemeyi [YAZAR: ör. aylık] düzenli toplantılarla izleyecek ve her iş paketinin sonunda başarı ölçütlerini birlikte gözden geçirecektir.

### 3.1.1. İş-Zaman Çizelgesi

Tablo: `tablolar/tablo-is-zaman-cizelgesi.md`

| İP | Ad | Aylar | Önem (%) |
|---|---|---|---|
| 1 | Olağan dönem verisinin toplanması ve model parametrelerinin belirlenmesi | 1–8 | 20 |
| 2 | Çocuk acil servisinin dijital ikizinin geliştirilmesi | 6–18 | 25 |
| 3 | Dijital ikizin doğrulanması, kalibrasyonu ve geçerlenmesi | 16–22 | 15 |
| 4 | KYO senaryolarında stres testi ve kırılma noktalarının belirlenmesi | 21–28 | 15 |
| 5 | Kırılma noktalarını iyileştiren politikaların çok amaçlı optimizasyonla belirlenmesi | 25–33 | 20 |
| 6 | Politikaların masa başı tatbikatla klinik değerlendirmesi | 32–36 | 5 |

### 3.1.2. İş Paketleri

Her iş paketinin hedefi, görevleri, görev alacak kişiler ve katkıları, başarı ölçütü, ara çıktıları ve risk yönetimi (B planı) ayrı tablolarda verilmiştir:

- İP1: `tablolar/tablo-ip-01.md`
- İP2: `tablolar/tablo-ip-02.md`
- İP3: `tablolar/tablo-ip-03.md`
- İP4: `tablolar/tablo-ip-04.md`
- İP5: `tablolar/tablo-ip-05.md`
- İP6: `tablolar/tablo-ip-06.md`

Projenin en kritik riskleri, veri erişimi ve kamera verisi için gerekli izinler (İP1) ile ekip tarafından geliştirilecek yazılımın süresidir (İP2). Bu riskler için sırasıyla elle yoğunluk ölçümü ve modüler geliştirme B planı olarak öngörülmüştür. Her iki B planı da projenin amacını ve dijital ikizin yapısını değiştirmemektedir.

## 3.2. Araştırma Olanakları

Tablo: `tablolar/tablo-arastirma-olanaklari.md`

Projede ticari bir simülasyon yazılımı lisansına gerek yoktur; dijital ikiz, ekipteki endüstri mühendislerinin geliştireceği sistemle kurulacaktır. Kurumda bulunmayan ve proje bütçesinden satın alınacak kalemler EK-2'de gösterilmiştir.
