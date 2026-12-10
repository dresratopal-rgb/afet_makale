# 2. Yöntem

<!-- Kurallar: AGENTS.md. Form: 1001-BF-01 (28/01/2025).
TASLAK v3 (10.12.2026): yazarın 2. tur düzeltmeleri (akıcı dil; veri dönemi son üç tam yıl; hipotezler H1–H4; karar destek çerçevesi ikincil).
Atıf: [#N] = literatur-taramasi/index.md (#1–#60), dijital-ikiz.md (#61–#90), parametrelendirme-ve-stres-testi.md (#91–#106), veri-donemi.md (#107–#112); DOI doğrulandı, SJR DOĞRULANACAK.
[KAYNAK GEREKLİ: ...] = genel yöntem bilgisi; taramada Q1/Q2 kaynağı henüz yok, kaynak bulunmadan başvuruya girmez.
[YAZAR] = yazarın kararı. Yazar kararları: AnyLogic yok (ekibin kendi modeli), PAKİ yok, Delphi yok.
Sayısal eşikler (MAPE ≤ %15, ≥30 tekrar, ±%20 duyarlılık, ≥%20/%15 iyileşme) yazarın v3 taslağından alınmıştır. -->

## 2.1. Araştırma Tasarımı

Proje, model temelli ve nicel bir araştırma olarak tasarlanmıştır. Pilot alan olarak KTÜ Tıp Fakültesi Çocuk Acil Kliniği seçilmiştir. Kliniğin hasta akışı, mekânı ve kaynakları hibrit bir simülasyon modeliyle temsil edilecek; bu model gerçek klinik veriyle beslenip doğrulanarak kliniğin **dijital ikizine** dönüştürülecektir. Dijital ikiz, deprem, patlama ve KBRN olayı gibi kitlesel yaralanma olayı (KYO) senaryolarının gerçek hastalar ve personel riske atılmadan sınanabildiği sanal bir deney ortamı olarak kullanılacaktır.

Tasarımda "dijital ikiz" ile "simülasyon modeli" arasındaki ayrım açıkça tanımlanacaktır [#62]. Projenin dijital ikizi; kliniğin gerçek mekân ve kaynak yapısını temsil eden, HBYS verisiyle dönemsel olarak güncellenebilen ve güncel klinik durumdan başlayarak "ne olur?" senaryolarını çalıştırabilen bir model olacaktır. Bu yapı, acil servisler için önerilen dijital ikiz mimarilerindeki "dijital gölge" ve "senkronize ikiz" kullanım biçimleriyle uyumludur [#74]. Projede klinik sistemlere gerçek zamanlı ve otomatik bir veri bağlantısı hedeflenmemektedir; ikiz, kimliksizleştirilmiş verinin dönemsel aktarımıyla güncellenecektir. [YAZAR: güncelleme sıklığı ve HBYS'den veri aktarım yolu]

Araştırma, birbirini izleyen altı iş paketinde (İP) yürütülecektir (Şekil 2.1):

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

Dijital ikizin parametreleri, çocuk acil servisinin **olağan dönemdeki** işleyişinden elde edilecektir. Bu yaklaşımın dayanağı, bir acil servisin ani yük karşısındaki davranışının olağan dönemdeki kapasite sınırları, kaynak kullanım örüntüleri ve hasta yükü tarafından belirlenmesidir. Olağan dönem verisiyle kalibre edilip geçerlenen bir modelde yük kontrollü biçimde artırıldığında, sistemin hangi yük düzeyinde ve hangi kaynaktan başlayarak işlevini yitirdiği gözlenebilir. Gerçek bir hastanenin personel, kaynak ve mekân yapısını temsil eden bütüncül hastane simülasyonlarının farklı KYO türlerini karşılama kapasitesini incelemek için kullanılması [#101] ve hastanelerin ani yük kapasitesini bileşen düzeyinde sayısal olarak belirleyen simülasyon yöntemleri [#102] bu yaklaşımı desteklemektedir.

Çalışma için KTÜ Klinik Araştırmalar Etik Kurulu'ndan onay alınacak ve tüm veriler kimliksizleştirilerek işlenecektir. [YAZAR: etik kurul başvuru durumu] Parametrelendirme, birbirini tamamlayan üç veri kaynağının birlikte kullanıldığı bir veri üçlemesi tasarımıyla yapılacaktır:

| Veri kaynağı | Ölçtüğü boyut | Elde edilecek parametreler |
|---|---|---|
| **HBYS kayıtları** (pandemi sonrası son üç tam yıl [YAZAR: yıllar ve yaklaşık başvuru sayısı]) | Talep ve hasta akışı | Saatlik ve günlük geliş oranları ile mevsimsellik; yaş grubu (bebek, çocuk, ergen), triyaj kategorisi ve tanı grubu dağılımı; tetkik, konsültasyon ve yatış olasılıkları; acil serviste kalış süresi; servise, çocuk yoğun bakıma ve ameliyathaneye geçiş oranları |
| **Zaman-hareket analizi** (doğrudan gözlem) | Süreç süreleri ve personel iş yükü | Triyaj, resüsitasyon, muayene ve işlem süreleri; hekim ve hemşirelerin zamanlarını etkinliklere göre dağılımı ve iş kesintileri; hasta, refakatçi ve personelin alan içindeki hareketleri |
| **Kamera tabanlı yoğunluk ölçümü** (kimliksizleştirilmiş görüntü) | Mekân kullanımı ve kalabalık | Bekleme ve tedavi alanlarında saatlik kişi sayısı ve yoğunluk; refakatçi sayısı; alan doluluğu |

**Veri döneminin seçimi.** HBYS kayıtları için pandemi sonrası son üç tam yıl kullanılacaktır. Bu seçimin üç gerekçesi vardır. Birincisi, COVID-19 pandemisi döneminde çocuk acil servislerine başvurular belirgin biçimde azalmış [#107, #108], hasta karışımı ve aciliyet düzeyi değişmiş [#108] ve solunum yolu hastalıklarının mevsimsel örüntüsü bozulmuştur [#109]. Kısıtlamaların kaldırılmasının ardından da 2022 yılının ortasına kadar olağan dışı solunum yolu enfeksiyonu artışları gözlenmiştir [#110]. Bu nedenle 2020–2022 dönemini içeren bir veri serisi, kliniğin olağan dönem profilini yansıtmayacaktır. İkincisi, çocuk acil başvurularındaki mevsimsellik, her mevsimin birden fazla kez gözlenmesini gerektirmektedir. Üçüncüsü, geçerlemenin kalibrasyonda kullanılmayan bağımsız bir veriyle yapılabilmesi için ayrı bir dönem ayrılması gerekmektedir. Buna göre ilk iki yılın verisi parametre kestirimi ve kalibrasyon için, son yılın verisi ise yalnızca geçerleme için kullanılacaktır. Türkiye'deki bir çocuk acil servisinde yürütülen bir çalışmada da modellerin pandemi gibi olayların yol açtığı veri kaymasına karşı dönemsel olarak güncellenmesi önerilmiştir [#111]; bu öneri dijital ikizin dönemsel güncelleme ilkesiyle örtüşmektedir.

**HBYS kayıtları.** Elektronik sağlık kayıtları, acil servis simülasyonlarının en yaygın girdi kaynağıdır; ancak eksik ya da tutarsız kayıtlar ve hatalı zaman damgaları gibi veri kalitesi sorunları içerebilir. Bu nedenle kayıtlar, acil servis simülasyonları için önerilen veri kalitesi çerçevesine göre sistematik olarak değerlendirilecektir [#91]. Saatlik geliş örüntüleri, acil servis gelişlerinin saatlik olasılıksal tahmini için önerilen yöntemlerle modellenecektir [#94].

**Zaman-hareket analizi.** HBYS'de yer almayan süreç süreleri ve personel iş yükü, standart bir etkinlik sınıflamasıyla yapılan doğrudan gözlemle ölçülecektir. Bu yöntem, acil servis hekim ve hemşirelerinin zamanlarını nasıl dağıttığını ve iş kesintilerini ölçmek için başarıyla uygulanmıştır [#95]. Gözlemler, farklı vardiyaları ve haftanın farklı günlerini kapsayacak biçimde planlanacaktır. [YAZAR: gözlem süresi ve örneklem] Personelin uzun ve kesintili çalışma sırasındaki performans değişimi, modelde bir yorgunluk işleviyle temsil edilecektir. Acil hekimlerinde iş kesintisi, çoklu görev ve uykusuzluğun görev hatalarıyla ilişkili bulunması [#96] bu işlevin gerekçesini oluşturmaktadır. İşlevin biçimi ve katsayıları zaman-hareket verisinden kestirilecektir.

**Kamera tabanlı yoğunluk ölçümü.** Mekânın kalabalık altındaki kullanımı ve refakatçi yoğunluğu, kimliksizleştirilmiş kamera görüntülerinden derin öğrenme tabanlı kişi sayımı ve kalabalık analizi yöntemleriyle ölçülecektir [#97, #98]. Görüntüler kişi tanımlamaya izin vermeyecek biçimde işlenecek ve yalnızca sayım ve yoğunluk verisi saklanacaktır. [YAZAR: kullanılacak kamera altyapısı ve KVKK/etik kurul izni] Ölçülen yoğunluk, modeldeki alan kapasitesi kısıtlarını ve refakatçi ajanlarının parametrelerini belirleyecektir. Mekân yerleşiminin süreç verimine etkisinin dijital ikizde temsil edilmesi, son dönem çalışmalarda önerilen bir yaklaşımdır [#79].

**Girdi modelleme ve belirsizlik.** Süre ve geliş verilerine olasılık dağılımları uydurulacak ve uyum Kolmogorov-Smirnov ve Anderson-Darling testleriyle sınanacaktır. Gerçek girdi dağılımının bilinmemesinden kaynaklanan girdi belirsizliği göz ardı edildiğinde simülasyon çıktıları yanıltıcı olabilmektedir [#92]. Bu nedenle parametreler tek bir nokta değeri yerine güven aralıklarıyla modele aktarılacak ve bu belirsizlik sonuçlara yansıtılacaktır. Doğrudan ölçülemeyen parametreler ise simülasyon çıktısı ile gerçek veri arasındaki farkı en aza indiren bir kalibrasyon yöntemiyle kestirilecektir [#93].

İP1'in ara çıktıları, her parametrenin değerini, dağılımını, belirsizlik aralığını ve veri kaynağını gösteren **parametre tablosu** ile kliniğin olağan dönem **temel kapasite profilidir**. Kapasite profili, her kaynağın ortalama ve tepe kullanım oranlarını ve saatlik hasta yükünü içerecektir.

**KYO senaryo profilleri.** Olağan dönem parametreleri, İP4'te KYO senaryolarının uygulanacağı temel durumu oluşturacaktır. Olay türüne özgü hasta karışımı ve geliş örüntüsü ise literatürden alınacaktır. Deprem senaryosu için 2023 depremlerine ait pediatrik veriler kullanılacaktır: başvuruların zamana göre dağılımı [#3, #12, #13], yaralanma türleri ve yaş dağılımı [#2, #7, #8], ezilme sendromu ve böbrek replasman tedavisi gereksinimi [#4, #6] ile yatış ve cerrahi oranları [#1, #3, #8]. KYO türlerine göre hasta kategorileri ve geliş örüntüleri için bütüncül hastane simülasyonu çalışmasından [#101] yararlanılacaktır. Patlama ve KBRN senaryoları için [KAYNAK GEREKLİ: Q1/Q2 pediatrik patlama ve KBRN KYO verisi taranacak].

## 2.3. Dijital İkizin Geliştirilmesi (İP2)

Sağlıkta simülasyon çalışmalarının yaklaşık üçte biri hibrit modeller kullanmaktadır [#30]. Acil serviste DES ile ABS'nin birlikte kullanımı kaynak çizelgelemesi [#44] ve hastane kapasitesi [#45] için uygulanmıştır. Yoğun bakım için geliştirilen bir dijital ikizde de süreçler ayrık olaylar, hasta ve klinisyenler ise ajanlar olarak modellenmiştir [#75]. Ajanlarla dijital ikizlerin sağlıkta bütünleştirilmesi de ayrıca tartışılmıştır [#73]. Bu projede iki yaklaşım aşağıdaki biçimde birleştirilecektir.

**Kesikli olay simülasyonu (DES) bileşeni.** DES bileşeni hasta akışını ve kaynak kuyruklarını temsil edecektir. Akış; geliş, triyaj, resüsitasyon veya muayene, tetkik ve görüntüleme, konsültasyon, ileri girişim (ameliyathane), yatış (servis veya çocuk yoğun bakım) ve taburculuk ya da sevk aşamalarından oluşacaktır. KYO gelişleri, olay anından itibaren zamana göre değişen oranlı bir süreçle üretilecektir [KAYNAK GEREKLİ].

**Ajan tabanlı simülasyon (ABS) bileşeni.** ABS bileşeni, akışı etkileyen aktörlerin davranışını temsil edecektir:
- *Hasta ajanları* yaş grubu (bebek, çocuk, ergen), yaralanma türü, klinik ağırlık ve triyaj kategorisiyle tanımlanacaktır [#7, #8].
- *Refakatçi ajanları* hastaya eşlik eden ebeveynin alan kullanımını ve akış üzerindeki etkisini temsil edecektir. [YAZAR: refakatçi davranış kuralları hangi veriye dayanacak? Kaynak yoksa zaman-hareket gözlemine dayandırılmalı.]
- *Personel ajanları* hekim ve hemşirelerin görev atamasını ve iş yükünü temsil edecek; uzun ve kesintili çalışmada işlem süresinin uzaması yorgunluk işleviyle modellenecektir (Bölüm 2.2, [#96]).
- *Triyaj davranışı*, çocuklarda KYO triyaj sistemlerinin bildirilen doğruluk ve aşırı ya da eksik triyaj oranlarına göre modellenecektir [#20, #28, #29]. Aşırı triyajın kritik kaynaklar üzerindeki etkisi de modele yansıtılacaktır [#26, #38].

**Yazılım.** Model, ticari bir simülasyon paketi yerine proje ekibindeki endüstri mühendislerince geliştirilecektir. [YAZAR: sistemin adı ve programlama altyapısı] Bu tercih, modelin kurumun veri yapısına bağlanmasını, mekân modelinin kliniğe özgü olarak kurulmasını ve optimizasyon modülüyle doğrudan bütünleştirilmesini sağlayacak; ayrıca ticari lisans maliyeti doğmayacaktır.

**Kaynaklar.** Modelde triyaj alanı, resüsitasyon ve gözlem yatakları, muayene odaları, çocuk acil hekimi ve hemşiresi, ameliyathane ve çocuk yoğun bakım yatakları kaynak olarak yer alacaktır. Bu kaynaklar, KYO'larda pediatrik bakımda darboğaz olarak bildirilen kaynaklar dikkate alınarak seçilmiştir [#4, #6, #11, #26].

## 2.4. Doğrulama, Kalibrasyon ve Geçerleme (İP3)

Sağlık dijital ikizi çalışmalarında doğrulama ve uygulama aşamalarının yetersiz kaldığı bilindiğinden [#67], bu aşama ayrı bir iş paketi olarak planlanmıştır.

- **Doğrulama (verification):** Kodun kavramsal modele uygunluğu; adım adım izleme, uç değer testleri ve animasyon üzerinden yapılacak gözden geçirmelerle sınanacaktır [KAYNAK GEREKLİ].
- **Kalibrasyon:** Parametreler, gözlenen ve modellenen değerler arasındaki farkı en aza indiren simülasyon tabanlı bir optimizasyonla ayarlanacaktır [#93]. Kalibrasyonda yalnızca veri döneminin ilk iki yılı kullanılacaktır.
- **Geçerleme (validation):** Model, kalibrasyonda kullanılmayan son yılın verisiyle karşılaştırılacaktır. Saatlik başvuru sayısı, bekleme süresi, acil serviste kalış süresi ve yatış oranı için ortalama mutlak yüzde hata (MAPE) ve kök ortalama kare hata (RMSE) hesaplanacak ve **MAPE ≤ %15** kabul ölçütü olarak kullanılacaktır (H1). Gözlenen ve modellenen dağılımlar Kolmogorov-Smirnov testiyle, ortalamalar ise Welch t veya Mann-Whitney U testiyle karşılaştırılacaktır [KAYNAK GEREKLİ]. Bu aşamada acil servis simülasyonlarının gerçek veriyle geçerlenmesine ilişkin örnek yaklaşımlar dikkate alınacaktır [#32].
- **Yüz geçerliliği:** Proje ekibindeki çocuk acil ve acil tıp uzmanları modelin davranışını ve animasyonunu değerlendirecektir.

## 2.5. Stres Testi: KYO Senaryolarında Kırılma Noktalarının Belirlenmesi (İP4)

Geçerlenmiş dijital ikiz, olağan dönem temel durumundan başlayarak kontrollü biçimde artırılan pediatrik hasta yüküyle **stres testine** tabi tutulacaktır. Stres testi, sistemin işlevini sürdürmekte zorlanacağı varsayımsal senaryolar üzerinden kapasitenin sınandığı bir yaklaşımdır. Bu yaklaşım, sağlık sistemlerinde veri temelli ajan tabanlı modellerle sistemin bakım sunamaz hâle geldiği eşikleri ve darboğazları belirlemek için kullanılmıştır [#103]. Hastane dayanıklılığını mekân, malzeme, personel, sistem, strateji ve hizmet bileşenlerinin etkileşimi olarak tanımlayan kavramsal çerçeve [#104] ise modeldeki kaynak sınıflamasına temel oluşturacaktır.

**Yük artırımı.** Her KYO türü için pediatrik geliş hızı, temel durumun katları olarak (ör. 1×, 1,5×, 2×, … [YAZAR: üst sınır]) kademeli biçimde artırılacaktır. Hasta karışımı da olay türüne özgü profile göre değiştirilecektir; örneğin deprem senaryosunda ezilme yaralanmaları ve diyaliz gereksinimi bu profile eklenecektir [#4, #6]. Senaryolar aşağıdaki faktörlerle tanımlanacaktır:

| Faktör | Düzeyler |
|---|---|
| KYO türü | Deprem, patlama, KBRN olayı |
| Yük düzeyi | Temel duruma göre kademeli artış; düşük, orta ve yüksek şiddet bantları [YAZAR: sayısal tanım] |
| Ek koşullar | Olayın başladığı saat (gündüz veya gece vardiyası), personelin bir bölümünün hastaneye ulaşamaması, sevk olanağı |

**Kırılma noktasının tanımı.** Her senaryoda önceden tanımlanan performans göstergelerinin [#106] kritik eşiği aştığı en düşük yük düzeyi, o kaynak ve senaryo için kırılma noktası olarak kabul edilecektir. Kullanılacak göstergeler; kritik (kırmızı) çocukların müdahaleye erişim süresi, kaynak doluluk oranları, bekleyen hasta sayısı ve personel iş yüküdür. [YAZAR: her gösterge için kritik eşik değerleri; klinik ekip tarafından belirlenecek] Bu tanımla her senaryoda üç soru yanıtlanacaktır: Hangi kaynak ilk önce tükeniyor, darboğazlar hangi sırayla beliriyor ve sistem hangi yük düzeyinde işlevini yitiriyor? Hastanelerin ani yük kapasitesini, kapasiteyi sınırlayan etmenler üzerinden belirleyen simülasyon çalışmaları [#102] bu çözümleme için yöntemsel bir örnek oluşturmaktadır.

**H2 ve H3'ün sınanması.** H2 için ilk tükenen kaynak ve kırılma noktasındaki yük düzeyi, KYO türleri arasında karşılaştırılacaktır. H3 için aynı senaryolar, triyaj doğruluğu, refakatçi yoğunluğu ve personel yorgunluğunun etkisinin kapatıldığı bir model sürümüyle de çalıştırılacak ve iki sürümdeki kırılma noktaları karşılaştırılacaktır.

**Tekrar ve duyarlılık.** Her senaryo-yük bileşimi en az 30 bağımsız tekrarla çalıştırılacak; tekrar sayısı gerektiğinde güven aralığının yarı genişliğine göre artırılacaktır. Kırılma noktalarının girdi belirsizliğine [#92] ne kadar duyarlı olduğu, ajan tabanlı modeller için önerilen protokollere [#99, #100] göre parametrelerin ±%20 değiştirildiği bir duyarlılık analiziyle sınanacaktır.

İP4'ün temel çıktısı, her KYO türü için kırılma noktalarını ve darboğaz sırasını gösteren **kapasite-dayanıklılık haritasıdır** (AS2, AS3).

## 2.6. Kırılma Noktalarını İyileştiren Politikaların Çok Amaçlı Optimizasyonla Belirlenmesi (İP5)

İP4'te belirlenen kırılma noktaları, İP5'te iyileştirilmesi hedeflenen sorunları tanımlayacaktır. Bu aşamada dijital ikiz bir optimizasyon algoritmasına bağlanacak ve kırılma noktalarını daha yüksek yük düzeylerine taşıyan kaynak kullanım politikaları aranacaktır.

**Karar değişkenleri:** Zaman dilimlerine göre hekim ve hemşire sayıları ile görev dağılımı, resüsitasyon ve gözlem yatağı sayıları, ek alan açılması, ters triyajın (erken taburculuk) başlatılma eşiği [#18, #23] ve çocuk yoğun bakım ile ameliyathane için önceliklendirme kuralları.

**Amaç fonksiyonları:**
- **f1:** Kritik (kırmızı) çocukların müdahaleye erişim süresini en aza indirmek [#38].
- **f2:** Tüm çocukların ortalama bekleme süresini en aza indirmek [#47].
- **f3:** Personel iş yükünü (kişi başına kesintisiz çalışma süresi veya kullanım oranı) en aza indirmek.

[YAZAR: v3'teki "mortalite riski" ve "alan kullanımı" amaçları eklenecek mi?]

**Kısıtlar:** Toplam personel ve yatak üst sınırları, klinik olarak zorunlu en düşük personel düzeyleri, mekân kapasitesi ve pediatrik kitlesel kritik bakım önerilerindeki kapasite artırma sınırları [#16, #17].

**Çözüm yöntemi:** Amaç fonksiyonlarının değerleri ancak dijital ikizin çalıştırılmasıyla hesaplanabildiğinden, simülasyon tabanlı optimizasyon kullanılacaktır. Acil serviste ve afet ortamında çok amaçlı simülasyon-optimizasyon uygulamaları bu yaklaşımı desteklemektedir [#47, #60]. Arama algoritması olarak NSGA-II kullanılacaktır [#89]. Hesaplama yükünün yüksek olması durumunda vekil model (metamodel) kullanımı değerlendirilecektir [#49]. Pareto çözümlerinin kalitesi hipervolüm göstergesiyle izlenecektir [KAYNAK GEREKLİ]. H4, optimize edilen politikalar ile mevcut uygulamanın f1, f2 ve f3 değerlerinin eşleştirilmiş karşılaştırmasıyla sınanacaktır.

**Senaryo analiz arayüzü.** Sonuçların klinik ekip tarafından incelenebilmesi için, kullanıcının bir senaryo seçerek (olay türü, şiddet, başlangıç saati) dijital ikizin öngördüğü darboğazları ve Pareto çözümlerini görebileceği basit bir arayüz hazırlanacaktır. Bu arayüz projenin ana çıktısı değil, bulguların aktarılmasına yarayan yardımcı bir araçtır. [YAZAR: arayüz biçimi (ör. web tabanlı gösterge paneli)]

## 2.7. Politikaların Masa Başı Tatbikatla Klinik Değerlendirmesi (İP6)

İP5'te belirlenen politikalar, KTÜ Çocuk Acil Kliniği ekibiyle yapılacak masa başı KYO tatbikatlarında sınanacaktır. Tatbikatta karar vericiler aynı senaryoyu önce kendi uygulamalarıyla, ardından dijital ikizin önerdiği politikalar ışığında yönetecektir. Önerilen politikalar ile ekip kararları karşılaştırılacak, politikaların klinik uygulanabilirliği değerlendirilecek ve arayüzün kullanılabilirliği standart bir ölçekle ölçülecektir. [YAZAR: ölçek; KAYNAK GEREKLİ] Bu iş paketi bir yaygınlaştırma faaliyeti değil, model bulgularının klinik ortamda doğrulanmasıdır.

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

Proje için 112 hakemli makaleyi kapsayan bir ön literatür taraması yapılmıştır. Tarama; pediatrik afet yaralanmaları, ani yük kapasitesi, acil servis simülasyonu, KYO'da kaynak tahsisi, sağlıkta dijital ikiz, simülasyon girdi modelleme, stres testi ve parametrelendirme için veri dönemi seçimi konularını kapsamaktadır. Yürütücünün daha önce hazırladığı proje taslağında (PEDI-TWIN) kurgulanan model yapısı, bu başvurunun temelini oluşturmuştur. [YAZAR: Kliniğin mevcut verisine ilişkin ön analiz, kat planı veya pilot model varsa burada belirtilmeli.]
