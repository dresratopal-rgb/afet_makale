# 2. Yöntem

<!-- Kurallar: AGENTS.md.
TASLAK v1 (03.12.2026).
Atıf gösterimi: [#N] = literatur-taramasi/index.md içindeki N numaralı kayıt (DOI doğrulandı, SJR çeyrekliği DOĞRULANACAK).
[KAYNAK GEREKLİ: ...] = yöntem genel bilgi olarak yazıldı ama taramada Q1/Q2 kaynağı henüz yok; kaynak bulunmadan başvuruya girmez.
[YAZAR] = yazarın karar vermesi/doldurması gereken yer.
Önerilen yöntem seçimleri (DES+ABS, NSGA-II vb.) taslak önerilerdir; yazar onayı gerekir. -->

## 2.1 Araştırma Tasarımı

Proje, nicel ve model temelli bir araştırma tasarımına sahiptir. Deprem kaynaklı pediatrik kitlesel yaralanma sürecinde çocuk acil servisinin işleyişi bir hibrit simülasyon modeliyle temsil edilecek; bu model, kaynak tahsisi kararlarını değerlendiren çok amaçlı bir optimizasyon çerçevesine bağlanacaktır. Bu yaklaşım, acil serviste simülasyon ile optimizasyonun birlikte kullanıldığı çalışmalarla [#36, #47] ve kitlesel yaralanmada simülasyon tabanlı politika değerlendirmesiyle [#38, #53] uyumludur.

Araştırma dört aşamada yürütülecek ve her aşama bir iş paketine (İP) karşılık gelecektir:

1. **Veri toplama ve model girdilerinin oluşturulması (İP1)**
2. **Hibrit simülasyon modelinin kurulması, doğrulanması ve geçerlenmesi (İP2)**
3. **Çok amaçlı simülasyon-optimizasyon modelinin geliştirilmesi (İP3)**
4. **Senaryo analizi ve karar destek aracının geliştirilmesi (İP4)**

Modelin çalışma ufku, pediatrik başvuruların yoğunlaştığı ilk 72 saat olarak belirlenecektir [#3, #13]. [YAZAR: Ufkun ilk 7 güne veya ilk aya uzatılıp uzatılmayacağı; çalışma tek bir çocuk acil servisi mi yoksa birden çok hastaneli bir ağ mı olacak?]

## 2.2 Veri Kaynakları ve Model Girdileri (İP1)

Model girdileri üç kaynaktan elde edilecektir:

1. **Hastane kayıtları:** 6 Şubat 2023 depremleri sonrasında çocuk acil servisine başvuran hastaların geriye dönük, kimliksizleştirilmiş kayıtları. Başvuru zamanı, triyaj kategorisi, yaralanma türü, uygulanan girişimler (ör. cerrahi, diyaliz), yatış yeri ve süresi, taburculuk veya sevk bilgileri derlenecektir. [YAZAR: hastane(ler), kayıt sayısı, veri erişim izni ve etik kurul durumu]
2. **Literatür:** Hastane verisinin bulunmadığı veya yetersiz kaldığı parametreler, depremde pediatrik yaralanmalara ilişkin klinik çalışmalardan alınacaktır. Bunlar arasında başvuruların zamana göre dağılımı [#3, #12, #13], yaralanma tipi ve yaş dağılımları [#2, #7, #8], ezilme sendromu ve böbrek replasman tedavisi gereksinimi [#4, #6], yatış ve cerrahi oranları [#1, #3, #8] yer almaktadır.
3. **Uzman görüşü:** Kayıtlarda bulunmayan süreç süreleri (ör. triyaj ve resüsitasyon süreleri) ile kapasite artırma uygulamaları, çocuk acil tıp, çocuk cerrahisi ve çocuk yoğun bakım uzmanlarıyla yapılacak yapılandırılmış görüşmelerle belirlenecektir. [YAZAR: görüşme yöntemi (ör. Delphi) ve uzman sayısı] [KAYNAK GEREKLİ: seçilen uzman görüşü yöntemi için]

Süre ve geliş verilerine olasılık dağılımları uydurulacak, uyum iyiliği testleriyle (ör. Kolmogorov-Smirnov, ki-kare) sınanacaktır [KAYNAK GEREKLİ]. Her model parametresi için değer, dağılım ve kaynak bilgisini içeren bir parametre tablosu hazırlanacaktır. Bu tablo İP1'in ara çıktısıdır.

## 2.3 Hibrit Simülasyon Modeli (İP2)

Sağlıkta simülasyon çalışmalarının önemli bir kısmı hibrit modeller kullanmaktadır [#30]. Bu projede önerilen modelin iki temel bileşeni olacaktır:

**Kesikli olay simülasyonu (DES) bileşeni.** Hasta akışı ve kaynak kuyrukları DES ile modellenecektir. DES, pediatrik acil servislerde hasta akışını modellemek için yaygın olarak kullanılmaktadır [#31, #34, #35] ve depremden sonra acil servis dayanıklılığını değerlendirmek için de uygulanmıştır [#37]. Modelde hastalar şu adımlardan geçecektir: geliş, triyaj, resüsitasyon veya muayene, görüntüleme ve tetkik, cerrahi veya diyaliz gibi ileri girişimler, yatış (servis veya çocuk yoğun bakım), taburculuk veya sevk. Gelişler, deprem anından itibaren zamana göre değişen oranlı bir süreçle (homojen olmayan Poisson süreci) üretilecektir [KAYNAK GEREKLİ].

**Ajan tabanlı simülasyon (ABS) bileşeni.** Hastalar ve sağlık personeli, kendi özellikleri ve karar kuralları olan ajanlar olarak tanımlanacaktır. Hasta ajanları yaş grubu, yaralanma türü ve klinik ağırlık bakımından farklılaşacaktır [#7, #8]. Triyaj ajanı, pediatrik kitlesel yaralanma triyaj sistemlerinin doğruluk ve aşırı/eksik triyaj oranlarına göre davranacaktır [#20, #28, #29]. Personelin davranışını ABS ile, hasta akışını DES ile modelleyen yaklaşımlar hastane kapasitesi [#45] ve acil servis kaynak çizelgelemesi [#44] için kullanılmıştır.

[YAZAR: Hastanenin depremden sonra zarar görmüş hizmet kapasitesinin zamanla toparlanmasını modellemek için sistem dinamiği (SD) bileşeni eklenecek mi? Bu yaklaşım hastanelerin depreme dayanıklılığı için önerilmiştir [#46], DES ile birleştirilmesine ilişkin kavramsal çerçeve de mevcuttur [#43].]

Model kaynakları şunları kapsayacaktır: triyaj alanı, resüsitasyon yatakları, muayene alanları, çocuk acil hekimi ve hemşiresi, cerrah ve ameliyathane, diyaliz olanağı, çocuk yoğun bakım ve servis yatakları. Bu kaynaklar, depremden sonra pediatrik bakımda darboğaz olarak bildirilen kaynaklara göre seçilmiştir [#4, #6, #11]. Uygulama yazılımı: [YAZAR: ör. birden çok simülasyon yöntemini destekleyen ticari bir yazılım veya açık kaynak bir kütüphane; lisans durumu Araştırma Olanakları tablosuna yazılmalı]

## 2.4 Model Doğrulama ve Geçerleme (İP2)

**Doğrulama (verification):** Modelin kavramsal tasarıma uygun kodlandığı adım adım izleme, uç değer testleri ve basit durumlarda analitik sonuçlarla karşılaştırma yoluyla sınanacaktır [KAYNAK GEREKLİ].

**Geçerleme (validation):** Modelin ürettiği temel performans göstergeleri (ör. saatlik başvuru sayısı, bekleme süresi, yatış oranı) hastane kayıtlarındaki gözlenen değerlerle karşılaştırılacaktır. Acil servis simülasyonlarının gerçek verilerle geçerlenmesine ilişkin yaklaşımlar örnek alınacaktır [#32]. Veri kıtlığında ajan tabanlı modellerin kalibrasyonu için önerilen simülasyon ve optimizasyon tabanlı yöntemler değerlendirilecektir [#50: DOĞRULANACAK, yalnızca başlığı okundu]. Uzmanlar modelin davranışını yüz geçerliliği açısından da değerlendirecektir.

Model sonlanan bir simülasyon (ilk 72 saat) olarak çalıştırılacak, tekrar sayısı performans göstergelerinin güven aralığı yarı genişliğine göre belirlenecektir [KAYNAK GEREKLİ]. [YAZAR: geçerleme için kabul ölçütü, ör. gözlenen ve modellenen değerler arasındaki en büyük sapma]

## 2.5 Çok Amaçlı Optimizasyon (İP3)

**Karar değişkenleri:** İlk 72 saatte zaman dilimlerine göre (ör. vardiya bazında) çocuk acil hekimi ve hemşiresi sayıları, resüsitasyon ve gözlem yatağı sayıları, ameliyathane ve diyaliz kapasitesinin pediatrik hastalara ayrılan payı, ters triyajın ve hastaneler arası sevkin hangi doluluk eşiğinde başlatılacağı.

**Amaç fonksiyonları (taslak):**
- **f1:** Kırmızı triyaj kategorisindeki çocukların tedaviye erişim süresinin en aza indirilmesi. Kitlesel yaralanmada triyaj performansı ve kaynak kapasitesi ile kritik hastaların mortalitesi arasındaki ilişki simülasyonla incelenmiştir [#38].
- **f2:** Tüm çocuk hastaların ortalama bekleme veya acil serviste kalış süresinin en aza indirilmesi [#47].
- **f3:** Ek kaynak maliyetinin (ek personel, ek yatak, sevk) en aza indirilmesi [#47].

[YAZAR: Amaçların sayısı ve tanımı; ör. f1 yerine "önlenebilir ölüm sayısı" gibi bir klinik sonuç kullanılabilir mi?]

**Kısıtlar:** Toplam personel ve yatak üst sınırları, bütçe, klinik olarak zorunlu en düşük personel düzeyleri ve pediatrik kitlesel kritik bakım önerilerinde tanımlanan kapasite artırma sınırları [#16, #17].

**Çözüm yöntemi:** Amaç fonksiyonlarının değeri ancak simülasyonla hesaplanabildiğinden, simülasyon tabanlı optimizasyon kullanılacaktır. Acil serviste çok amaçlı simülasyon-optimizasyon uygulamaları [#47, #48: DOĞRULANACAK, yalnızca başlığı okundu] ve afette tıbbi kaynakların çok amaçlı tahsisi [#60] örnek alınacaktır. Arama için çok amaçlı evrimsel bir algoritma (ör. NSGA-II) önerilmektedir [KAYNAK GEREKLİ]. Simülasyonun hesaplama yükünü azaltmak için metamodel (vekil model) kullanımı değerlendirilecektir [#49: DOĞRULANACAK, yalnızca başlığı okundu]. Sonuç olarak karar vericilere Pareto-optimal çözümler kümesi sunulacak; bu kümeden çözüm seçimi için [YAZAR: ör. çok ölçütlü karar verme yöntemi veya paydaş tercihleri] kullanılacaktır.

## 2.6 Senaryo Analizi ve Karar Desteği (İP4)

Optimize edilen tahsis politikaları farklı deprem senaryolarında sınanacaktır. Senaryolar aşağıdaki faktörlerin düzeylerinin birleşimiyle oluşturulacaktır:
- Pediatrik yaralı sayısı (düşük, orta, yüksek) [YAZAR: düzeylerin hangi veriye dayanacağı]
- Başvuruların zamana göre dağılımı [#3, #13]
- Hastanenin fiziksel hasarı ve hizmet kaybı [#42, #46]
- Bölge dışı hastanelere sevk olanağı [#5, #42, #54]

Değerlendirilecek politikalar arasında ters triyaj ve hızlı taburculuk [#18, #23], hastaneler arası sevk ve kaynak paylaşımı [#42, #54] ile geçici kapasite artırımı [#16] yer alacaktır. Faktörlerin ve politikaların etkileri deney tasarımı yaklaşımıyla incelenecektir [#35]. Sonuçlar, karar vericilerin senaryo seçip önerilen tahsisi görebileceği bir karar destek aracına aktarılacaktır. [YAZAR: aracın biçimi (ör. web arayüzü, gösterge paneli) ve hedef kullanıcılar]

## 2.7 Değişkenler

| Tür | Değişken | Açıklama |
|---|---|---|
| Bağımsız (karar) | Personel sayıları, yatak sayıları, ameliyathane ve diyaliz payı, ters triyaj ve sevk eşikleri | Optimizasyonla belirlenir (İP3) |
| Bağımsız (senaryo) | Yaralı sayısı, geliş profili, hastane hasarı, sevk olanağı | Senaryo analizinde değiştirilir (İP4) |
| Bağımsız (model) | Triyaj doğruluğu (aşırı/eksik triyaj oranı) | Duyarlılık analiziyle incelenir |
| Bağımlı | Kritik hastaların tedaviye erişim süresi | f1 |
| Bağımlı | Ortalama bekleme ve kalış süresi | f2 |
| Bağımlı | Ek kaynak maliyeti | f3 |
| Bağımlı | Kaynak doluluk oranları, sevk edilen ve tedavi edilemeden bekleyen hasta sayısı | Darboğaz analizi (AS1) |

## 2.8 İstatistiksel Yöntemler

- Girdi verileri için tanımlayıcı istatistikler, dağılım uydurma ve uyum iyiliği testleri (İP1).
- Simülasyon çıktıları için tekrarlar üzerinden ortalama ve güven aralıkları (İP2–İP4).
- Geçerlemede model çıktıları ile gözlenen değerlerin karşılaştırılması (ör. ortalama farkı için güven aralığı) (İP2).
- Politikaların karşılaştırılmasında ortak rastgele sayılar kullanılarak eşleştirilmiş karşılaştırmalar veya varyans analizi (İP4) [KAYNAK GEREKLİ].
- Pareto çözüm kümelerinin kalitesi için çok amaçlı başarım göstergeleri (ör. hipervolüm) (İP3) [KAYNAK GEREKLİ].
- Hipotezlerin sınanması: H1 için hibrit modelin ve yaş ayrımı yapmayan modelin tahmin hatalarının karşılaştırılması; H2 için optimize edilmiş ve temel durumdaki tahsisin f1 ve f3 değerlerinin karşılaştırılması.

## 2.9 Ön Çalışma

Proje kapsamında konuya ilişkin bir ön literatür taraması yapılmış, depremde pediatrik yaralanmalar, pediatrik ani yük kapasitesi, acil servis simülasyonu ve kitlesel yaralanmada kaynak tahsisi başlıklarında 60 hakemli makale belirlenmiştir. [YAZAR: Varsa yürütücünün veya ekibin ön verisi, pilot modeli ya da veri erişimine ilişkin yazışma burada belirtilmeli.]

## 2.10 Yöntemlerin İş Paketleriyle İlişkisi

| İP | Yöntem | Ara çıktı |
|---|---|---|
| İP1 | Geriye dönük kayıt incelemesi, literatürden parametre derleme, uzman görüşü, dağılım uydurma | Parametre tablosu, kimliksizleştirilmiş veri seti |
| İP2 | DES + ABS hibrit modelleme, doğrulama ve geçerleme | Geçerlenmiş simülasyon modeli, geçerleme raporu |
| İP3 | Simülasyon tabanlı çok amaçlı optimizasyon | Optimizasyon modeli, Pareto çözüm kümeleri |
| İP4 | Senaryo analizi, deney tasarımı, duyarlılık analizi | Senaryo raporu, karar destek aracı |
