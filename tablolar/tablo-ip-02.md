# İş Paketi Tablosu — İP 2

<!-- TASLAK v5 (14.12.2026): yeni kurgu (yalnızca DES; çocuk acil servisi (travma alanı çocuk acilin içinde); stres eksenleri S1–S5). Form 1001-BF-01 (28/01/2025): risk yönetimi İP tablosunun içindedir. Kurallar: AGENTS.md. Kişiler ve roller: proje-dokumanlari/PEDI-TWIN_personel-ve-rol-tanimlari_v2. Mühendis ve bursiyer adları [YAZAR]; isimler PBS Proje Personeli listesiyle aynı olmalı. -->

- **İP No:** 2
- **İP Adı:** Travma alanını da içeren çocuk acil servisi süreçlerinin kesikli olay simülasyonu dijital ikizinin geliştirilmesi
- **İP Hedefi:** KTÜ Çocuk Acil Kliniği'nin, içindeki travma alanı da dahil olmak üzere hasta akışını ve kaynak kuyruklarını temsil eden, HBYS verisiyle dönemsel olarak güncellenebilen kesikli olay simülasyonu (DES) dijital ikizini geliştirmek.
- **İP Kapsamında Yapılacak İşler/Görevler:**
  - 2.1 Hasta akış şemasının, kaynak tanımlarının ve varsayımların (travma tanımı, travma ekibi bileşimi, alan ve yatak sayıları, konsültasyon zinciri) klinik ekiple kesinleştirilmesi
  - 2.2 Genel çocuk acil akışını ve kaynak kuyruklarını temsil eden DES çekirdeğinin kodlanması
  - 2.3 Çocuk acil servisi içindeki travma alanının ve travma ekibi kaynağının eklenmesi
  - 2.4 Servis ve ÇYB yatış bekleme bağlantısının eklenmesi
  - 2.5 HBYS'den kimliksizleştirilmiş verinin dönemsel aktarımını sağlayan veri güncelleme modülünün geliştirilmesi
  - 2.6 Çoklu tekrar ve paralel çalıştırmayı destekleyen senaryo ve deney yönetimi modülünün geliştirilmesi
- **İP'yi Gerçekleştirecek Kişi(ler) ve Katkıları:**
  - 2.1: Yürütücü: Doç. Dr. Esra Türe; Prof. Dr. Abdulkadir Gündüz, Doç. Dr. Ahmet Kağan Özkaya, Uzm. Dr. Elif Nur İldeş (klinik süreç bilgisi); mühendisler [YAZAR]
  - 2.2–2.6: Yürütücü: Doç. Dr. Esra Türe; mühendisler [YAZAR] (modelleme ve yazılım geliştirme); doktora bursiyeri (kodlama ve test)
- **Başarı Ölçütü:** (i) Hasta akış şemasının ve kaynak yapısının klinik ekip tarafından onaylanması; (ii) dijital ikizin Bölüm 2.1'de tanımlanan üç özelliği (gerçek süreç ve kaynak yapısı, dönemsel veri güncellemesi, güncel durumdan "ne olur?" senaryosu çalıştırma) karşıladığının gösterilmesi; (iii) her iki yolun tüm süreç adımlarının ve kaynaklarının modelde çalışır durumda olması.
- **Ara Çıktılar:** Kavramsal model belgesi; dijital ikiz yazılımının ilk sürümü ve kaynak kodu; veri güncelleme modülü; model kullanım kılavuzu.
- **Risk Yönetimi:**

| Risklerin Tanımı | Alınacak Tedbir(ler) (B Planı) |
|---|---|
| Yazılımın geliştirilmesinin planlanandan uzun sürmesi | Model modüler olarak geliştirilecektir. Önce genel çocuk acil akışı tamamlanıp İP3'te doğrulamaya alınacak, travma alanı ve yatış bekleme bağlantısı sırayla eklenecektir. |
| HBYS'den dönemsel veri aktarımının teknik olarak kurulamaması | Güncelleme, kimliksizleştirilmiş veri dosyalarının elle aktarılmasıyla yapılacaktır. Böylece ikizin güncellenebilirlik özelliği korunur. |
