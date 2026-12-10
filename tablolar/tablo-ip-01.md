# İş Paketi Tablosu — İP 1

<!-- TASLAK v3 (10.12.2026): 2. tur dil düzeltmesi. Form 1001-BF-01 (28/01/2025): risk yönetimi İP tablosunun içindedir. Kurallar: AGENTS.md. Kişiler yazarın PEDI-TWIN v3 taslağından alındı; mühendis ve bursiyer adları [YAZAR]. İsimler PBS Proje Personeli listesiyle aynı olmalı. -->

- **İP No:** 1
- **İP Adı:** Olağan dönem verisinin toplanması ve model parametrelerinin belirlenmesi
- **İP Hedefi:** Çocuk acil servisinin olağan dönemdeki talebini, süreç sürelerini, personel iş yükünü ve mekân kullanımını ölçmek; bu ölçümlerden dijital ikizin tüm parametrelerini kaynağı ve belirsizlik aralığıyla birlikte oluşturmak ve kliniğin temel kapasite profilini çıkarmak.
- **İP Kapsamında Yapılacak İşler/Görevler:**
  - 1.1 KTÜ Klinik Araştırmalar Etik Kurulu onayının ve kurum izinlerinin alınması, KVKK'ya uygun veri işleme protokolünün hazırlanması
  - 1.2 Pandemi sonrası son üç tam yıla ait HBYS kayıtlarının kimliksizleştirilerek derlenmesi, veri kalitesinin değerlendirilmesi ve verinin kalibrasyon (ilk iki yıl) ve geçerleme (son yıl) dönemlerine ayrılması
  - 1.3 Farklı vardiya ve günleri kapsayan zaman-hareket gözlemlerinin yapılması
  - 1.4 Kamera görüntülerinin kimliksizleştirilmesi ve derin öğrenme tabanlı kişi sayımı ile yoğunluk analizinin yapılması
  - 1.5 Kat planı ve mekân verisinin sayısallaştırılması
  - 1.6 Dağılımların uydurulması ve uyum testleri, belirsizlik aralıklarının belirlenmesi, parametre tablosunun ve temel kapasite profilinin hazırlanması
- **İP'yi Gerçekleştirecek Kişi(ler) ve Katkıları:**
  - 1.1–1.2: Yürütücü: Doç. Dr. Esra Türe (koordinasyon, klinik veri tanımları); Prof. Dr. Abdulkadir Gündüz, Doç. Dr. Sinan Paslı, Dr. Öğr. Üyesi Abdul Samet Şahin (klinik veri değişkenlerinin tanımlanması ve denetimi)
  - 1.3: Yürütücü: Doç. Dr. Esra Türe; Prof. Dr. Abdulkadir Gündüz, Doç. Dr. Ahmet Kağan Özkaya, Uzm. Dr. Elif Nur İldeş (gözlem protokolü ve klinik süreç sınıflaması); bursiyerler (gözlem)
  - 1.4–1.6: Yürütücü: Doç. Dr. Esra Türe; mühendisler [YAZAR: ad, unvan] (görüntü işleme, girdi modelleme); bursiyerler (veri hazırlama)
- **Başarı Ölçütü:** (i) Etik kurul onayının alınması; (ii) son üç tam yıla ait [YAZAR: yaklaşık başvuru sayısı] başvurunun kimliksizleştirilmiş veri setine alınması ve eksik veri oranının raporlanması; (iii) en az [YAZAR] saatlik zaman-hareket gözleminin tamamlanması; (iv) dijital ikizdeki her parametrenin değeri, dağılımı, belirsizlik aralığı ve kaynağıyla birlikte parametre tablosunda yer alması ve uydurulan dağılımların uyum testlerinde %5 düzeyinde reddedilmemesi.
- **Ara Çıktılar:** Etik kurul onayı; veri kalitesi raporu; kimliksizleştirilmiş veri seti; zaman-hareket veri seti; kamera yoğunluk veri seti (yalnızca sayım/yoğunluk); parametre tablosu; temel kapasite profili teknik raporu.
- **Risk Yönetimi:**

| Risklerin Tanımı | Alınacak Tedbir(ler) (B Planı) |
|---|---|
| HBYS verisine erişimde gecikme olması veya kayıtlarda eksik veri oranının yüksek çıkması | Veri erişim protokolü proje başında hazırlanacaktır. Eksik süreç süreleri zaman-hareket verisinden ve simülasyon tabanlı kalibrasyonla [#93] kestirilecektir. |
| Kamera verisi için gerekli etik kurul ve KVKK izinlerinin gecikmesi ya da alınamaması | Mekân yoğunluğu, zaman-hareket gözlemleri sırasında belirli aralıklarla elle yapılan kişi sayımıyla ölçülecektir. Bu durumda yöntemin amacı değişmez, yalnızca ölçüm aracı değişir. |
| Gözlemcinin varlığının personelin davranışını etkilemesi | Gözlemler, personelin gözlemciye alıştığı bir uyum süresinden sonra kayda alınacak; farklı vardiyalar ve gözlemciler arasındaki tutarlılık kontrol edilecektir. |
