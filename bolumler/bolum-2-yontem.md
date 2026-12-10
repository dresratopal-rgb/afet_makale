# 2. Yöntem

<!-- Kurallar: AGENTS.md. Form: 1001-BF-01 (28/01/2025).
TASLAK v4 (10.12.2026): yazar onayıyla ikinci, daha derin hümanizasyon (içerik, atıflar ve sayılar değişmedi).
Atıf: [#N] = literatur-taramasi/index.md (#1–#60), dijital-ikiz.md (#61–#90), parametrelendirme-ve-stres-testi.md (#91–#106), veri-donemi.md (#107–#112); DOI doğrulandı, SJR DOĞRULANACAK.
[KAYNAK GEREKLİ: ...] = genel yöntem bilgisi; taramada Q1/Q2 kaynağı henüz yok, kaynak bulunmadan başvuruya girmez.
[YAZAR] = yazarın kararı. Yazar kararları: AnyLogic yok (ekibin kendi modeli), PAKİ yok, Delphi yok.
Sayısal eşikler (MAPE ≤ %15, ≥30 tekrar, ±%20 duyarlılık, ≥%20/%15 iyileşme) yazarın v3 taslağından alınmıştır. -->

## 2.1. Araştırma Tasarımı

Proje, model temelli ve nicel bir araştırmadır. Pilot alanımız KTÜ Tıp Fakültesi Çocuk Acil Kliniği'dir. Kliniğin hasta akışını, mekânını ve kaynaklarını hibrit bir simülasyon modeliyle temsil edeceğiz. Bu modeli gerçek klinik veriyle besleyip doğruladığımızda, model kliniğin **dijital ikizine** dönüşecektir. Dijital ikiz bize sanal bir deney ortamı sunar: Deprem, patlama ve KBRN olayı gibi kitlesel yaralanma olayı (KYO) senaryoları, tek bir hasta ya da çalışan riske atılmadan bu ortamda sınanabilir.

"Dijital ikiz" ile "simülasyon modeli" arasındaki ayrımı tasarımın başında açıkça tanımlayacağız [#62]. Bizim için dijital ikiz; kliniğin gerçek mekân ve kaynak yapısını temsil eden, HBYS verisiyle dönemsel olarak güncellenebilen ve güncel klinik durumdan başlayarak "ne olur?" senaryolarını çalıştırabilen bir model olacaktır. Bu yapı, acil servisler için önerilen dijital ikiz mimarilerindeki "dijital gölge" ve "senkronize ikiz" kullanım biçimleriyle uyumludur [#74]. Klinik sistemlere gerçek zamanlı ve otomatik bir veri bağlantısı kurmayı hedeflemiyoruz. İkiz, kimliksizleştirilmiş verinin dönemsel olarak aktarılmasıyla güncellenecektir. [YAZAR: güncelleme sıklığı ve HBYS'den veri aktarım yolu]

Araştırmayı birbirini izleyen altı iş paketinde (İP) yürüteceğiz (Şekil 2.1):

1. **İP1 – Olağan dönem verisinin toplanması ve model parametrelerinin belirlenmesi**
2. **İP2 – Çocuk acil servisinin dijital ikizinin geliştirilmesi**
3. **İP3 – Dijital ikizin doğrulanması, kalibrasyonu ve geçerlenmesi**
4. **İP4 – KYO senaryolarında stres testi ve kırılma noktalarının belirlenmesi**
5. **İP5 – Kırılma noktalarını iyileştiren politikaların çok amaçlı optimizasyonla belirlenmesi**
6. **İP6 – Politikaların masa başı tatbikatla klinik değerlendirmesi**

**Şekil 2.1. Yöntem akış şeması**

```
 İP1 Olağan dönem       ──► İP2 Dijital ikiz ──► İP3 Doğrulama ve  ──► İP4 Stres testi       ──► İP5 Çok amaçlı     ──► İP6 Masa başı
 parametreleri              (DES + ABS,           geçerleme              (deprem, patlama,         optimizasyon           tatbikat
 (HBYS, zaman-hareket,      mekân modeli)         (MAPE ≤ %15)           KBRN; kırılma             (NSGA-II, Pareto       (klinik ekip
 kamera)                                                                  noktaları)                cephesi)               değerlendirmesi)
        ▲                                                                                                                      │
        └───────────────────────────── dönemsel veri güncellemesi ◄─────────────────────────────────────────────────────────────┘
```
<!-- Şekil başvuru öncesinde grafik olarak yeniden çizilecek (sekiller/). -->

## 2.2. Parametrelendirme: Olağan Dönem Verisiyle Temel Kapasite Profili (İP1)

Dijital ikizin parametrelerini çocuk acil servisinin **olağan dönemdeki** işleyişinden elde edeceğiz. Bunun nedeni basittir: Bir acil servisin ani yük karşısındaki davranışını, olağan dönemdeki kapasite sınırları, kaynak kullanım örüntüleri ve hasta yükü belirler. Olağan dönem verisiyle kalibre edilip geçerlenen bir modelde yükü kontrollü biçimde artırdığımızda, sistemin hangi yük düzeyinde ve hangi kaynaktan başlayarak işlevini yitirdiğini görebiliriz. Gerçek bir hastanenin personel, kaynak ve mekân yapısını temsil eden bütüncül hastane simülasyonlarının farklı KYO türlerini karşılama kapasitesini incelemek için kullanılması [#101] ve hastanelerin ani yük kapasitesini bileşen düzeyinde sayısal olarak belirleyen simülasyon yöntemleri [#102] bu yaklaşımı desteklemektedir.

Çalışma için KTÜ Klinik Araştırmalar Etik Kurulu'ndan onay alınacak ve tüm veriler kimliksizleştirilerek işlenecektir. [YAZAR: etik kurul başvuru durumu] Parametrelendirmede birbirini tamamlayan üç veri kaynağını bir arada kullanacağız (veri üçlemesi):

| Veri kaynağı | Ölçtüğü boyut | Elde edilecek parametreler |
|---|---|---|
| **HBYS kayıtları** (pandemi sonrası son üç tam yıl [YAZAR: yıllar ve yaklaşık başvuru sayısı]) | Talep ve hasta akışı | Saatlik ve günlük geliş oranları ile mevsimsellik; yaş grubu (bebek, çocuk, ergen), triyaj kategorisi ve tanı grubu dağılımı; tetkik, konsültasyon ve yatış olasılıkları; acil serviste kalış süresi; servise, çocuk yoğun bakıma ve ameliyathaneye geçiş oranları |
| **Zaman-hareket analizi** (doğrudan gözlem) | Süreç süreleri ve personel iş yükü | Triyaj, resüsitasyon, muayene ve işlem süreleri; hekim ve hemşirelerin zamanlarını etkinliklere göre dağılımı ve iş kesintileri; hasta, refakatçi ve personelin alan içindeki hareketleri |
| **Kamera tabanlı yoğunluk ölçümü** (kimliksizleştirilmiş görüntü) | Mekân kullanımı ve kalabalık | Bekleme ve tedavi alanlarında saatlik kişi sayısı ve yoğunluk; refakatçi sayısı; alan doluluğu |

**Veri döneminin seçimi.** HBYS kayıtlarında pandemi sonrası son üç tam yılı kullanacağız. Bu tercihin üç gerekçesi var. Birincisi, COVID-19 pandemisi döneminde çocuk acil servislerine başvurular belirgin biçimde azalmış [#107, #108], hasta karışımı ve aciliyet düzeyi değişmiş [#108] ve solunum yolu hastalıklarının mevsimsel örüntüsü bozulmuştur [#109]. Kısıtlamaların kaldırılmasının ardından da 2022 yılının ortasına kadar olağan dışı solunum yolu enfeksiyonu artışları gözlenmiştir [#110]. 2020–2022 dönemini içeren bir veri serisi, bu yüzden kliniğin olağan dönem profilini yansıtmaz. İkincisi, çocuk acil başvuruları belirgin bir mevsimsellik gösterir; her mevsimi en az iki kez gözlemek gerekir. Üçüncüsü, geçerlemeyi kalibrasyonda kullanılmamış bağımsız bir veriyle yapabilmek için ayrı bir dönem ayırmamız gerekir. Bu nedenle ilk iki yılın verisini parametre kestirimi ve kalibrasyon için kullanacak, son yılın verisini yalnızca geçerlemeye ayıracağız. Türkiye'deki bir çocuk acil servisinde yürütülen bir çalışmada da modellerin pandemi gibi olayların yol açtığı veri kaymasına karşı dönemsel olarak güncellenmesi önerilmiştir [#111]; bu öneri dijital ikizin dönemsel güncelleme ilkesiyle örtüşmektedir.

**HBYS kayıtları.** Elektronik sağlık kayıtları acil servis simülasyonlarının en yaygın girdi kaynağıdır. Ne var ki eksik ya da tutarsız kayıtlar ve hatalı zaman damgaları gibi sorunlar bu kayıtlarda sık görülür. Bu yüzden kayıtları, acil servis simülasyonları için önerilen veri kalitesi çerçevesine göre sistematik olarak değerlendireceğiz [#91]. Saatlik geliş örüntüleri, acil servis gelişlerinin saatlik olasılıksal tahmini için önerilen yöntemlerle modellenecektir [#94].

**Zaman-hareket analizi.** Süreç sürelerinin ve personel iş yükünün önemli bir kısmı HBYS'de görünmez. Bunları standart bir etkinlik sınıflamasıyla, doğrudan gözlem yoluyla ölçeceğiz. Bu yöntem, acil servis hekim ve hemşirelerinin zamanlarını nasıl dağıttığını ve iş kesintilerini ölçmek için başarıyla uygulanmıştır [#95]. Gözlemler, farklı vardiyaları ve haftanın farklı günlerini kapsayacak biçimde planlanacaktır. [YAZAR: gözlem süresi ve örneklem] Uzun ve kesintili bir vardiyanın sonunda personelin performansı aynı kalmaz; modelde bu değişimi bir yorgunluk işleviyle temsil edeceğiz. Acil hekimlerinde iş kesintisi, çoklu görev ve uykusuzluğun görev hatalarıyla ilişkili bulunması [#96] bu işlevin gerekçesidir. İşlevin biçimi ve katsayıları zaman-hareket verisinden kestirilecektir.

**Kamera tabanlı yoğunluk ölçümü.** Kalabalık anlarda mekânın nasıl kullanıldığını ve refakatçi yoğunluğunu, kimliksizleştirilmiş kamera görüntülerinden derin öğrenme tabanlı kişi sayımı ve kalabalık analizi yöntemleriyle ölçeceğiz [#97, #98]. Görüntüler kişi tanımlamaya izin vermeyecek biçimde işlenecek ve yalnızca sayım ve yoğunluk verisi saklanacaktır. [YAZAR: kullanılacak kamera altyapısı ve KVKK/etik kurul izni] Ölçülen yoğunluk, modeldeki alan kapasitesi kısıtlarını ve refakatçi ajanlarının parametrelerini belirleyecektir. Mekân yerleşiminin süreç verimine etkisinin dijital ikizde temsil edilmesi, son dönem çalışmalarda önerilen bir yaklaşımdır [#79].

**Girdi modelleme ve belirsizlik.** Süre ve geliş verilerine olasılık dağılımları uydurulacak ve uyum Kolmogorov-Smirnov ve Anderson-Darling testleriyle sınanacaktır. Gerçek girdi dağılımını hiçbir zaman tam olarak bilemeyiz; bu girdi belirsizliği göz ardı edildiğinde simülasyon çıktıları yanıltıcı olabilir [#92]. Bu yüzden parametreleri modele tek bir nokta değeri olarak değil, güven aralıklarıyla aktaracak ve bu belirsizliği sonuçlara da yansıtacağız. Doğrudan ölçülemeyen parametreler ise simülasyon çıktısı ile gerçek veri arasındaki farkı en aza indiren bir kalibrasyon yöntemiyle kestirilecektir [#93].

İP1'in ara çıktıları, her parametrenin değerini, dağılımını, belirsizlik aralığını ve veri kaynağını gösteren **parametre tablosu** ile kliniğin olağan dönem **temel kapasite profilidir**. Kapasite profili, her kaynağın ortalama ve tepe kullanım oranlarını ve saatlik hasta yükünü içerecektir.

**KYO senaryo profilleri.** Olağan dönem parametreleri, İP4'te KYO senaryolarının üzerine bineceği temel durumu oluşturur. Olay türüne özgü hasta karışımını ve geliş örüntüsünü ise literatürden alacağız. Deprem senaryosu için 2023 depremlerine ait pediatrik veriler kullanılacaktır: başvuruların zamana göre dağılımı [#3, #12, #13], yaralanma türleri ve yaş dağılımı [#2, #7, #8], ezilme sendromu ve böbrek replasman tedavisi gereksinimi [#4, #6] ile yatış ve cerrahi oranları [#1, #3, #8]. KYO türlerine göre hasta kategorileri ve geliş örüntüleri için bütüncül hastane simülasyonu çalışmasından [#101] yararlanılacaktır. Patlama ve KBRN senaryoları için [KAYNAK GEREKLİ: Q1/Q2 pediatrik patlama ve KBRN KYO verisi taranacak].

## 2.3. Dijital İkizin Geliştirilmesi (İP2)

Sağlıkta simülasyon çalışmalarının yaklaşık üçte biri hibrit modeller kullanmaktadır [#30]. Acil serviste DES ile ABS'nin birlikte kullanımı kaynak çizelgelemesi [#44] ve hastane kapasitesi [#45] için uygulanmıştır. Yoğun bakım için geliştirilen bir dijital ikizde de süreçler ayrık olaylar, hasta ve klinisyenler ise ajanlar olarak modellenmiştir [#75]. Ajanlarla dijital ikizlerin sağlıkta bütünleştirilmesi de ayrıca tartışılmıştır [#73]. Biz de iki yaklaşımı şu şekilde birleştireceğiz.

**Kesikli olay simülasyonu (DES) bileşeni.** DES bileşeni hasta akışını ve kaynak kuyruklarını temsil edecektir. Akış; geliş, triyaj, resüsitasyon veya muayene, tetkik ve görüntüleme, konsültasyon, ileri girişim (ameliyathane), yatış (servis veya çocuk yoğun bakım) ve taburculuk ya da sevk aşamalarından oluşacaktır. KYO gelişleri, olay anından itibaren zamana göre değişen oranlı bir süreçle üretilecektir [KAYNAK GEREKLİ].

**Ajan tabanlı simülasyon (ABS) bileşeni.** ABS bileşeni, akışı etkileyen aktörlerin davranışını temsil edecektir:
- *Hasta ajanları* yaş grubu (bebek, çocuk, ergen), yaralanma türü, klinik ağırlık ve triyaj kategorisiyle tanımlanacaktır [#7, #8].
- *Refakatçi ajanları* hastaya eşlik eden ebeveynin alan kullanımını ve akış üzerindeki etkisini temsil edecektir. [YAZAR: refakatçi davranış kuralları hangi veriye dayanacak? Kaynak yoksa zaman-hareket gözlemine dayandırılmalı.]
- *Personel ajanları* hekim ve hemşirelerin görev atamasını ve iş yükünü temsil edecek; uzun ve kesintili çalışmada işlem süresinin uzaması yorgunluk işleviyle modellenecektir (Bölüm 2.2, [#96]).
- *Triyaj davranışı*, çocuklarda KYO triyaj sistemlerinin bildirilen doğruluk ve aşırı ya da eksik triyaj oranlarına göre modellenecektir [#20, #28, #29]. Aşırı triyajın kritik kaynaklar üzerindeki etkisi de modele yansıtılacaktır [#26, #38].

**Yazılım.** Modeli ticari bir simülasyon paketiyle değil, proje ekibindeki endüstri mühendisleriyle kendimiz geliştireceğiz. [YAZAR: sistemin adı ve programlama altyapısı] Bu tercih, modelin kurumun veri yapısına bağlanmasını, mekân modelinin kliniğe özgü olarak kurulmasını ve optimizasyon modülüyle doğrudan bütünleştirilmesini sağlayacak; ayrıca ticari lisans maliyeti doğmayacaktır.

**Kaynaklar.** Modelde triyaj alanı, resüsitasyon ve gözlem yatakları, muayene odaları, çocuk acil hekimi ve hemşiresi, ameliyathane ve çocuk yoğun bakım yatakları kaynak olarak yer alacaktır. Bu kaynaklar, KYO'larda pediatrik bakımda darboğaz olarak bildirilen kaynaklar dikkate alınarak seçilmiştir [#4, #6, #11, #26].

## 2.4. Doğrulama, Kalibrasyon ve Geçerleme (İP3)

Sağlık dijital ikizi çalışmalarının en zayıf halkası doğrulama ve uygulama aşamalarıdır [#67]. Bu nedenle bu aşamayı ayrı bir iş paketi olarak planladık.

- **Doğrulama (verification):** Kodun kavramsal modele uygunluğu; adım adım izleme, uç değer testleri ve animasyon üzerinden yapılacak gözden geçirmelerle sınanacaktır [KAYNAK GEREKLİ].
- **Kalibrasyon:** Parametreler, gözlenen ve modellenen değerler arasındaki farkı en aza indiren simülasyon tabanlı bir optimizasyonla ayarlanacaktır [#93]. Kalibrasyonda yalnızca veri döneminin ilk iki yılı kullanılacaktır.
- **Geçerleme (validation):** Model, kalibrasyonda kullanılmayan son yılın verisiyle karşılaştırılacaktır. Saatlik başvuru sayısı, bekleme süresi, acil serviste kalış süresi ve yatış oranı için ortalama mutlak yüzde hata (MAPE) ve kök ortalama kare hata (RMSE) hesaplanacak ve **MAPE ≤ %15** kabul ölçütü olarak kullanılacaktır (H1). Gözlenen ve modellenen dağılımlar Kolmogorov-Smirnov testiyle, ortalamalar ise Welch t veya Mann-Whitney U testiyle karşılaştırılacaktır [KAYNAK GEREKLİ]. Bu aşamada acil servis simülasyonlarının gerçek veriyle geçerlenmesine ilişkin örnek yaklaşımlar dikkate alınacaktır [#32].
- **Yüz geçerliliği:** Proje ekibindeki çocuk acil ve acil tıp uzmanları modelin davranışını ve animasyonunu değerlendirecektir.

## 2.5. Stres Testi: KYO Senaryolarında Kırılma Noktalarının Belirlenmesi (İP4)

Geçerlenmiş dijital ikizi, olağan dönem temel durumundan başlayıp pediatrik hasta yükünü kontrollü biçimde artırarak **stres testine** tabi tutacağız. Stres testinin mantığı, sistemi işlevini sürdürmekte zorlanacağı varsayımsal senaryolarla zorlayarak kapasitesini sınamaktır. Bu yaklaşım, sağlık sistemlerinde veri temelli ajan tabanlı modellerle sistemin bakım sunamaz hâle geldiği eşikleri ve darboğazları belirlemek için kullanılmıştır [#103]. Hastane dayanıklılığını mekân, malzeme, personel, sistem, strateji ve hizmet bileşenlerinin etkileşimi olarak tanımlayan kavramsal çerçeve [#104] ise modeldeki kaynak sınıflamasına temel oluşturacaktır.

**Yük artırımı.** Her KYO türü için pediatrik geliş hızı, temel durumun katları olarak (ör. 1×, 1,5×, 2×, … [YAZAR: üst sınır]) kademeli biçimde artırılacaktır. Hasta karışımı da olay türüne özgü profile göre değiştirilecektir; örneğin deprem senaryosunda ezilme yaralanmaları ve diyaliz gereksinimi bu profile eklenecektir [#4, #6]. Senaryolar aşağıdaki faktörlerle tanımlanacaktır:

| Faktör | Düzeyler |
|---|---|
| KYO türü | Deprem, patlama, KBRN olayı |
| Yük düzeyi | Temel duruma göre kademeli artış; düşük, orta ve yüksek şiddet bantları [YAZAR: sayısal tanım] |
| Ek koşullar | Olayın başladığı saat (gündüz veya gece vardiyası), personelin bir bölümünün hastaneye ulaşamaması, sevk olanağı |

**Kırılma noktasının tanımı.** Her senaryoda önceden tanımlanan performans göstergelerinin [#106] kritik eşiği aştığı en düşük yük düzeyi, o kaynak ve senaryo için kırılma noktası olarak kabul edilecektir. Kullanılacak göstergeler; kritik (kırmızı) çocukların müdahaleye erişim süresi, kaynak doluluk oranları, bekleyen hasta sayısı ve personel iş yüküdür. [YAZAR: her gösterge için kritik eşik değerleri; klinik ekip tarafından belirlenecek] Bu tanım, her senaryoda üç soruya yanıt vermemizi sağlayacak: Hangi kaynak ilk önce tükeniyor? Darboğazlar hangi sırayla beliriyor? Sistem hangi yük düzeyinde işlevini yitiriyor? Hastanelerin ani yük kapasitesini, kapasiteyi sınırlayan etmenler üzerinden belirleyen simülasyon çalışmaları [#102] bu çözümleme için yöntemsel bir örnek oluşturmaktadır.

**H2 ve H3'ün sınanması.** H2 için ilk tükenen kaynak ve kırılma noktasındaki yük düzeyi, KYO türleri arasında karşılaştırılacaktır. H3 için aynı senaryolar, triyaj doğruluğu, refakatçi yoğunluğu ve personel yorgunluğunun etkisinin kapatıldığı bir model sürümüyle de çalıştırılacak ve iki sürümdeki kırılma noktaları karşılaştırılacaktır.

**Tekrar ve duyarlılık.** Her senaryo-yük bileşimi en az 30 bağımsız tekrarla çalıştırılacak; tekrar sayısı gerektiğinde güven aralığının yarı genişliğine göre artırılacaktır. Kırılma noktalarının girdi belirsizliğine [#92] ne kadar duyarlı olduğu, ajan tabanlı modeller için önerilen protokollere [#99, #100] göre parametrelerin ±%20 değiştirildiği bir duyarlılık analiziyle sınanacaktır.

İP4'ün temel çıktısı, her KYO türü için kırılma noktalarını ve darboğaz sırasını gösteren **kapasite-dayanıklılık haritasıdır** (AS2, AS3).

## 2.6. Kırılma Noktalarını İyileştiren Politikaların Çok Amaçlı Optimizasyonla Belirlenmesi (İP5)

İP4 sistemin nerede kırıldığını gösterir; İP5 ise bu kırılmaları nasıl erteleyebileceğimizi arar. Bu aşamada dijital ikizi bir optimizasyon algoritmasına bağlayacak ve kırılma noktalarını daha yüksek yük düzeylerine taşıyan kaynak kullanım politikalarını arayacağız.

**Karar değişkenleri:** Zaman dilimlerine göre hekim ve hemşire sayıları ile görev dağılımı, resüsitasyon ve gözlem yatağı sayıları, ek alan açılması, ters triyajın (erken taburculuk) başlatılma eşiği [#18, #23] ve çocuk yoğun bakım ile ameliyathane için önceliklendirme kuralları.

**Amaç fonksiyonları:**
- **f1:** Kritik (kırmızı) çocukların müdahaleye erişim süresini en aza indirmek [#38].
- **f2:** Tüm çocukların ortalama bekleme süresini en aza indirmek [#47].
- **f3:** Personel iş yükünü (kişi başına kesintisiz çalışma süresi veya kullanım oranı) en aza indirmek.

[YAZAR: v3'teki "mortalite riski" ve "alan kullanımı" amaçları eklenecek mi?]

**Kısıtlar:** Toplam personel ve yatak üst sınırları, klinik olarak zorunlu en düşük personel düzeyleri, mekân kapasitesi ve pediatrik kitlesel kritik bakım önerilerindeki kapasite artırma sınırları [#16, #17].

**Çözüm yöntemi:** Amaç fonksiyonlarının değerleri ancak dijital ikiz çalıştırılarak hesaplanabilir; bu nedenle simülasyon tabanlı optimizasyon kullanacağız. Acil serviste ve afet ortamında çok amaçlı simülasyon-optimizasyon uygulamaları bu yaklaşımı desteklemektedir [#47, #60]. Arama algoritması olarak NSGA-II kullanılacaktır [#89]. Hesaplama yükünün yüksek olması durumunda vekil model (metamodel) kullanımı değerlendirilecektir [#49]. Pareto çözümlerinin kalitesi hipervolüm göstergesiyle izlenecektir [KAYNAK GEREKLİ]. H4, optimize edilen politikalar ile mevcut uygulamanın f1, f2 ve f3 değerlerinin eşleştirilmiş karşılaştırmasıyla sınanacaktır.

**Senaryo analiz arayüzü.** Sonuçların klinik ekip tarafından incelenebilmesi için, kullanıcının bir senaryo seçerek (olay türü, şiddet, başlangıç saati) dijital ikizin öngördüğü darboğazları ve Pareto çözümlerini görebileceği basit bir arayüz hazırlanacaktır. Arayüzü projenin ana çıktısı olarak değil, bulguları klinik ekibe aktarmanın yardımcı bir aracı olarak görüyoruz. [YAZAR: arayüz biçimi (ör. web tabanlı gösterge paneli)]

## 2.7. Politikaların Masa Başı Tatbikatla Klinik Değerlendirmesi (İP6)

İP5'te belirlenen politikalar, KTÜ Çocuk Acil Kliniği ekibiyle yapılacak masa başı KYO tatbikatlarında sınanacaktır. Tatbikatta karar vericiler aynı senaryoyu iki kez yönetecek: önce kendi alışılmış uygulamalarıyla, ardından dijital ikizin önerdiği politikalar ışığında. Önerilen politikalar ile ekip kararları karşılaştırılacak, politikaların klinik uygulanabilirliği değerlendirilecek ve arayüzün kullanılabilirliği standart bir ölçekle ölçülecektir. [YAZAR: ölçek; KAYNAK GEREKLİ] Bu iş paketini bir yaygınlaştırma faaliyeti olarak değil, model bulgularının klinik gerçeklikle yüzleştirildiği bir doğrulama adımı olarak tasarladık.

## 2.8. Değişkenler

| Tür | Değişken | İlgili İP |
|---|---|---|
| Bağımsız (karar) | Personel sayıları ve görev dağılımı, yatak ve alan sayıları, ters triyaj eşiği, önceliklendirme kuralları | İP5 |
| Bağımsız (senaryo) | KYO türü, yük düzeyi (temel duruma göre artış), başlangıç saati, personel erişilebilirliği, sevk olanağı | İP4 |
| Bağımsız (model) | Triyaj doğruluğu, refakatçi yoğunluğu, personel yorgunluğu | İP4 (H3 ve duyarlılık analizi) |
| Bağımlı | Kritik çocukların müdahaleye erişim süresi (f1) | İP4–İP5 |
| Bağımlı | Ortalama bekleme süresi ve acil serviste kalış süresi (f2) | İP3–İP5 |
| Bağımlı | Personel iş yükü (f3) | İP4–İP5 |
| Bağımlı | Kaynak doluluk oranları, bekleyen hasta sayısı | İP4 (darboğaz analizi) |
| Bağımlı | Kırılma noktası (bir göstergenin kritik eşiği aştığı en düşük yük düzeyi) | İP4 |

## 2.9. İstatistiksel Yöntemler

- **Girdi verileri (İP1):** Tanımlayıcı istatistikler, dağılım uydurma, Kolmogorov-Smirnov ve Anderson-Darling uyum testleri; HBYS kayıtlarında eksik ve tutarsız kayıt analizi [#91].
- **Geçerleme (İP3, H1):** MAPE ve RMSE; Kolmogorov-Smirnov, Welch t veya Mann-Whitney U testleri.
- **Simülasyon çıktıları (İP4–İP5):** Tekrarlar üzerinden ortalamalar ve %95 güven aralıkları; politikaların karşılaştırılmasında ortak rastgele sayılarla eşleştirilmiş karşılaştırmalar [KAYNAK GEREKLİ].
- **Stres testi (İP4, H2–H3):** Her senaryo ve yük düzeyinde göstergelerin kritik eşiği aşma olasılığı; kırılma noktaları için güven aralıkları; KYO türleri ve model sürümleri arasında kırılma noktalarının karşılaştırılması.
- **Duyarlılık (İP4):** Parametrelerin ±%20 değiştirilmesi; ajan tabanlı modeller için önerilen duyarlılık protokolleri [#99, #100].
- **Optimizasyon (İP5, H4):** Hipervolüm göstergesi; optimize edilen ve mevcut politikaların f1, f2 ve f3 değerlerinin eşleştirilmiş karşılaştırması.

## 2.10. Ön Çalışma

Projeye hazırlık olarak 112 hakemli makaleyi kapsayan bir ön literatür taraması yaptık. Tarama; pediatrik afet yaralanmaları, ani yük kapasitesi, acil servis simülasyonu, KYO'da kaynak tahsisi, sağlıkta dijital ikiz, simülasyon girdi modelleme, stres testi ve parametrelendirme için veri dönemi seçimi konularını kapsamaktadır. Yürütücünün daha önce hazırladığı proje taslağında (PEDI-TWIN) kurgulanan model yapısı, bu başvurunun temelini oluşturmuştur. [YAZAR: Kliniğin mevcut verisine ilişkin ön analiz, kat planı veya pilot model varsa burada belirtilmeli.]
