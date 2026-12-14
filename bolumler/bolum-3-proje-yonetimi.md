# 3. Proje Yönetimi

<!-- Kurallar: AGENTS.md. Form: 1001-BF-01 (28/01/2025).
TASLAK v5 (14.12.2026): yeni kurgu (yalnızca DES; İP adları ve aylar proje-detaylari_v2'ye göre).
Süre 36 ay ve ekip yazarın PEDI-TWIN v3 taslağından alındı [YAZAR: onay]. Yazar kararı (10.12.2026): İP sayısı yeni kurguya göre belirlendi; PAKİ ve Delphi yok. -->

## 3.1. Yönetim Düzeni: İş-Zaman Çizelgesi ve İş Paketleri

Proje 36 ay sürecek ve birbirini izleyen, yer yer örtüşen altı iş paketinden oluşacaktır. Her iş paketi, Yöntem bölümünde anlatılan bir aşamaya karşılık gelir (Bölüm 2.1, Şekil 2.1). Tüm iş paketlerinin yürütülmesinden proje yürütücüsü Doç. Dr. Esra Türe sorumludur. Ekibimiz, çocuk acil ve acil tıp alanlarından klinisyen araştırmacılar ile modelleme ve yazılım geliştirmeden sorumlu endüstri mühendislerinden [YAZAR: ad, unvan, kurum] ve bursiyerlerden oluşmaktadır.

İş paketleri birbirine zincir gibi bağlıdır. İP1'de veri toplanırken İP2'de kavramsal model kurulmaya başlanacak; İP3'te bu ikiz İP1 verisiyle kalibre edilip geçerlenecektir. İP4'e ancak geçerlenmiş bir ikizle geçilecek; İP5, İP4'ün ortaya koyduğu kırılma noktalarını iyileştiren politikaları arayacak; İP6'da ise bu politikalar klinik ekiple masa başı tatbikatlarda sınanacaktır. Paketler arasındaki örtüşmeleri bilerek bıraktık: Böylece bir paketteki gecikme projenin tamamını durdurmayacaktır. Form kuralları gereğince literatür taraması, raporlama, yayın ve malzeme alımı iş paketi olarak gösterilmemiştir.

Ekip, ilerlemeyi [YAZAR: ör. aylık] düzenli toplantılarla izleyecek ve her iş paketinin sonunda başarı ölçütlerini birlikte gözden geçirecektir.

### 3.1.1. İş-Zaman Çizelgesi

Tablo: `tablolar/tablo-is-zaman-cizelgesi.md`

| İP | Ad | Aylar | Önem (%) |
|---|---|---|---|
| 1 | HBYS verisinin toplanması ve olağan dönem kapasitesinin belirlenmesi | 1–8 | 20 |
| 2 | Travma alanını da içeren çocuk acil servisi süreçlerinin kesikli olay simülasyonu dijital ikizinin geliştirilmesi | 6–16 | 20 |
| 3 | Dijital ikizin doğrulanması, kalibrasyonu ve geçerlenmesi | 14–20 | 15 |
| 4 | Stres testi ve kırılma noktalarının belirlenmesi | 19–28 | 20 |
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

Projenin en kritik iki riskini HBYS verisine erişim ve travma hastalarının kayıtlarda güvenilir biçimde ayrılması (İP1) ile ekibin geliştireceği yazılımın süresi (İP2) olarak görüyoruz. Bunlar için sırasıyla zaman-hareket verisi ve kalibrasyonla eksik sürelerin kestirilmesini, tanı kodu ile geliş şikâyetinin birlikte kullanılmasını ve modüler geliştirmeyi B planı olarak hazırladık. İki B planı da projenin amacını ya da dijital ikizin yapısını değiştirmez.

## 3.2. Araştırma Olanakları

Tablo: `tablolar/tablo-arastirma-olanaklari.md`

Projede ticari bir simülasyon yazılımı lisansına ihtiyacımız yoktur; dijital ikizi ekibimizdeki endüstri mühendislerinin geliştireceği sistemle kuracağız. Kurumda bulunmayan ve proje bütçesinden satın alınacak kalemler EK-2'de gösterilmiştir.
