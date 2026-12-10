# İş Paketi Tablosu — İP 2

<!-- TASLAK v3 (10.12.2026): 2. tur dil düzeltmesi. Form 1001-BF-01 (28/01/2025): risk yönetimi İP tablosunun içindedir. Kurallar: AGENTS.md. Kişiler yazarın PEDI-TWIN v3 taslağından alındı; mühendis ve bursiyer adları [YAZAR]. İsimler PBS Proje Personeli listesiyle aynı olmalı. -->

- **İP No:** 2
- **İP Adı:** Çocuk acil servisinin dijital ikizinin geliştirilmesi
- **İP Hedefi:** KTÜ Çocuk Acil Kliniği'nin hasta akışını, mekânını, kaynaklarını ve hasta, refakatçi ve personel davranışını temsil eden, HBYS verisiyle dönemsel olarak güncellenebilen hibrit (DES + ABS) dijital ikizi geliştirmek.
- **İP Kapsamında Yapılacak İşler/Görevler:**
  - 2.1 Kavramsal modelin (süreç haritası, ajan ve kaynak tanımları, varsayımlar) klinik ekiple birlikte oluşturulması
  - 2.2 Hasta akışını ve kaynak kuyruklarını temsil eden DES bileşeninin kodlanması
  - 2.3 Hasta, refakatçi ve personel ajanlarını, triyaj davranışını ve yorgunluk işlevini içeren ABS bileşeninin kodlanması
  - 2.4 Mekân modelinin ve alan kapasite kısıtlarının bütünleştirilmesi
  - 2.5 HBYS'den kimliksizleştirilmiş verinin dönemsel aktarımını ve modelin güncellenmesini sağlayan modülün geliştirilmesi
  - 2.6 Çoklu tekrar ve paralel çalıştırmayı destekleyen senaryo ve deney yönetimi modülünün geliştirilmesi
- **İP'yi Gerçekleştirecek Kişi(ler) ve Katkıları:**
  - 2.1: Yürütücü: Doç. Dr. Esra Türe; Prof. Dr. Abdulkadir Gündüz, Doç. Dr. Ahmet Kağan Özkaya, Uzm. Dr. Elif Nur İldeş (klinik süreç bilgisi); mühendisler [YAZAR]
  - 2.2–2.6: Yürütücü: Doç. Dr. Esra Türe; mühendisler [YAZAR] (modelleme ve yazılım geliştirme); bursiyerler (kodlama, test)
- **Başarı Ölçütü:** (i) Kavramsal modelin klinik ekip tarafından onaylanması; (ii) dijital ikizin Bölüm 2.1'de tanımlanan üç özelliği (gerçek mekân ve kaynak yapısı, dönemsel veri güncellemesi, güncel durumdan "ne olur?" senaryosu çalıştırma) karşıladığının gösterilmesi; (iii) tüm süreç adımlarının ve ajan türlerinin modelde çalışır durumda olması.
- **Ara Çıktılar:** Kavramsal model belgesi; dijital ikiz yazılımının ilk sürümü ve kaynak kodu; veri güncelleme modülü; model kullanım kılavuzu.
- **Risk Yönetimi:**

| Risklerin Tanımı | Alınacak Tedbir(ler) (B Planı) |
|---|---|
| Yazılımın geliştirilmesinin planlanandan uzun sürmesi | Model modüler olarak geliştirilecektir. Önce DES çekirdeği tamamlanıp İP3'e aktarılacak, ABS bileşenleri ise sırayla eklenecektir. Bu durumda da hibrit yapı ve dijital ikiz özellikleri korunur. |
| Refakatçi davranışı için yeterli gözlem verisi elde edilememesi | Refakatçi ajanları yalnızca gözlenen yoğunluk ve hareket örüntüleriyle parametrelendirilecek, ek davranış kuralları duyarlılık analizinde ayrı senaryolar olarak ele alınacaktır. |
| HBYS'den dönemsel veri aktarımının teknik olarak kurulamaması | Güncelleme, kimliksizleştirilmiş veri dosyalarının elle aktarılmasıyla yapılacaktır. Böylece ikizin güncellenebilirlik özelliği korunur. |
