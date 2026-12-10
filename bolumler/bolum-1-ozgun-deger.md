# 1. Özgün Değer

<!-- Kurallar: AGENTS.md. Form: 1001-BF-01 (28/01/2025).
TASLAK v4 (10.12.2026): yazar onayıyla ikinci, daha derin hümanizasyon (cümle yapısı ve ritim çeşitlendirildi; içerik, atıflar ve sayılar değişmedi).
Atıf: [#N] = literatur-taramasi/index.md (#1–#60), dijital-ikiz.md (#61–#90), parametrelendirme-ve-stres-testi.md (#91–#106), veri-donemi.md (#107–#112).
Tüm DOI'ler Crossref ile doğrulandı; SCImago çeyreklikleri HENÜZ DOĞRULANMADI. Q1/Q2 olmadığı anlaşılan kaynak metinden çıkarılacak.
Ajan notu: kaynaklı cümleler makalelerin özetlerinden doğrulanmıştır; başvuru öncesinde tam metinlerden de kontrol edilmelidir.
Yazar kararları (10.12.2026): PAKİ ve Delphi yok; proje bir karar destek sistemi olarak çerçevelenmez.
[YAZAR] = yazarın doldurması/karar vermesi gereken yer. -->

## 1.1. Konunun Önemi ve Projenin Özgün Değeri

### Konunun kapsamı ve önemi

Kitlesel yaralanma olaylarının (KYO) nedeni bir deprem, bir patlama, kimyasal-biyolojik-radyolojik-nükleer (KBRN) bir olay ya da büyük bir trafik kazası olabilir. Nedeni ne olursa olsun acil servis aynı durumla karşılaşır: Kısa sürede, olağan kapasitesini aşan sayıda yaralı kapıya dayanır. Sağlık sistemlerinin bu ani yüke (surge) nasıl hazırlanacağı uzun süredir tartışılıyor; yine de hazırlık kapasitesini tanımlayan kavramlar ve ölçütler bugün hâlâ standart değildir [#90]. Çoklu yaralı olaylarında bir hastanenin gerçekte kaç yaralı kabul edebileceğini büyük ölçüde toplanabilen travma ekibi sayısı belirler; aşırı triyaj ise bu olaylarda sık rastlanan bir sorundur [#26].

Çocuklar bu tablonun içinde ayrı bir yere sahiptir. Pediatrik kitlesel kritik bakım üzerine çalışan uluslararası görev gücü, yetişkinler için önerilen kapasite artırma yaklaşımının çocuklara nasıl uyarlanacağını ve kıt kaynakların çocuklar arasında nasıl paylaştırılacağını ayrı başlıklar hâlinde ele almıştır [#16, #17]. Yetişkinler için geliştirilen triyaj yöntemleri de çocuklarda aynı doğrulukla işlememektedir. Japonya'da bir çocuk hastanesinde yapılan tatbikatta START yöntemi beş yaşından büyük çocuklarda uygun bulunmuş, daha küçük çocuklarda ise belirgin bir aşırı triyaja yol açmıştır [#20]. Çocuklarda dört farklı KYO triyaj sisteminin doğruluğu karşılaştırılmış [#29]; mevcut triyaj algoritmalarının güçlü bir kanıt temelinden yoksun olduğu da vurgulanmıştır [#27]. ABD'de 5.017 acil servisi kapsayan ulusal değerlendirme ise acil servislerin çocuklara ne kadar hazır olduğunun ayrıca ölçülmesi gerektiğini göstermiştir [#22].

Türkiye için bu konu soyut bir tartışma değildir. 6 Şubat 2023 Kahramanmaraş depremlerinin ardından yalnızca ilk ayda Adana Şehir Hastanesi'ne 1.246 çocuk başvurmuştur. Ortopediye yatırılan 560 çocuğun yatışlarının %42'si ilk 24 saatte, %58'i ilk üç günde yapılmıştır [#3]. Başka bir merkezde çocuk acil servisine yönlendirilen 2.158 çocuktan 356'sı yatırılmış [#8]; çocuk acil servisine başvuran 310 çocuğun %31'inde ezilme sendromu saptanmıştır [#4]. Deprem bölgesinden uzaktaki çocuk acil servisleri bile sevk edilen çocuklarla önemli bir ek yük üstlenmiştir [#5]. Bu bulguların bize söylediği şudur: KYO'da bir çocuk acil servisinin kapasitesi yatak sayısıyla açıklanamaz. Kapasiteyi; personel, triyaj doğruluğu, ameliyathane, diyaliz ve çocuk yoğun bakımı gibi birbirine bağlı kaynakların zaman içinde nasıl etkileştiği belirler [#4, #6, #11].

### Literatürün eleştirel değerlendirmesi

**Pediatrik ani yük kapasitesi.** Çocuk hastanelerinde ters triyaj ve hızlı taburculuk protokolleriyle kaç yatak açılabileceği ölçülmüş [#18, #23], eyalet ölçeğinde çocuklara yönelik ani yük olanakları değerlendirilmiştir [#19]. Bu çalışmaların önemli bir kısmı ise tatbikat, envanter ya da kavramsal öneri niteliğindedir [#19, #21, #22]. Kapasitenin belirsiz ve zamanla değişen bir hasta akışı altında nasıl davrandığını öngören, farklı politikaları yan yana koyup karşılaştırmaya imkân veren modeller hâlâ azdır.

**Acil servis simülasyonu.** Simülasyon literatürü bu boşluğu doldurmaya en yakın alandır. Sağlıkta kesikli olay simülasyonu (DES) üzerine yayımlanmış 231 makaleyi inceleyen kapsamlı bir derlemeye göre en sık uygulama alanı acil servislerdir ve çalışmaların yaklaşık üçte biri hibrit model kullanmaktadır [#30]. DES ile ajan tabanlı simülasyonun (ABS) optimizasyonla birlikte kullanıldığı 62 acil servis çalışmasını inceleyen bir başka derleme de bu alanı gelecekteki araştırma gündeminin öncelikleri arasında saymaktadır [#36]. Ancak çocuk acil servislerine yönelik DES çalışmaları olağan günlerin işleyişi, personel düzeyi ve hasta akışıyla sınırlı kalmıştır [#31, #34, #35]. KYO'yu konu alan simülasyonlar ise aşırı triyaj ile mortalite arasındaki ilişkiyi [#38], yanık kaynaklı KYO'larda beliren darboğazları [#40] ve depremde acil servisin dayanıklılığını [#37, #42, #54] incelemiştir. Bunların hiçbiri çocuklara özgü hasta ve kaynak yapısını modele katmamıştır.

**Sağlıkta dijital ikiz.** Dijital ikiz, fiziksel bir sistemle onun sanal karşılığı arasında dinamik ve çift yönlü bir bağ kurar. Bu bağ sayesinde sistemin davranışı izlenebilir, öngörülebilir ve "ne olur?" soruları gerçek sisteme dokunmadan sınanabilir [#61, #66]. Kavramın bu kadar geniş kullanılması, bir dijital ikizi sıradan bir simülasyon modelinden ayıran özelliklerin açıkça tanımlanmasını gerekli kılmaktadır [#62]. Sağlık sistemlerindeki dijital ikiz araştırmalarını inceleyen ilk sistematik derlemenin bulgusu dikkat çekicidir: Çalışmaların büyük bölümü kavramsal düzeyde kalmakta, gerçek sistemle bütünleştirme, doğrulama ve uygulama çalışmaları ise henüz çok az sayıdadır. Aynı derleme, birçok çalışmanın kendini yanlış biçimde "dijital ikiz" olarak tanımladığını da ortaya koymuştur [#67]. Kapsam derlemeleri ve meta-derlemeler de alanın erken bir aşamada olduğunu doğrulamaktadır [#64, #68]. Yine de umut verici örnekler vardır. Acil servis için ajan tabanlı bir dijital ikiz mimarisi önerilmiş [#74]; yoğun bakımda hasta ve klinisyenleri ajan, bakım süreçlerini ayrık olay olarak modelleyen hibrit bir dijital ikiz geliştirilmiştir [#75]. Acil serviste dijital ikizin karar katmanında dinamik kaynak çizelgeleme [#76] ve DES tabanlı yoğun bakım iş akışı dijital ikizi [#77] de bu örnekler arasındadır. Acil çağrı merkezleri için kurulan simülasyon tabanlı bir dijital ikiz ise farklı örgütlenme senaryolarının hizmet kalitesine etkisini ölçmüştür [#86]. Afet yönetimine gelince tablo değişmektedir: Dijital ikizin bu alandaki potansiyelinin henüz yeterince tanınmadığı [#84], KYO yönetiminde bilgi teknolojilerinin etkinliğine dair deneysel kanıtın da sınırlı kaldığı bildirilmektedir [#85].

**Kaynak tahsisi ve çok amaçlı optimizasyon.** Acil serviste ortalama kalış süresini ve kaynak israfının maliyetini birlikte en aza indiren çok amaçlı simülasyon-optimizasyon modelleri [#47] ile KYO'da ambulans sevkini, hastaların hastanelere atanmasını ve tedavi sırasını birlikte ele alan modeller [#51] geliştirilmiştir. Bu modellerin ortak varsayımı, yaş ayrımı yapılmayan bir yaralı topluluğudur.

**Değerlendirme.** Bu çalışmaları bir araya getirdiğimizde literatürün birbirine pek dokunmayan üç kol hâlinde ilerlediğini görüyoruz. Birinci kol, çocukların KYO'daki özel gereksinimlerini açıkça ortaya koyuyor; ama bunları nicel bir kapasite modeline dönüştürmüyor. İkinci kol, acil servisleri simülasyonla başarıyla modelliyor; ama çocuk acil servisini ya yalnızca olağan günlerde ele alıyor ya da KYO'yu çocuklara özgü yapıyı hesaba katmadan inceliyor. Üçüncü kol, sağlıkta dijital ikizi tanımlıyor; ama çoğunlukla kavramsal düzeyde kalıyor. Bu proje, üç kolu tek bir araştırma tasarımında buluşturmayı amaçlamaktadır.

### Projenin özgün değeri

Yaptığımız literatür taramasında, **bir çocuk acil servisinin gerçek veriyle doğrulanmış dijital ikizini kuran ve bu ikiz üzerinde farklı KYO türlerinde kapasitenin kırılma noktalarını belirleyen** bir çalışmaya rastlamadık. (Bu tespit sistematik bir derlemeye değil, yürüttüğümüz taramaya dayanmaktadır ve başvuru öncesinde güncellenecektir.) Projenin özgün değeri, bu boşluğu üç düzeyde, kavramsal, kuramsal ve yöntemsel olarak doldurmasından gelmektedir.

**1. Kavramsal katkı: Çocuk acil servis kapasitesini yeniden tanımlamak.** Hastane afet planlarında kapasite çoğu zaman tek bir sayıya, yatak sayısına indirgenir. Biz ise çocuk acil servisinin KYO kapasitesini başka bir yerden tanımlıyoruz: Farklı yaş gruplarındaki hastaların (bebek, çocuk, ergen), refakatçilerin ve sağlık personelinin; yatak, ekip, ameliyathane ve çocuk yoğun bakımı gibi kaynaklar üzerindeki zamana bağlı etkileşimi. Bu tanım, hastane dayanıklılığını mekân, malzeme, personel, sistem, strateji ve hizmet bileşenlerinin etkileşimi olarak ele alan çerçeveyle [#104] örtüşür ve o çerçeveyi çocuklar için somut hâle getirir. Böylece kapasite durağan bir sayı olmaktan çıkar ve şu soruyla ölçülebilir hâle gelir: Sistem hangi yük düzeyinde ve hangi kaynaktan başlayarak tükeniyor?

**2. Kuramsal katkı: Olağan günlerden kriz anına uzanan kırılma noktası yaklaşımı.** Projenin dayandığı temel varsayım şudur: Bir acil servisin kriz anındaki davranışını, olağan dönemdeki kapasite sınırları, kaynak kullanım örüntüleri ve hasta yükü belirler. Olağan günlerin verisiyle kurulan bir ikizde yükü adım adım artırdığımızda, sistemin hangi eşikte çözüldüğünü izleyebiliriz. Sağlık sistemlerinde veri temelli modellerle bakımın sürdürülemez hâle geldiği eşiği belirleyen stres testi yaklaşımı ulusal ölçekte uygulanmıştır [#103]. Biz bu yaklaşımı tek bir çocuk acil servisinin iç işleyişine ve farklı KYO türlerine taşıyoruz. Ortaya çıkacak "kapasite-dayanıklılık haritası", her kaynak için bir kırılma noktası ve darboğazların beliriş sırasını tanımlayarak pediatrik afet hazırlığını sayısal bir zemine oturtacaktır.

**3. Yöntemsel katkı: Gerçek veriyle doğrulanmış hibrit bir dijital ikiz.** Sağlık dijital ikizi literatürünün en belirgin eksiği, gerçek veriyle bütünleştirilmiş ve doğrulanmış uygulamaların azlığıdır [#67]. Projede hasta akışını ve kaynak kuyruklarını DES ile, hasta, refakatçi ve personel davranışını ABS ile temsil eden hibrit bir model kuracağız. Bu modeli üç tamamlayıcı veri kaynağıyla besleyeceğiz: hastane bilgi yönetim sistemi (HBYS) kayıtları, zaman-hareket analizi ve kimliksizleştirilmiş kamera görüntülerinden elde edilen mekân yoğunluğu. Model ile dijital ikiz arasındaki ayrımı [#62] açıkça tanımlayacak, ikizi kalibrasyonda kullanılmayan bağımsız bir veri dönemiyle geçerleyecek ve dönemsel olarak güncellenebilir kılacağız. Modele refakatçi yoğunluğunu ve personel yorgunluğunu da ekliyoruz. Bu iki unsur çocuk acil servislerinin gündelik gerçekliğinin parçasıdır; simülasyon çalışmalarında ise çoğunlukla göz ardı edilir. Model ticari bir paketle değil, proje ekibindeki endüstri mühendislerince geliştirilecektir. Bu tercih, ikizin kurumun veri yapısına ve mekânına tam olarak uymasını ve optimizasyon modülüyle doğrudan bütünleşmesini sağlayacaktır. [YAZAR: sistemin adı ve teknik altyapısı]

**Uygulamaya yansıması.** Projenin bulguları hastane afet planlamasına kolayca aktarılabilecek niteliktedir. Kırılma noktalarını belirledikten sonra dijital ikizi çok amaçlı optimizasyona bağlayacak ve bu noktaları daha yüksek yük düzeylerine taşıyan kaynak kullanım politikalarını arayacağız. Karar vericilere tek bir "en iyi" çözüm sunmak yerine, kritik müdahale süresi, bekleme süresi ve personel iş yükü arasındaki ödünleşimi gösteren çözüm kümeleri (Pareto cephesi) sunacağız. Bu arada bir noktanın altını çizmek isteriz: Deprem bu projenin konusu değil, test senaryolarından biridir. 2023 depremlerine ait pediatrik klinik veriler [#3–#8, #12] ise deprem senaryosunu gerçekçi biçimde tanımlamak için güçlü bir ulusal temel sunmaktadır.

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

Projenin yanıt aradığı temel soru şudur: **Olağan dönem verisiyle kalibre edilen bir dijital ikiz, bir çocuk acil servisinin farklı kitlesel yaralanma olaylarındaki kapasite sınırlarını ve kırılma noktalarını güvenilir biçimde belirleyebilir mi; bu kırılma noktaları hangi kaynak kullanım politikalarıyla daha yüksek yük düzeylerine taşınabilir?**

Bu soruyu dört alt soruya ayırarak ele alacağız:

- **AS1:** Olağan dönem verisiyle kalibre edilen dijital ikiz, kliniğin gerçek performansını (başvuru sayısı, bekleme süresi, acil serviste kalış süresi, yatış oranı) ne ölçüde doğru yeniden üretmektedir?
- **AS2:** Deprem, patlama ve KBRN olayı senaryolarında pediatrik hasta yükü kademeli olarak artırıldığında, hangi kaynaklar (triyaj alanı, yatak, hekim ve hemşire, resüsitasyon odası, ameliyathane, çocuk yoğun bakımı) hangi yük düzeyinde ve hangi sırayla kırılma noktasına ulaşmaktadır?
- **AS3:** Triyaj doğruluğu, refakatçi yoğunluğu ve personel yorgunluğu, kritik çocukların müdahaleye erişim süresini ve kırılma noktalarının yerini nasıl etkilemektedir?
- **AS4:** Ters triyaj, ek alan açılması ve personel takviyesi gibi politikaların hangi bileşimleri, personel iş yükünü artırmadan kırılma noktalarını daha yüksek yük düzeylerine taşımaktadır?

Her alt soruya karşılık gelen ve iş paketlerinde sınanacak hipotezler şunlardır:

- **H1 (AS1):** Olağan dönem verisiyle kalibre edilen dijital ikiz, kalibrasyonda kullanılmayan bağımsız veri döneminde temel performans göstergelerini ortalama mutlak yüzde hata (MAPE) %15'in altında kalacak biçimde yeniden üretir. [YAZAR: eşik onayı]
- **H2 (AS2):** Çocuk acil servisinde kırılma noktası, KYO türüne göre farklı kaynaklarda ortaya çıkar. İlk tükenen kaynak ve bu kaynağın tükendiği yük düzeyi deprem, patlama ve KBRN senaryoları arasında istatistiksel olarak anlamlı biçimde farklıdır.
- **H3 (AS3):** Triyaj doğruluğu, refakatçi yoğunluğu ve personel yorgunluğunu içeren dijital ikizde kırılma noktası, bu etkenleri içermeyen modele göre daha düşük bir yük düzeyinde ortaya çıkar.
- **H4 (AS4):** Çok amaçlı optimizasyonla belirlenen politikalar, mevcut uygulamaya göre kritik çocukların müdahaleye erişim süresini en az %20, ortalama bekleme süresini en az %15 kısaltır ve bunu personel iş yükünü artırmadan sağlar. [YAZAR: v3 eşikleri; onay]

## 1.3. Amaç ve Hedefler

**Amaç:** Projenin amacı, kitlesel yaralanmalarda çocuk acil servisinin dijital ikizini geliştirmek; bu ikizi olağan dönem verisiyle parametrelendirip farklı afet senaryolarında stres testine tabi tutarak kliniğin kitlesel yaralanma kapasitesini ve kaynak bazında kırılma noktalarını belirlemek ve bu kırılma noktalarını iyileştiren kaynak kullanım politikalarını çok amaçlı optimizasyonla ortaya koymaktır.

**Hedefler** <!-- Sayısal eşikler yazarın v3 taslağından alınmıştır; yazar onayı gerekir. Hedefler İP başarı ölçütleriyle aynıdır. -->

1. **Olağan dönem kapasite profilinin çıkarılması (İP1):** KTÜ Çocuk Acil Kliniği'nin pandemi sonrası son üç tam yılına ait HBYS kayıtlarını, zaman-hareket analizini ve kamera tabanlı yoğunluk ölçümlerini kullanarak kliniğin olağan dönem kapasite profilini ve model parametrelerini oluşturmak. *Başarı ölçütü:* Her parametrenin değeri, dağılımı, belirsizlik aralığı ve veri kaynağıyla belgelendiği bir parametre tablosunun hazırlanması ve uydurulan dağılımların uyum testlerinde reddedilmemesi.
2. **Dijital ikizin geliştirilmesi ve geçerlenmesi (İP2–İP3):** Kliniğin hibrit (DES ve ABS) dijital ikizini geliştirmek ve bağımsız veriyle geçerlemek. *Başarı ölçütü:* Temel göstergelerde MAPE ≤ %15 (H1).
3. **Kırılma noktalarının belirlenmesi (İP4):** Deprem, patlama ve KBRN olayı senaryolarında pediatrik hasta yükünü kademeli olarak artırarak kaynak bazında kırılma noktalarını ve darboğaz sırasını belirlemek. *Başarı ölçütü:* En az [YAZAR: v3'te ≥20] senaryonun her biri ≥30 tekrarla çalıştırılarak kapasite-dayanıklılık haritasının tamamlanması (H2, H3).
4. **Kırılma noktalarını iyileştiren politikaların belirlenmesi (İP5–İP6):** Kritik müdahale süresini, bekleme süresini ve personel iş yükünü birlikte iyileştiren politikaları çok amaçlı optimizasyonla belirlemek ve bu politikaları masa başı tatbikatlarda klinik ekiple sınamak. *Başarı ölçütü:* Her KYO türü için H4'te tanımlanan iyileşmeyi sağlayan en az bir Pareto-optimal politikanın bulunması.
