# 3. Proje Yönetimi

<!-- Kurallar: AGENTS.md.
TASLAK v1 (03.12.2026).
Tablolar ayrı dosyalardadır; birleştirme aşamasında buraya yerleştirilecektir.
Süreler 24 aylık varsayıma göre önerildi [YAZAR: proje süresi]. Ekip ve olanak bilgileri yazar tarafından doldurulacak. -->

## 3.1 Yönetim Düzeni: İş Paketleri (İP), Görev Dağılımı ve Süreleri

Proje, birbirini izleyen ve kısmen örtüşen dört iş paketinden oluşmaktadır. İş paketleri Yöntem bölümündeki dört aşamaya karşılık gelmektedir (bkz. Bölüm 2.10). Proje yürütücüsü tüm iş paketlerinin koordinasyonundan sorumludur. [YAZAR: ekip yapısı, ör. klinik araştırmacı, modelleme ve optimizasyon araştırmacısı, bursiyer sayısı ve düzeyi]

İş paketleri arasındaki bağımlılıklar şöyledir: İP2'nin kavramsal model aşaması, İP1'in veri derleme süreci sürerken başlar; İP3, İP2'de geçerlenmiş modele dayanır; İP4 ise İP3'te elde edilen Pareto çözümlerini senaryolar altında sınar. Kısmi örtüşmeler, verinin gecikmesi gibi risklerin projenin tamamını durdurmasını önlemek için bilinçli olarak planlanmıştır.

Proje ekibi [YAZAR: ör. ayda bir] düzenli toplantılarla ilerlemeyi izleyecek; her iş paketinin sonunda başarı ölçütleri gözden geçirilecektir.

### 3.1.1 İş-Zaman Çizelgesi

Tablo: `tablolar/tablo-is-zaman-cizelgesi.md`

Özet (taslak):

| İP | Ad | Aylar | Önem (%) |
|---|---|---|---|
| 1 | Veri toplama ve model girdilerinin oluşturulması | 1–6 | 20 |
| 2 | Hibrit simülasyon modeli, doğrulama ve geçerleme | 4–14 | 30 |
| 3 | Çok amaçlı simülasyon-optimizasyon | 12–20 | 30 |
| 4 | Senaryo analizi ve karar destek aracı | 18–24 | 20 |

### 3.1.2 İş Paketleri

Her iş paketi için ayrı tablo hazırlanmıştır:

- İP1: `tablolar/tablo-ip-01.md`
- İP2: `tablolar/tablo-ip-02.md`
- İP3: `tablolar/tablo-ip-03.md`
- İP4: `tablolar/tablo-ip-04.md`

Her tabloda iş paketinin hedefi, görevleri, görevi yürütecek kişiler, ölçülebilir başarı ölçütü ve ara çıktıları yer almaktadır. Sayısal başarı eşikleri yazar tarafından belirlenecektir.

## 3.2 Risk Yönetimi

Tablo: `tablolar/tablo-risk-yonetimi.md`

Projenin en kritik riski, hastane kayıtlarına erişimin gecikmesi veya kayıtların eksik olmasıdır (İP1). Bu risk, modelin önce literatürden derlenen parametrelerle kurulması ve eksik değerlerin uzman görüşüyle tamamlanması yoluyla yönetilecektir. Modelleme tarafındaki başlıca riskler geçerleme ölçütünün sağlanamaması (İP2) ve simülasyon-optimizasyonun hesaplama süresidir (İP3). Bunlar için sırasıyla kalibrasyon ve modelin yalınlaştırılması ile metamodel kullanımı B planı olarak öngörülmüştür. Hipotezle ilgili risk (H2), amaçlar arasında anlamlı bir ödünleşim bulunmaması durumudur; bu durumda sonuçlar tek amaçlı model olarak raporlanacak ve bulgu olarak değerlendirilecektir.

## 3.3 Araştırma Olanakları

Tablo: `tablolar/tablo-arastirma-olanaklari.md`

[YAZAR: Yürütücü kurumda bulunan ve projede kullanılacak altyapı (simülasyon yazılımı lisansı, hesaplama sunucusu, hastane veri sistemlerine erişim vb.) yazılmalıdır. Kurumda bulunmayan ve satın alınacak olanlar burada değil, EK-2 Bütçe ve Gerekçesi'nde gösterilir.]
