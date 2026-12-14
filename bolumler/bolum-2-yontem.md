# 2. Yöntem

<!-- Kurallar: AGENTS.md. Form: 1001-BF-01 (28/01/2025).
TASLAK v5 (14.12.2026): yeni kurgu: yalnızca DES; çocuk acil servisi (travma alanı çocuk acilin içinde); HBYS (son üç tam yıl) + zaman-hareket (yalnızca HBYS'de olmayan süreler); stres eksenleri S1–S5; İP5 ve İP6 korundu. ABS, refakatçi, yorgunluk ve kamera çıkarıldı.
Kaynak: proje-dokumanlari/PEDI-TWIN_surec-akis-semalari_v3, personel-ve-rol-tanimlari_v2, proje-detaylari_v2 (14.12.2026).
Atıf: (Yazar vd., Yıl), TÜBİTAK biçimi; liste: ekler/ek-1-kaynaklar.md (14.12.2026). SJR çeyreklikleri DOĞRULANACAK.

Sayısal eşikler (MAPE ≤ %15, ≥30 tekrar, ±%20 duyarlılık, ≥%20/%15 iyileşme) yazar onayı bekliyor. -->

## 2.1. Araştırma Tasarımı

Proje, model temelli ve nicel bir araştırmadır. Pilot alanımız KTÜ Tıp Fakültesi Çocuk Acil Kliniği'dir. Kliniğe başvuran tüm çocukların, acil servisin içindeki travma alanında karşılananlar da dahil, akışını ve bu hastaların kullandığı kaynakları bir **kesikli olay simülasyonu (DES)** modeliyle temsil edeceğiz. Bu modeli hastane verisiyle besleyip doğruladığımızda, model kliniğin **dijital ikizine** dönüşecektir. Dijital ikiz bize sanal bir deney ortamı sunar: Hasta sayısının arttığı ya da personelin, yatağın veya yoğun bakımın yetmediği durumlar, tek bir hasta ya da çalışan riske atılmadan bu ortamda sınanabilir.

DES'te hastalar süreçten geçen varlıklar, personel ve yataklar ise sayısı sınırlı kaynaklardır. Her süreç adımı bir ya da birkaç kaynağı hizmet süresi boyunca tutar ve sonra bırakır; kaynak meşgulse hasta kuyrukta bekler. Acil servis kalabalığı, bekleme süreleri ve kaynak doluluğu tam olarak bu kuyruk yapısından doğduğu için DES, sağlıkta en sık acil servislerde kullanılmaktadır (Vázquez-Serrano vd., 2021; Mohiuddin vd., 2017; Günal ve Pidd, 2010; Salmon vd., 2018; Vanbrabant vd., 2019b). Ekip olarak hasta, refakatçi ve personelin bireysel davranışını ayrıca modellemenin (ajan tabanlı simülasyon) projenin sorularına anlamlı bir katkı sağlamayacağına karar verdik; personeli bireysel davranışı olan bir aktör olarak değil, sayısı ve hizmet süresiyle tanımlanan bir kaynak havuzu olarak ele alıyoruz.

"Dijital ikiz" ile "simülasyon modeli" arasındaki ayrımı tasarımın başında açıkça tanımlayacağız (Wright ve Davidson, 2020). Literatürde veri akışının yönüne göre dijital model, dijital gölge ve dijital ikiz birbirinden ayrılmaktadır (Kritzinger vd., 2018). Bizim için dijital ikiz; kliniğin gerçek süreç ve kaynak yapısını temsil eden, HBYS verisiyle dönemsel olarak güncellenebilen ve güncel klinik durumdan başlayarak "ne olur?" senaryolarını çalıştırabilen bir modeldir. Klinik sistemlere gerçek zamanlı ve otomatik bir veri bağlantısı kurmayı hedeflemiyoruz; ikiz, kimliksizleştirilmiş verinin dönemsel aktarımıyla güncellenecektir. Bu yapı, hastane hasta yolları için DES tabanlı dijital ikiz kurmaya yönelik önerilen yöntemle örtüşmektedir (Karakra vd., 2022; Karakra vd., 2025). [YAZAR: güncelleme sıklığı ve HBYS'den veri aktarım yolu]

Araştırmayı birbirini izleyen altı iş paketinde (İP) yürüteceğiz (Şekil 2.1):

1. **İP1 – HBYS verisinin toplanması ve olağan dönem kapasitesinin belirlenmesi**
2. **İP2 – Travma alanını da içeren çocuk acil servisi süreçlerinin kesikli olay simülasyonu dijital ikizinin geliştirilmesi**
3. **İP3 – Dijital ikizin doğrulanması, kalibrasyonu ve geçerlenmesi**
4. **İP4 – Stres testi ve kırılma noktalarının belirlenmesi**
5. **İP5 – Kırılma noktalarını iyileştiren politikaların çok amaçlı optimizasyonla belirlenmesi**
6. **İP6 – Politikaların masa başı tatbikatla klinik değerlendirmesi**

**Şekil 2.1. Yöntem akış şeması**

```
 İP1 HBYS verisi        ──► İP2 DES dijital  ──► İP3 Doğrulama ve ──► İP4 Stres testi      ──► İP5 Çok amaçlı   ──► İP6 Masa başı
 (son 3 tam yıl) ve         ikiz (çocuk acil     geçerleme            (hasta artışı,           optimizasyon         tatbikat
 zaman-hareket;             + çocuk travma       (MAPE ≤ %15)         personel, yatak,         (NSGA-II,            (klinik ekip
 olağan kapasite            yolları)                                  ÇYB eksikliği)           Pareto cephesi)      değerlendirmesi)
        ▲                                                                                                             │
        └──────────────────────────── dönemsel veri güncellemesi ◄────────────────────────────────────────────────────┘
```
<!-- Şekil başvuru öncesinde grafik olarak yeniden çizilecek (sekiller/). -->

## 2.2. Hasta Akışı ve Kavramsal Model

Modelin temelini, klinik ekiple birlikte hazırladığımız hasta akış şeması oluşturur (Şekil 2.2). Çocuk travma ayrı bir birim değil, çocuk acil servisinin içindeki bir alandır; modelde de tek bir çocuk acil servisi ve onun alanları yer alır. Kliniğe gelen her çocuk kayıt ve triyajdan geçer; travmalı çocuklar acil servisin **travma alanına**, diğerleri **muayene ve gözlem alanlarına** yönlendirilir. İki akış aynı yapıdadır ve aynı personel, görüntüleme, konsültasyon ve yatış kaynaklarını paylaşır; farkı, hastanın ilk karşılandığı alan ve travma ekibinin devreye girmesidir: Hasta önce öncelik rengine göre ayrılır (kırmızı: en yüksek öncelik, hemen müdahale; sarı: orta öncelik, kısa sürede müdahale; yeşil: düşük öncelik, sırayla bekleyebilir). Ardından gerekirse tetkik ve görüntüleme, tedavi veya işlem ve gerekirse konsültasyon adımlarından geçer. Son adım olan klinik kararda hasta taburcu edilir, servise yatırılır, ameliyathaneye ya da çocuk yoğun bakıma alınır veya başka hastaneye sevk edilir.

**Şekil 2.2. Çocuk acil servisinde hasta akışı (travma alanı çocuk acil servisinin içindedir)**

![Şekil 2.2](../sekiller/hasta-akis-semasi.png)

Şema modele şu kurallarla aktarılacaktır:

- **Hizmet adımı:** Her adımın önünde bir bekleme kuyruğu vardır; adım için gereken kaynak (personel, oda, yatak, cihaz) boşalınca hasta hizmete alınır.
- **Yönlendirme noktası:** Hasta, HBYS verisinden kestirilen olasılıklara göre yollardan birine gider (travma oranı, renk oranları, tetkik ve konsültasyon olasılıkları, klinik karar sonuçları).
- **Öncelik kuralı:** Kuyrukta kırmızı hasta sarı ve yeşilden, sarı hasta yeşilden önce hizmet alır; travma ekibi aktivasyonu gerektiren çocuklar ayrıca önceliklendirilir.
- **Ortak kaynaklar:** İki yolun geçiş olasılıkları ve hizmet süreleri ayrı kestirilir, ancak her iki yol aynı fiziksel kaynakları (personel, odalar, görüntüleme cihazları, yataklar) paylaşır.
- **Yatış bekleme:** Servis ya da çocuk yoğun bakım yatağı dolu olduğunda, yatış kararı verilmiş hasta acil servisteki yatağını tutmaya devam eder. Bu bağlantı, hastanenin iç kapasite eksikliğinin acil servise nasıl yansıdığını modeller.

**Kaynaklar.** Modeldeki kaynaklar, KYO'larda pediatrik bakımda darboğaz olarak bildirilen kaynaklar (Atmis vd., 2023; Demirkol vd., 2025; Gök ve Melik, 2024; Hirshberg vd., 2001), çocuk travmatik beyin hasarı bakım sürecini DES ile modelleyen çalışmada test edilen kaynaklar (Ajdari vd., 2018) ve kliniğin süreç yapısı dikkate alınarak seçilmiştir:

| Kaynak | DES'te temsil | Olağan dönem kapasitesi | İlgili stres ekseni |
|---|---|---|---|
| Çocuk acil uzman hekimi, asistan hekim | Personel havuzu | [YAZAR: vardiyaya göre sayı] | S2 |
| Triyaj hemşiresi, acil servis hemşiresi | Personel havuzu | [YAZAR] | S2 |
| Travma ekibi | Ekip kaynağı (birden fazla rol aynı anda tutulur) | [YAZAR: ekip bileşimi] | S2 |
| Travma alanı, acil müdahale odası, gözlem yatağı, muayene odası (çocuk acil servisinin alanları) | Fiziksel kaynak | [YAZAR: oda/yatak sayısı] | S3 |
| Röntgen, ultrason, bilgisayarlı tomografi | Paylaşımlı fiziksel kaynak | [YAZAR: acil servise ayrılan kapasite] | Duyarlılık analizi |
| Servis yatakları | Çıkış kaynağı | [YAZAR] | S3 |
| Çocuk yoğun bakım (ÇYB) yatakları | Çıkış kaynağı | [YAZAR] | S4 |
| Ameliyathane | Çıkış kaynağı | [YAZAR: çocuk cerrahisine ayrılan salon] | Duyarlılık analizi |
| Konsültan hekimler (çocuk cerrahisi, ortopedi, beyin cerrahisi vb.) | Dış gecikme (yanıt süresiyle) | – | Duyarlılık analizi |

Kliniğe özgü ayrıntılar (travma hastasının tanımı, alan ve yatak sayıları, travma ekibinin bileşimi, konsültasyon zinciri) İP2'nin ilk görevi olan kavramsal model toplantısında kesinleştirilecektir.

## 2.3. Veri ve Parametrelendirme: Olağan Dönem Kapasitesi (İP1)

Dijital ikizin parametrelerini çocuk acil servisinin **olağan dönemdeki** işleyişinden elde edeceğiz. Bunun nedeni basittir: Bir acil servisin ani yük karşısındaki davranışını olağan dönemdeki kapasite sınırları, kaynak kullanım örüntüleri ve hasta yükü belirler. Olağan dönem verisiyle kalibre edilip geçerlenen bir modelde zorlanmayı kontrollü biçimde artırdığımızda, sistemin hangi düzeyde ve hangi kaynaktan başlayarak işlevini yitirdiğini görebiliriz. Gerçek bir hastanenin personel, kaynak ve mekân yapısını temsil eden bütüncül hastane simülasyonlarının farklı KYO türlerini karşılama kapasitesini incelemek için kullanılması (TariVerdi vd., 2018) ve hastanelerin ani yük kapasitesini bileşen düzeyinde sayısal olarak belirleyen simülasyon yöntemleri (Montán vd., 2023) bu yaklaşımı desteklemektedir.

Çalışma için KTÜ Klinik Araştırmalar Etik Kurulu'ndan onay alınacak ve tüm veriler kimliksizleştirilerek işlenecektir. [YAZAR: etik kurul başvuru durumu]

| Veri kaynağı | Ölçtüğü boyut | Elde edilecek parametreler |
|---|---|---|
| **HBYS kayıtları** (ana kaynak; pandemi sonrası son üç tam yıl [YAZAR: yıllar ve yaklaşık başvuru sayısı]) | Talep, hasta akışı ve bekleme | Saatlik ve günlük geliş oranları ile mevsimsellik; geliş biçimi; yaş grubu; triyaj rengi; travma / travma dışı ayrımı ve tanı grubu; tetkik, görüntüleme ve konsültasyon olasılıkları ile istem-sonuç süreleri; klinik karar sonuçlarının (taburculuk, servis, ameliyathane, ÇYB, sevk) olasılıkları; bekleme süreleri, acil serviste kalış süresi ve yatış bekleme süresi |
| **Zaman-hareket gözlemi** (yalnızca HBYS'de zaman damgası bulunmayan adımlar) | Süreç süreleri | Triyaj, travma ekibinin toplanma ve birincil değerlendirme süresi, muayene, işlem ve transfer süreleri |
| **Kadro ve kapasite bilgisi** (nöbet listeleri, klinik kayıtları) | Kaynak kapasitesi | Vardiyaya göre rol başına personel sayısı; oda, yatak, görüntüleme ve ameliyathane kapasitesi; servis ve ÇYB yatak sayıları |

**Veri döneminin seçimi.** HBYS kayıtlarında pandemi sonrası son üç tam yılı kullanacağız. Bu tercihin üç gerekçesi var. Birincisi, COVID-19 pandemisi döneminde çocuk acil servislerine başvurular belirgin biçimde azalmış (DeLaroche vd., 2021; Finkelstein vd., 2021), hasta karışımı ve aciliyet düzeyi değişmiş (Finkelstein vd., 2021) ve solunum yolu hastalıklarının mevsimsel örüntüsü bozulmuştur (Be'er vd., 2022). Kısıtlamaların kaldırılmasının ardından da 2022 yılının ortasına kadar olağan dışı solunum yolu enfeksiyonu artışları gözlenmiştir (Lenglart vd., 2025). 2020–2022 dönemini içeren bir veri serisi, bu yüzden kliniğin olağan dönem profilini yansıtmaz. İkincisi, çocuk acil başvuruları belirgin bir mevsimsellik gösterir; her mevsimi en az iki kez gözlemek gerekir. Üçüncüsü, geçerlemeyi kalibrasyonda kullanılmamış bağımsız bir veriyle yapabilmek için ayrı bir dönem ayırmamız gerekir. Bu nedenle ilk iki yılın verisini parametre kestirimi ve kalibrasyon için kullanacak, son yılın verisini yalnızca geçerlemeye ayıracağız. Türkiye'deki bir çocuk acil servisinde yürütülen bir çalışmada da modellerin pandemi gibi olayların yol açtığı veri kaymasına karşı dönemsel olarak güncellenmesi önerilmiştir (Akbasli vd., 2025); bu öneri dijital ikizin dönemsel güncelleme ilkesiyle örtüşmektedir.

**HBYS kayıtları.** Elektronik sağlık kayıtları acil servis simülasyonlarının en yaygın girdi kaynağıdır. Ne var ki eksik ya da tutarsız kayıtlar ve hatalı zaman damgaları gibi sorunlar bu kayıtlarda sık görülür. Bu yüzden kayıtları, acil servis simülasyonları için önerilen veri kalitesi çerçevesine göre sistematik olarak değerlendireceğiz (Vanbrabant vd., 2019a). Saatlik geliş örüntülerini, acil servis gelişlerinin saatlik olasılıksal tahmini için önerilen yöntemlerle modelleyeceğiz (Rostami-Tabar vd., 2024). Travma hastalarını HBYS'de tanı kodları ve geliş şikâyetiyle birlikte tanımlayacak, bu tanımı örneklem dosya incelemesiyle doğrulayacağız. [YAZAR: travma tanımı için tanı kodu listesi]

**Zaman-hareket gözlemi.** HBYS'de bazı adımların, örneğin travma ekibinin toplanma süresinin ya da işlem sürelerinin zaman damgası bulunmaz. Bunları standart bir etkinlik sınıflamasıyla doğrudan gözlem yoluyla ölçeceğiz. Gözlemler farklı vardiyaları ve haftanın farklı günlerini kapsayacak, gözlemlerde hiçbir kimlik bilgisi kaydedilmeyecektir. [YAZAR: gözlem süresi ve örneklem]

**Girdi modelleme ve belirsizlik.** Süre ve geliş verilerine olasılık dağılımları uyduracak ve uyumu Kolmogorov-Smirnov ve Anderson-Darling testleriyle sınayacağız. Hasta gelişlerini zamana bağlı (homojen olmayan) Poisson süreciyle modelleyecek, bu varsayımı veriyle sınayacağız (Kim ve Whitt, 2014); geliş hızını parçalı sabit bir yaklaşımla belirleyeceğiz (De Santis vd., 2022). Kavramsal modeli, simülasyon için önerilen kavramsal modelleme ilkelerine göre belgeleyeceğiz (Robinson, 2008). Gerçek girdi dağılımını hiçbir zaman tam olarak bilemeyiz; bu girdi belirsizliği göz ardı edildiğinde simülasyon çıktıları yanıltıcı olabilir (Corlu vd., 2020). Bu yüzden parametreleri modele tek bir nokta değeri olarak değil, güven aralıklarıyla aktaracak ve bu belirsizliği sonuçlara da yansıtacağız. Doğrudan ölçülemeyen parametreleri ise simülasyon çıktısı ile gerçek veri arasındaki farkı en aza indiren bir kalibrasyon yöntemiyle kestireceğiz (De Santis vd., 2023).

İP1'in ara çıktıları, her parametrenin değerini, dağılımını, belirsizlik aralığını ve veri kaynağını gösteren **parametre tablosu** ile kliniğin **olağan dönem kapasite profilidir**. Kapasite profili; saatlik hasta yükünü, renge ve alana (travma alanı / diğer alanlar) göre bekleme sürelerini, acil serviste kalış süresini, kaynak doluluk oranlarını ve yatış bekleme sürelerini içerecektir.

## 2.4. Dijital İkizin Geliştirilmesi (İP2)

İP2'de Şekil 2.2'deki akışı, Bölüm 2.2'deki kaynak yapısıyla birlikte DES modeline dönüştüreceğiz. Geliştirme modüler ilerleyecektir: önce genel çocuk acil akışı, ardından travma alanı ve travma ekibi kaynağı, son olarak servis ve ÇYB yatış bekleme bağlantısı eklenecektir. Model; HBYS'den gelen veriyle parametreleri güncelleyen bir veri modülü ile senaryoları ve deneyleri yöneten bir deney modülü içerecektir. DES'i dijital ikiz mimarisiyle birleştiren yoğun bakım iş akışı uygulaması (Kuruppu Appuhamilage vd., 2025) ve hastane hasta yolları için DES tabanlı dijital ikiz uygulamaları (Karakra vd., 2022; Karakra vd., 2025) bu tasarıma örnek oluşturmaktadır.

**Yazılım.** Modeli ticari bir simülasyon paketiyle değil, proje ekibindeki endüstri mühendisleriyle kendimiz geliştireceğiz. [YAZAR: sistemin adı ve programlama altyapısı] Bu tercih, modelin kurumun veri yapısına bağlanmasını, kliniğe özgü süreç ayrıntılarının eksiksiz temsil edilmesini ve optimizasyon modülüyle doğrudan bütünleşmesini sağlayacak; ticari lisans maliyeti de doğmayacaktır.

## 2.5. Doğrulama, Kalibrasyon ve Geçerleme (İP3)

Sağlık dijital ikizi çalışmalarının en zayıf halkası doğrulama ve uygulama aşamalarıdır (Xames ve Topcu, 2024). Bu nedenle bu aşamayı ayrı bir iş paketi olarak planladık.

- **Doğrulama (verification):** Kodun kavramsal modele uygunluğu; tek hastanın adım adım izlenmesi, uç değer testleri ve kaynak kullanım dengesi kontrolleriyle sınanacaktır (Sargent, 2013).
- **Kalibrasyon:** Parametreler, gözlenen ve modellenen değerler arasındaki farkı en aza indiren simülasyon tabanlı bir optimizasyonla ayarlanacaktır (De Santis vd., 2023). Kalibrasyonda yalnızca veri döneminin ilk iki yılı kullanılacaktır.
- **Geçerleme (validation):** Model, kalibrasyonda kullanılmayan son yılın verisiyle karşılaştırılacaktır. Saatlik başvuru sayısı, bekleme süresi, acil serviste kalış süresi ve yatış oranı için ortalama mutlak yüzde hata (MAPE) ve kök ortalama kare hata (RMSE) hesaplanacak, **MAPE ≤ %15** kabul ölçütü olarak kullanılacaktır (H1). Gözlenen ve modellenen dağılımlar Kolmogorov-Smirnov testiyle, ortalamalar Welch t veya Mann-Whitney U testiyle karşılaştırılacaktır. Geçerleme adımları, simülasyon modellerinin doğrulama ve geçerlemesi için önerilen çerçeveye (Sargent, 2013) ve acil servis DES modellerinde kullanılan geçerleme yöntemlerinin sistematik derlemesine (Doudareva ve Carter, 2022) dayanacaktır. Model ve deneyler STRESS raporlama kılavuzuna göre raporlanacaktır (Monks vd., 2019).
- **Yüz geçerliliği:** Proje ekibindeki çocuk acil ve acil tıp uzmanları modelin davranışını ve çıktılarını değerlendirecektir.

## 2.6. Stres Testi: Kırılma Noktalarının Belirlenmesi (İP4)

Geçerlenmiş dijital ikizi olağan dönem temel durumundan başlatıp dört eksende kontrollü biçimde zorlayacağız. Stres testinin mantığı, sistemi işlevini sürdürmekte zorlanacağı varsayımsal senaryolarla zorlayarak kapasitesini sınamaktır. Bu yaklaşım, sağlık sistemlerinde veri temelli modellerle bakımın sürdürülemez hâle geldiği eşikleri ve darboğazları belirlemek için kullanılmıştır (Kaleta vd., 2022); söz konusu çalışma ajan tabanlı bir model kullanmış olsa da stres testi mantığı DES'e doğrudan aktarılabilir. Doluluk arttıkça bekleme ve yatış reddi olasılığının doğrusal olmayan biçimde arttığı (Bagust vd., 1999; Green, 2002) ve servis iş yükünün belirli bir eşiğin üzerinde mortaliteyi artırdığı (Kuntz vd., 2015) gösterilmiştir; kırılma noktası kavramımız bu kanıta dayanmaktadır. Hastane dayanıklılığını mekân, malzeme, personel, sistem, strateji ve hizmet bileşenlerinin etkileşimi olarak tanımlayan çerçeve (Khalil vd., 2022) ise stres eksenlerinin seçimine temel oluşturmaktadır.

| Eksen | Soru | Değiştirilen parametre | Düzeyler |
|---|---|---|---|
| **S1** Hasta sayısı artışı | Hasta sayısı çok olursa ne olur? | Geliş hızı; olağan hasta karışımı ve travma ağırlıklı karışım | 1×, 1,25×, 1,5×, 2×, … [YAZAR: üst sınır] |
| **S2** Personel eksikliği | Personel eksik kalırsa ne olur? | Vardiyaya göre hekim ve hemşire sayısı; travma ekibinin toplanabilirliği | %100, %90, %80, … [YAZAR: alt sınır] |
| **S3** Yatak eksikliği | Yatak eksik kalırsa ne olur? | Travma alanı, acil müdahale odası, gözlem ve servis yatağı sayısı | [YAZAR: adım ve alt sınır] |
| **S4** Yoğun bakım eksikliği | Yoğun bakım eksik kalırsa ne olur? | ÇYB yatak sayısı | [YAZAR] |
| **S5** Birleşik | Birden fazla zorlanma birlikte olursa ne olur? | S1 ile S2–S4'ün seçili bileşimleri | [YAZAR: bileşim tasarımı] |

Eksenler, ani yük kapasitesini personel, malzeme ve fiziksel alan bileşenleriyle tanımlayan çerçeveyi izler (Barbisch ve Koenig, 2006; Watson vd., 2013). Hasta artışının gerçekçi büyüklüğü için ani geliş tepelerinin acil servis üzerindeki etkisini DES ile inceleyen çalışma (Fava vd., 2022) ve pandemi sonrası çocuk yatak gerilimine ilişkin veriler (Ijaz vd., 2025) dikkate alınacaktır. Yatışı beklenen çocukların acilde bekletilmesinin servis sonuçlarını kötüleştirdiği gösterildiği için (Bekmezian ve Chung, 2012) yatak ve yoğun bakım eksiklerini yatış bekleme üzerinden modelleyeceğiz; yoğun bakım kapasitesine bağlı kayıpları senaryo modeliyle inceleyen çalışma (Wood vd., 2020) S4'ün tasarımına örnek oluşturmaktadır.

S1'deki **travma ağırlıklı karışım**, çok sayıda travmalı çocuğun kısa sürede geldiği kitlesel yaralanma durumunu (ör. deprem, patlama) temsil eder. Bu karışımın tanımında 2023 depremlerine ait pediatrik veriler kullanılacaktır: başvuruların zamana göre dağılımı (Uluöz ve Gökmen, 2023; Sarı vd., 2023), yaralanma türleri ve yaş dağılımı (Acar vd., 2026; Aldas vd., 2026), ezilme sendromu ve böbrek replasman tedavisi gereksinimi (Atmis vd., 2023; Demirkol vd., 2025) ile yatış ve cerrahi oranları (Uluöz ve Gökmen, 2023; Aldas vd., 2026). KYO türlerine göre hasta kategorileri ve geliş örüntüleri için bütüncül hastane simülasyonu çalışmasından (TariVerdi vd., 2018) yararlanılacaktır. Kitlesel yaralanmada travma iş yükünün triyaj ve cerrahi kapasiteyle ilişkisini inceleyen bilgisayar modelleri (Hirshberg vd., 2001; Hirshberg vd., 2010) senaryo kurgusuna yön verecektir. Diğer olay türlerine özgü karışım için doğrulanmış pediatrik veri bulunmadığından klinik ekibin önerdiği aralıklar kullanılacak ve bu varsayım duyarlılık analizinde sınanacaktır.

**Göstergeler ve kırılma noktasının tanımı.** Her senaryoda acil servis simülasyonlarında kullanılan temel performans göstergeleri (Mehrolhassani vd., 2025) izlenecektir: kritik hastanın (kırmızı ve travma ekibi aktivasyonu) müdahaleye erişim süresi, renge göre bekleme süresi, acil serviste kalış süresi, kaynak doluluk oranları, yatış bekleme süresi ve bekleyen hasta sayısı. Bir göstergenin kritik eşiği aştığı en düşük stres düzeyi, o kaynak ve eksen için **kırılma noktası** olarak kabul edilecektir. [YAZAR: her gösterge için kritik eşik; klinik ekip tarafından belirlenecek] Kritik eşik aşıldığında son iki düzey arasında ince tarama yapılarak kırılma noktası daha hassas belirlenecektir. Bu tanım her senaryoda üç soruya yanıt vermemizi sağlayacak: Hangi kaynak ilk önce tükeniyor? Darboğazlar hangi sırayla beliriyor? Sistem hangi düzeyde işlevini yitiriyor? Hastanelerin ani yük kapasitesini, kapasiteyi sınırlayan etmenler üzerinden belirleyen simülasyon çalışmaları (Montán vd., 2023) bu çözümleme için yöntemsel bir örnektir.

**H2 ve H3'ün sınanması.** H2 için S1 ekseninde ilk tükenen kaynak ve kırılma düzeyi, olağan ve travma ağırlıklı karışımlar arasında karşılaştırılacaktır. H3 için S5'te hasta artışı ile personel eksikliği birlikte uygulanacak; birleşik senaryodaki kırılma düzeyi, iki zorlanmanın ayrı ayrı etkilerinden beklenen düzeyle karşılaştırılarak etkileşim etkisi sınanacaktır.

**Tekrar ve duyarlılık.** Her senaryo-düzey bileşiminin tekrar sayısı, güven aralığının yarı genişliğine dayalı otomatik bir yöntemle belirlenecek (Hoad vd., 2010) ve en az 30 olacaktır. Kırılma noktalarının girdi belirsizliğine (Corlu vd., 2020) ne kadar duyarlı olduğu, temel parametrelerin ±%20 değiştirildiği bir duyarlılık analiziyle sınanacaktır. ±%20 aralığı projenin tasarım tercihidir; analiz, girdi belirsizliği yaklaşımı (Corlu vd., 2020) ve model geçerleme çerçevesi (Sargent, 2013) içinde yürütülecektir. Görüntüleme ve ameliyathane kapasitesi ile konsültan yanıt süreleri de bu analizde ele alınacaktır.

İP4'ün temel çıktısı, her eksen için kırılma noktalarını ve darboğaz sırasını gösteren **kapasite-dayanıklılık haritasıdır** (AS2, AS3).

## 2.7. Kırılma Noktalarını İyileştiren Politikaların Çok Amaçlı Optimizasyonla Belirlenmesi (İP5)

İP4 sistemin nerede kırıldığını gösterir; İP5 ise bu kırılmaları nasıl erteleyebileceğimizi arar. Bu aşamada dijital ikizi bir optimizasyon algoritmasına bağlayacak ve kırılma noktalarını daha yüksek yük düzeylerine taşıyan kaynak kullanım politikalarını arayacağız.

**Karar değişkenleri:** Vardiyaya göre hekim ve hemşire sayıları ve görev dağılımı, ek yatak ve alan açılması, ters triyajın (erken taburculuk) başlatılma eşiği (Kelen vd., 2017; Bird vd., 2020) ile çocuk yoğun bakım ve ameliyathane için önceliklendirme kuralları.

**Amaç fonksiyonları:**
- **f1:** Kritik (kırmızı ve travma ekibi aktivasyonu) çocukların müdahaleye erişim süresini en aza indirmek (Hupert vd., 2007).
- **f2:** Tüm çocukların ortalama bekleme süresini en aza indirmek (Feng vd., 2017).
- **f3:** Personel kullanım oranını en aza indirmek.

**Kısıtlar:** Toplam personel ve yatak üst sınırları, klinik olarak zorunlu en düşük personel düzeyleri ve pediatrik kitlesel kritik bakım önerilerindeki kapasite artırma sınırları (Kissoon, 2011; Christian vd., 2011).

**Çözüm yöntemi:** Amaç fonksiyonlarının değerleri ancak dijital ikiz çalıştırılarak hesaplanabilir; bu nedenle simülasyon tabanlı optimizasyon kullanacağız. Acil serviste ve afet ortamında çok amaçlı simülasyon-optimizasyon uygulamaları bu yaklaşımı desteklemektedir (Feng vd., 2017; Ahmed ve Alkhamis, 2009; Ouda vd., 2025). Arama algoritması olarak NSGA-II kullanılacaktır (Deb vd., 2002). Hesaplama yükünün yüksek olması durumunda vekil model (metamodel) kullanımı değerlendirilecektir (Zeinali vd., 2015). Pareto çözümlerinin kalitesi hipervolüm göstergesiyle izlenecektir. H4, optimize edilen politikalar ile mevcut uygulamanın f1, f2 ve f3 değerlerinin eşleştirilmiş karşılaştırmasıyla sınanacaktır.

**Senaryo analiz arayüzü.** Sonuçların klinik ekip tarafından incelenebilmesi için, kullanıcının bir senaryo seçerek (stres ekseni ve düzeyi, başlangıç saati) dijital ikizin öngördüğü darboğazları ve Pareto çözümlerini görebileceği basit bir arayüz hazırlanacaktır. Arayüzü projenin ana çıktısı olarak değil, bulguları klinik ekibe aktarmanın yardımcı bir aracı olarak görüyoruz. [YAZAR: arayüz biçimi]

## 2.8. Politikaların Masa Başı Tatbikatla Klinik Değerlendirmesi (İP6)

İP5'te belirlenen politikalar, KTÜ Çocuk Acil Kliniği ekibiyle yapılacak masa başı tatbikatlarda sınanacaktır. Tatbikatta karar vericiler aynı senaryoyu iki kez yönetecek: önce kendi alışılmış uygulamalarıyla, ardından dijital ikizin önerdiği politikalar ışığında. Önerilen politikalar ile ekip kararları karşılaştırılacak, politikaların klinik uygulanabilirliği değerlendirilecek ve arayüzün kullanılabilirliği yapılandırılmış bir geri bildirim formuyla değerlendirilecektir. [YAZAR: kullanılacak ölçek] Bu iş paketini bir yaygınlaştırma faaliyeti olarak değil, model bulgularının klinik gerçeklikle yüzleştirildiği bir doğrulama adımı olarak tasarladık.

## 2.9. Değişkenler

| Tür | Değişken | İlgili İP |
|---|---|---|
| Bağımsız (stres) | Geliş hızı ve hasta karışımı (S1), personel sayısı (S2), acil müdahale, gözlem ve servis yatağı sayısı (S3), ÇYB yatak sayısı (S4), birleşik senaryolar (S5) | İP4 |
| Bağımsız (karar) | Vardiyaya göre personel dağılımı, ek yatak ve alan, ters triyaj eşiği, ÇYB ve ameliyathane önceliklendirmesi | İP5 |
| Bağımlı | Kritik çocukların müdahaleye erişim süresi (f1) | İP4–İP5 |
| Bağımlı | Renge göre bekleme süresi ve acil serviste kalış süresi (f2) | İP3–İP5 |
| Bağımlı | Personel kullanım oranı (f3) ve kaynak doluluk oranları | İP4–İP5 |
| Bağımlı | Yatış bekleme süresi, bekleyen hasta sayısı | İP4 |
| Bağımlı | Kırılma noktası (bir göstergenin kritik eşiği aştığı en düşük stres düzeyi) | İP4 |

## 2.10. İstatistiksel Yöntemler

- **Girdi verileri (İP1):** Tanımlayıcı istatistikler; dağılım uydurma; Kolmogorov-Smirnov ve Anderson-Darling uyum testleri; HBYS kayıtlarında eksik ve tutarsız kayıt analizi (Vanbrabant vd., 2019a).
- **Geçerleme (İP3, H1):** MAPE ve RMSE; Kolmogorov-Smirnov, Welch t veya Mann-Whitney U testleri.
- **Simülasyon çıktıları (İP4–İP5):** Tekrarlar üzerinden ortalamalar ve %95 güven aralıkları; senaryo ve politika karşılaştırmalarında aynı rastgele sayı akışlarıyla eşleştirilmiş karşılaştırmalar.
- **Stres testi (İP4, H2–H3):** Her düzeyde göstergelerin kritik eşiği aşma olasılığı; kırılma noktaları için güven aralıkları; H2 için karışımlar arası karşılaştırma; H3 için birleşik ve tek eksenli senaryoların karşılaştırılmasıyla etkileşim analizi.
- **Duyarlılık (İP4):** Temel parametrelerin ±%20 değiştirilmesi.
- **Optimizasyon (İP5, H4):** Hipervolüm göstergesi; optimize edilen ve mevcut politikaların f1, f2 ve f3 değerlerinin eşleştirilmiş karşılaştırması.

## 2.11. Ön Çalışma

Projeye hazırlık olarak pediatrik afet yaralanmaları, ani yük kapasitesi, acil servis simülasyonu, kaynak tahsisi, sağlıkta dijital ikiz, simülasyon girdi modelleme, stres testi ve veri dönemi seçimi konularında hakemli makaleleri kapsayan bir ön literatür taraması yaptık. Klinik ekip ve endüstri mühendisleriyle birlikte kliniğin hasta akış şemasını (Şekil 2.2), DES kaynak yapısını ve personel rollerini tanımlayan kavramsal model dokümanlarını hazırladık. [YAZAR: Kliniğin mevcut verisine ilişkin ön analiz, kat planı veya pilot model varsa burada belirtilmeli.]
