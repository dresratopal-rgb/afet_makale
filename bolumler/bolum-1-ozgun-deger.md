# 1. Özgün Değer

<!-- Kurallar: AGENTS.md. Form: 1001-BF-01 (28/01/2025).
TASLAK v3 (10.12.2026): yazarın 2. tur düzeltmeleri (akıcı dil, TÜBİTAK tarzı özgün değer, güçlendirilmiş araştırma soruları ve hipotezler).
Atıf: [#N] = literatur-taramasi/index.md (#1–#60), dijital-ikiz.md (#61–#90), parametrelendirme-ve-stres-testi.md (#91–#106), veri-donemi.md (#107–#112).
Tüm DOI'ler Crossref ile doğrulandı; SCImago çeyreklikleri HENÜZ DOĞRULANMADI. Q1/Q2 olmadığı anlaşılan kaynak metinden çıkarılacak.
Ajan notu: kaynaklı cümleler makalelerin özetlerinden doğrulanmıştır; başvuru öncesinde tam metinlerden de kontrol edilmelidir.
Yazar kararları (10.12.2026): PAKİ ve Delphi yok; proje bir karar destek sistemi olarak çerçevelenmez.
[YAZAR] = yazarın doldurması/karar vermesi gereken yer. -->

## 1.1. Konunun Önemi ve Projenin Özgün Değeri

### Konunun kapsamı ve önemi

Deprem, patlama, kimyasal-biyolojik-radyolojik-nükleer (KBRN) olay ya da büyük bir trafik kazası gibi farklı nedenlerle ortaya çıkan kitlesel yaralanma olaylarının (KYO) ortak özelliği, hastanenin olağan kapasitesini kısa sürede aşan sayıda yaralının acil servise ulaşmasıdır. Sağlık sistemlerinin bu ani yüke (surge) karşı hazırlık kapasitesi uzun süredir tartışılmasına karşın, bu kapasiteyi tanımlayan kavramlar ve ölçütler henüz standart hâle gelmemiştir [#90]. Çoklu yaralı olaylarında hastanenin gerçekte kaç yaralıyı kabul edebileceği büyük ölçüde toplanabilen travma ekibi sayısına bağlıdır ve bu olaylarda aşırı triyaj sık görülmektedir [#26].

Çocuklar, KYO'larda yetişkinlerden ayrı bir planlama gerektiren bir gruptur. Pediatrik kitlesel kritik bakım üzerine çalışan uluslararası görev gücü, yetişkinler için önerilen kapasite artırma yaklaşımının çocuklara nasıl uyarlanacağını ve kıt kaynakların çocuklar arasında nasıl paylaştırılacağını ayrı başlıklar olarak ele almıştır [#16, #17]. Yetişkinler için geliştirilen triyaj yöntemleri de çocuklarda aynı doğrulukla çalışmamaktadır. Japonya'da bir çocuk hastanesinde yapılan tatbikatta START yönteminin beş yaşından büyük çocuklarda uygun olduğu, daha küçük çocuklarda ise yüksek oranda aşırı triyaja yol açtığı gösterilmiştir [#20]. Çocuklarda kullanılan dört farklı KYO triyaj sisteminin doğruluğu karşılaştırılmış [#29] ve mevcut triyaj algoritmalarının güçlü bir kanıt temeline dayanmadığı vurgulanmıştır [#27]. ABD'de 5.017 acil servisi kapsayan ulusal bir değerlendirme ise acil servislerin çocuk hastalara hazırlık düzeyinin ayrıca ölçülmesi gereken bir konu olduğunu ortaya koymuştur [#22].

Konu Türkiye için de günceldir. 6 Şubat 2023 Kahramanmaraş depremlerinden sonra Adana Şehir Hastanesi'ne ilk ayda 1.246 çocuk başvurmuştur. Ortopediye yatırılan 560 çocuğun yatışlarının %42'si ilk 24 saatte, %58'i ise ilk üç günde gerçekleşmiştir [#3]. Başka bir merkezde çocuk acil servisine yönlendirilen 2.158 çocuktan 356'sı hastaneye yatırılmış [#8], çocuk acil servisine başvuran 310 çocuğun %31'inde ezilme sendromu saptanmıştır [#4]. Deprem bölgesinin dışında kalan çocuk acil servisleri de sevk edilen çocuklarla önemli bir ek yük üstlenmiştir [#5]. Bu bulgular, KYO'da çocuk acil servisinin kapasitesinin yalnızca yatak sayısıyla açıklanamayacağını; personel, triyaj doğruluğu, ameliyathane, diyaliz ve çocuk yoğun bakımı gibi birbirine bağlı kaynakların zaman içindeki etkileşimiyle belirlendiğini göstermektedir [#4, #6, #11].

### Literatürün eleştirel değerlendirmesi

**Pediatrik ani yük kapasitesi.** Çocuk hastanelerinde ters triyaj ve hızlı taburculuk protokolleriyle kaç yatak açılabileceği ölçülmüş [#18, #23], eyalet ölçeğinde çocuklara yönelik ani yük olanakları değerlendirilmiştir [#19]. Ne var ki bu çalışmaların önemli bir kısmı tatbikat, envanter ya da kavramsal öneri niteliğindedir [#19, #21, #22]. Oysa kapasitenin belirsiz ve zamanla değişen bir hasta akışı altında nasıl davrandığını öngören, farklı politikaları yan yana koyup karşılaştırmaya imkân veren modeller hâlâ azdır.

**Acil servis simülasyonu.** Sağlıkta kesikli olay simülasyonu (DES) üzerine yayımlanmış 231 makaleyi inceleyen kapsamlı bir derleme, en sık uygulama alanının acil servisler olduğunu ve çalışmaların yaklaşık üçte birinde hibrit model kullanıldığını göstermiştir [#30]. Acil servislerde DES ile ajan tabanlı simülasyonun (ABS) optimizasyonla birlikte kullanıldığı 62 çalışmayı inceleyen başka bir derleme de bu alanı gelecekteki araştırma gündeminin öncelikleri arasında saymaktadır [#36]. Çocuk acil servislerine yönelik DES çalışmaları ise olağan günlük işleyişi, personel düzeyini ve hasta akışını ele almaktadır [#31, #34, #35]. KYO'yu konu alan simülasyon çalışmaları aşırı triyaj ile mortalite arasındaki ilişkiyi [#38], yanık kaynaklı KYO'larda ortaya çıkan darboğazları [#40] ve depremde acil servisin dayanıklılığını [#37, #42, #54] incelemiştir. Bu çalışmaların hiçbiri çocuklara özgü hasta ve kaynak yapısını modele katmamıştır.

**Sağlıkta dijital ikiz.** Dijital ikiz, fiziksel bir sistem ile onun sanal karşılığı arasında dinamik ve çift yönlü bir bağ kuran; böylece sistemin davranışını izlemeye, öngörmeye ve "ne olur?" sorularını güvenle sınamaya imkân veren bir yaklaşımdır [#61, #66]. Bu nedenle bir dijital ikizi sıradan bir simülasyon modelinden ayıran özelliklerin açıkça tanımlanması gerektiği vurgulanmaktadır [#62]. Sağlık sistemlerindeki dijital ikiz araştırmalarını inceleyen ilk sistematik derleme, çalışmaların büyük bölümünün kavramsal düzeyde kaldığını, gerçek sistemle bütünleştirme, doğrulama ve uygulama çalışmalarının ise henüz çok az olduğunu ortaya koymuştur. Aynı derleme, birçok çalışmanın kendisini yanlış biçimde "dijital ikiz" olarak tanımladığını da göstermiştir [#67]. Kapsam derlemeleri ve meta-derlemeler de alanın erken bir aşamada olduğunu doğrulamaktadır [#64, #68]. Acil servis için ajan tabanlı bir dijital ikiz mimarisi önerilmiş [#74], yoğun bakımda hasta ve klinisyenleri ajan, bakım süreçlerini ise ayrık olay olarak modelleyen hibrit bir dijital ikiz geliştirilmiştir [#75]. Acil serviste dijital ikizin karar katmanında dinamik kaynak çizelgeleme [#76] ve DES tabanlı yoğun bakım iş akışı dijital ikizi [#77] de literatürdeki diğer örneklerdir. Acil çağrı merkezleri için geliştirilen simülasyon tabanlı bir dijital ikiz, farklı örgütlenme senaryolarının hizmet kalitesine etkisini ölçmüştür [#86]. Buna karşın afet yönetiminde dijital ikizin potansiyelinin henüz yeterince tanınmadığı [#84] ve KYO yönetiminde bilgi teknolojilerinin etkinliğine ilişkin deneysel kanıtın sınırlı kaldığı bildirilmektedir [#85].

**Kaynak tahsisi ve çok amaçlı optimizasyon.** Acil serviste ortalama kalış süresini ve kaynak israfının maliyetini birlikte en aza indiren çok amaçlı simülasyon-optimizasyon modelleri [#47] ile KYO'da ambulans sevkini, hastaların hastanelere atanmasını ve tedavi sırasını birlikte ele alan modeller [#51] geliştirilmiştir. Ancak bu modeller genellikle yaş ayrımı yapılmayan bir yaralı topluluğunu varsaymaktadır.

**Değerlendirme.** Bu tablo bir araya getirildiğinde literatürün birbirinden kopuk üç kol hâlinde ilerlediği görülmektedir. Birinci kol, çocukların KYO'daki özel gereksinimlerini ortaya koymakta, fakat bunları nicel bir kapasite modeline dönüştürmemektedir. İkinci kol, acil servisleri simülasyonla başarıyla modellemekte, fakat çocuk acil servisini ya yalnızca olağan günlerde ele almakta ya da KYO'yu çocuklara özgü yapıyı dikkate almadan incelemektedir. Üçüncü kol ise sağlıkta dijital ikizi tanımlamakta, fakat büyük ölçüde kavramsal düzeyde kalmaktadır. Bu proje, üç kolu ilk kez tek bir araştırma tasarımında buluşturmayı hedeflemektedir.

### Projenin özgün değeri

Proje kapsamında yapılan literatür taramasında, **bir çocuk acil servisinin gerçek veriyle doğrulanmış dijital ikizini kuran ve bu ikiz üzerinde farklı KYO türlerinde kapasitenin kırılma noktalarını belirleyen** bir çalışmaya rastlanmamıştır. (Bu tespit sistematik bir derlemenin değil, yapılan taramanın sonucudur ve başvuru öncesinde güncellenecektir.) Projenin özgün değeri, literatürdeki bu boşluğu kavramsal, kuramsal ve yöntemsel olmak üzere üç düzeyde doldurmasından kaynaklanmaktadır.

**1. Kavramsal katkı: Çocuk acil servis kapasitesinin yeniden tanımlanması.** Hastane afet planlarında kapasite çoğu zaman tek bir sayıyla, yatak sayısıyla ifade edilir. Bu proje ise çocuk acil servisinin KYO kapasitesini; farklı yaş gruplarındaki hastalar (bebek, çocuk, ergen), refakatçiler ve sağlık personeli gibi etkileşim içindeki aktörlerin yatak, ekip, ameliyathane ve çocuk yoğun bakımı gibi kaynaklar üzerindeki zamana bağlı etkileşimi olarak tanımlamaktadır. Bu tanım, hastane dayanıklılığını mekân, malzeme, personel, sistem, strateji ve hizmet bileşenlerinin etkileşimi olarak ele alan çerçeveyle [#104] uyumludur ve onu çocuklara özgü biçimde somutlaştırmaktadır. Bu bakışla kapasite durağan bir sayı olmaktan çıkar; "hangi yük düzeyinde ve hangi kaynaktan başlayarak tükeniyor?" sorusuyla ölçülebilen bir büyüklüğe dönüşür.

**2. Kuramsal katkı: Olağan dönemden kriz dönemine geçişte kırılma noktası yaklaşımı.** Proje, bir acil servisin kriz anındaki davranışının olağan dönemdeki kapasite sınırları, kaynak kullanım örüntüleri ve hasta yükü tarafından belirlendiği varsayımına dayanmaktadır. Başka bir deyişle, olağan günlerin verisiyle kurulan bir ikizde yük adım adım artırıldığında sistemin hangi eşikte çözüldüğü izlenebilir. Sağlık sistemlerinde veri temelli modellerle bakımın sürdürülemez hâle geldiği eşiği belirleyen stres testi yaklaşımı ulusal ölçekte uygulanmıştır [#103]. Bu proje aynı yaklaşımı tek bir çocuk acil servisinin iç işleyişine ve farklı KYO türlerine uyarlamaktadır. Ortaya çıkacak "kapasite-dayanıklılık haritası", her kaynak için bir kırılma noktası ve darboğazların ortaya çıkış sırasını tanımlayarak pediatrik afet hazırlığını sayısal bir zemine taşıyacaktır.

**3. Yöntemsel katkı: Gerçek veriyle doğrulanmış hibrit dijital ikiz.** Sağlık dijital ikizi literatürünün en belirgin eksikliği, gerçek veriyle bütünleştirilmiş ve doğrulanmış uygulamaların azlığıdır [#67]. Bu proje, hasta akışını ve kaynak kuyruklarını DES ile, hasta, refakatçi ve personel davranışını ABS ile temsil eden hibrit bir modeli üç tamamlayıcı veri kaynağıyla beslemektedir: hastane bilgi yönetim sistemi (HBYS) kayıtları, zaman-hareket analizi ve kimliksizleştirilmiş kamera görüntülerinden elde edilen mekân yoğunluğu. Model ile dijital ikiz arasındaki ayrım [#62] açıkça tanımlanacak, ikiz kalibrasyonda kullanılmayan bağımsız bir veri dönemiyle geçerlenecek ve dönemsel olarak güncellenebilecektir. Modele refakatçi yoğunluğu ve personel yorgunluğu da eklenecektir. Çocuk acil servislerinde gündelik gerçekliğin parçası olan bu iki unsur, simülasyon çalışmalarında çoğunlukla göz ardı edilmektedir. Model ticari bir paket yerine proje ekibindeki endüstri mühendislerince geliştirilecektir. Bu tercih, ikizin kurumun veri yapısına ve mekânına tam olarak uyarlanmasını ve optimizasyon modülüyle doğrudan bütünleşmesini sağlayacaktır. [YAZAR: sistemin adı ve teknik altyapısı]

**Uygulamaya yansıması.** Projenin bulguları hastane afet planlamasına kolayca aktarılabilecek niteliktedir. Kırılma noktaları belirlendikten sonra dijital ikiz çok amaçlı optimizasyona bağlanacak ve bu noktaları daha yüksek yük düzeylerine taşıyan kaynak kullanım politikaları aranacaktır. Karar vericilere tek bir "en iyi" çözüm yerine, kritik müdahale süresi, bekleme süresi ve personel iş yükü arasındaki ödünleşimi gösteren çözüm kümeleri (Pareto cephesi) sunulacaktır. Deprem bu projede çalışmanın konusu değil, test senaryolarından biridir; 2023 depremlerine ait pediatrik klinik veriler [#3–#8, #12] deprem senaryosunun gerçekçi biçimde tanımlanmasına ulusal bir temel sağlamaktadır.

**Literatürdeki çalışmalarla karşılaştırma**

| Özellik | Pediatrik ani yük çalışmaları [#18, #19, #23] | Acil servis ve KYO simülasyonları [#37, #38, #54] | Sağlık dijital ikizi çalışmaları [#74–#77] | Bu proje |
|---|---|---|---|---|
| Çocuklara özgü hasta ve kaynak yapısı | Var | Yok | Yok | Var |
| Zamana bağlı nicel kapasite modeli | Sınırlı | Var | Var | Var |
| Gerçek veriyle kalibrasyon ve bağımsız geçerleme | Uygulanmaz | Kısmen | Az sayıda | Var |
| Farklı KYO türlerinde kırılma noktası analizi | Yok | Yok | Yok | Var |
| Refakatçi ve personel yorgunluğunun modellenmesi | Yok | Yok | Yok | Var |
| Çok amaçlı politika optimizasyonu | Yok | Kısmen | Kısmen | Var |

<!-- Ajan notu: Tablodaki değerlendirmeler atıf yapılan çalışmaların özetlerine dayanmaktadır; tam metinlerden kontrol edilmelidir. -->

## 1.2. Araştırma Sorusu ve/veya Hipotezi

Projenin temel araştırma sorusu şudur: **Olağan dönem verisiyle kalibre edilen bir dijital ikiz, bir çocuk acil servisinin farklı kitlesel yaralanma olaylarındaki kapasite sınırlarını ve kırılma noktalarını güvenilir biçimde belirleyebilir mi ve bu kırılma noktaları hangi kaynak kullanım politikalarıyla daha yüksek yük düzeylerine taşınabilir?**

Bu temel soru dört alt soruyla ele alınacaktır:

- **AS1:** Olağan dönem verisiyle kalibre edilen dijital ikiz, kliniğin gerçek performansını (başvuru sayısı, bekleme süresi, acil serviste kalış süresi, yatış oranı) ne ölçüde doğru yeniden üretmektedir?
- **AS2:** Pediatrik hasta yükü deprem, patlama ve KBRN olayı senaryolarında kademeli olarak artırıldığında, hangi kaynaklar (triyaj alanı, yatak, hekim ve hemşire, resüsitasyon odası, ameliyathane, çocuk yoğun bakımı) hangi yük düzeyinde ve hangi sırayla kırılma noktasına ulaşmaktadır?
- **AS3:** Triyaj doğruluğu, refakatçi yoğunluğu ve personel yorgunluğu, kritik çocukların müdahaleye erişim süresini ve kırılma noktalarının yerini nasıl etkilemektedir?
- **AS4:** Ters triyaj, ek alan açılması ve personel takviyesi gibi politikaların hangi bileşimleri, personel iş yükünü artırmadan kırılma noktalarını daha yüksek yük düzeylerine taşımaktadır?

Bu sorulara karşılık gelen ve iş paketlerinde sınanacak hipotezler şunlardır:

- **H1 (AS1):** Olağan dönem verisiyle kalibre edilen dijital ikiz, kalibrasyonda kullanılmayan bağımsız veri döneminde temel performans göstergelerini, ortalama mutlak yüzde hata (MAPE) %15'in altında kalacak biçimde yeniden üretir. [YAZAR: eşik onayı]
- **H2 (AS2):** Çocuk acil servisinde kırılma noktası KYO türüne göre farklı kaynaklarda ortaya çıkar; ilk tükenen kaynak ve bu kaynağın tükendiği yük düzeyi deprem, patlama ve KBRN senaryoları arasında istatistiksel olarak anlamlı biçimde farklıdır.
- **H3 (AS3):** Triyaj doğruluğu, refakatçi yoğunluğu ve personel yorgunluğunu içeren dijital ikizde kırılma noktası, bu etkenleri içermeyen modele göre daha düşük bir yük düzeyinde ortaya çıkar.
- **H4 (AS4):** Çok amaçlı optimizasyonla belirlenen politikalar, mevcut uygulamaya göre kritik çocukların müdahaleye erişim süresini en az %20, ortalama bekleme süresini en az %15 kısaltır ve bunu personel iş yükünü artırmadan sağlar. [YAZAR: v3 eşikleri; onay]

## 1.3. Amaç ve Hedefler

**Amaç:** Projenin amacı, kitlesel yaralanmalarda çocuk acil servisinin dijital ikizini geliştirmek; bu ikizi olağan dönem verisiyle parametrelendirip farklı afet senaryolarında stres testine tabi tutarak kliniğin kitlesel yaralanma kapasitesini ve kaynak bazında kırılma noktalarını belirlemek ve bu kırılma noktalarını iyileştiren kaynak kullanım politikalarını çok amaçlı optimizasyonla ortaya koymaktır.

**Hedefler** <!-- Sayısal eşikler yazarın v3 taslağından alınmıştır; yazar onayı gerekir. Hedefler İP başarı ölçütleriyle aynıdır. -->

1. **Olağan dönem kapasite profilinin çıkarılması (İP1):** KTÜ Çocuk Acil Kliniği'nin pandemi sonrası son üç tam yıla ait HBYS kayıtları, zaman-hareket analizi ve kamera tabanlı yoğunluk ölçümleriyle kliniğin olağan dönem kapasite profilini ve model parametrelerini oluşturmak. *Başarı ölçütü:* Her parametrenin değeri, dağılımı, belirsizlik aralığı ve veri kaynağıyla belgelendiği bir parametre tablosunun hazırlanması ve uydurulan dağılımların uyum testlerinde reddedilmemesi.
2. **Dijital ikizin geliştirilmesi ve geçerlenmesi (İP2–İP3):** Kliniğin hibrit (DES ve ABS) dijital ikizini geliştirmek ve bağımsız veriyle geçerlemek. *Başarı ölçütü:* Temel göstergelerde MAPE ≤ %15 (H1).
3. **Kırılma noktalarının belirlenmesi (İP4):** Deprem, patlama ve KBRN olayı senaryolarında pediatrik hasta yükünü kademeli olarak artırarak kaynak bazında kırılma noktalarını ve darboğaz sırasını belirlemek. *Başarı ölçütü:* En az [YAZAR: v3'te ≥20] senaryonun her biri ≥30 tekrarla çalıştırılarak kapasite-dayanıklılık haritasının tamamlanması (H2, H3).
4. **Kırılma noktalarını iyileştiren politikaların belirlenmesi (İP5–İP6):** Kritik müdahale süresini, bekleme süresini ve personel iş yükünü birlikte iyileştiren politikaları çok amaçlı optimizasyonla belirlemek ve masa başı tatbikatlarla klinik ekibe sınatmak. *Başarı ölçütü:* Her KYO türü için H4'te tanımlanan iyileşmeyi sağlayan en az bir Pareto-optimal politikanın bulunması.
