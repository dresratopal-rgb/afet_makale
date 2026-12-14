# İş Paketi Tablosu — İP 3

<!-- TASLAK v5 (14.12.2026): yeni kurgu (yalnızca DES; çocuk acil servisi (travma alanı çocuk acilin içinde); stres eksenleri S1–S5). Form 1001-BF-01 (28/01/2025): risk yönetimi İP tablosunun içindedir. Kurallar: AGENTS.md. Kişiler ve roller: proje-dokumanlari/PEDI-TWIN_personel-ve-rol-tanimlari_v2. Mühendis ve bursiyer adları [YAZAR]; isimler PBS Proje Personeli listesiyle aynı olmalı. -->

- **İP No:** 3
- **İP Adı:** Dijital ikizin doğrulanması, kalibrasyonu ve geçerlenmesi
- **İP Hedefi:** Dijital ikizin kavramsal modele uygun çalıştığını doğrulamak, ikizi veri döneminin ilk iki yılıyla kalibre etmek ve kalibrasyonda kullanılmayan son yılın verisiyle geçerlemek (H1).
- **İP Kapsamında Yapılacak İşler/Görevler:**
  - 3.1 Tek hastanın adım adım izlenmesi, uç değer testleri ve kaynak kullanım dengesi kontrolleriyle doğrulamanın yapılması
  - 3.2 Doğrudan ölçülemeyen parametrelerin simülasyon tabanlı optimizasyonla kestirilmesi (kalibrasyon, ilk iki yıl)
  - 3.3 Son yılın verisiyle MAPE, RMSE ve istatistiksel testler kullanılarak geçerlemenin yapılması
  - 3.4 Model davranışının klinik ekip tarafından değerlendirilmesi (yüz geçerliliği)
- **İP'yi Gerçekleştirecek Kişi(ler) ve Katkıları:**
  - 3.1–3.3: Yürütücü: Doç. Dr. Esra Türe; mühendisler [YAZAR] (doğrulama ve kalibrasyon); doktora bursiyeri (analiz)
  - 3.4: Yürütücü: Doç. Dr. Esra Türe; Prof. Dr. Abdulkadir Gündüz, Doç. Dr. Ahmet Kağan Özkaya, Doç. Dr. Sinan Paslı, Dr. Öğr. Üyesi Abdul Samet Şahin, Uzm. Dr. Elif Nur İldeş (klinik yüz geçerliliği)
- **Başarı Ölçütü:** Saatlik başvuru sayısı, bekleme süresi, acil serviste kalış süresi ve yatış oranında MAPE ≤ %15; gözlenen ve modellenen dağılımların Kolmogorov-Smirnov testinde %5 düzeyinde farklı bulunmaması; klinik ekibin yüz geçerliliği onayı. [YAZAR: eşik onayı]
- **Ara Çıktılar:** Doğrulama ve geçerleme raporu; kalibre edilmiş parametre seti; geçerlenmiş dijital ikiz sürümü.
- **Risk Yönetimi:**

| Risklerin Tanımı | Alınacak Tedbir(ler) (B Planı) |
|---|---|
| MAPE ≤ %15 ölçütünün bazı göstergelerde sağlanamaması | Sapmanın kaynağı duyarlılık analiziyle belirlenecek, ilgili adım için ek zaman-hareket gözlemi yapılarak model yeniden kalibre edilecektir. Ölçütün sağlanamadığı göstergeler raporda açıkça belirtilecek ve stres testi sonuçları yorumlanırken belirsizlik kaynağı olarak dikkate alınacaktır. |
| Kalibrasyonun hesaplama süresinin uzun olması | Kalibre edilecek parametreler, duyarlılık analiziyle belirlenen en etkili parametrelerle sınırlandırılacaktır. |
