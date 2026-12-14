# İş Paketi Tablosu — İP 5

<!-- TASLAK v5 (14.12.2026): yeni kurgu; içerik korundu, KYO türü yerine stres ekseni. Form 1001-BF-01 (28/01/2025): risk yönetimi İP tablosunun içindedir. Kurallar: AGENTS.md. Kişiler yazarın PEDI-TWIN v3 taslağından alındı; mühendis ve bursiyer adları [YAZAR]. İsimler PBS Proje Personeli listesiyle aynı olmalı. -->

- **İP No:** 5
- **İP Adı:** Kırılma noktalarını iyileştiren politikaların çok amaçlı optimizasyonla belirlenmesi
- **İP Hedefi:** İP4'te belirlenen kırılma noktalarını daha yüksek yük düzeylerine taşıyan ve kritik müdahale süresini, bekleme süresini ve personel kullanımını birlikte iyileştiren kaynak kullanım politikalarını dijital ikiz üzerinde NSGA-II ile belirlemek (H4).
- **İP Kapsamında Yapılacak İşler/Görevler:**
  - 5.1 Karar değişkenleri, amaç fonksiyonları ve kısıtların klinik ekiple kesinleştirilmesi
  - 5.2 Dijital ikizin NSGA-II ile bütünleştirilmesi ve gerekirse vekil model kurulması
  - 5.3 Seçilen stres senaryoları (S1–S5) için Pareto cephelerinin elde edilmesi ve çözüm kalitesinin hipervolüm göstergesiyle izlenmesi
  - 5.4 Optimize edilen politikaların mevcut uygulamayla eşleştirilmiş karşılaştırması ve kırılma noktalarındaki değişimin ölçülmesi
  - 5.5 Bulguların klinik ekiple paylaşılması için senaryo analiz arayüzünün (senaryo seçimi, darboğaz ve Pareto gösterimi) hazırlanması
- **İP'yi Gerçekleştirecek Kişi(ler) ve Katkıları:**
  - 5.1: Yürütücü: Doç. Dr. Esra Türe; Prof. Dr. Abdulkadir Gündüz, Doç. Dr. Ahmet Kağan Özkaya (klinik kısıtlar); mühendisler [YAZAR]
  - 5.2–5.5: Yürütücü: Doç. Dr. Esra Türe; mühendisler [YAZAR] (optimizasyon ve arayüz); bursiyerler
- **Başarı Ölçütü:** Seçilen her stres senaryosu için, mevcut uygulamaya göre kritik müdahale süresinde en az %20 ve bekleme süresinde en az %15 iyileşme sağlayan ve personel kullanımını artırmayan en az bir Pareto-optimal politikanın bulunması [YAZAR: eşik onayı]; senaryo analiz arayüzünün tüm senaryoları gösterebilmesi.
- **Ara Çıktılar:** Optimizasyon modeli ve kodu; Pareto çözüm kümeleri; politika karşılaştırma raporu; senaryo analiz arayüzü.
- **Risk Yönetimi:**

| Risklerin Tanımı | Alınacak Tedbir(ler) (B Planı) |
|---|---|
| Simülasyon tabanlı optimizasyonun hesaplama süresinin çok uzun olması | Ön arama vekil modelle yapılacak, yalnızca umut verici çözümler dijital ikizde ayrıntılı olarak değerlendirilecektir. NSGA-II ve çok amaçlı yapı korunur. |
| Amaçlar arasında anlamlı bir ödünleşim bulunmaması | Bu durum bir bulgu olarak raporlanacak ve amaçlar ağırlıklandırılarak tek bir politika önerilecektir. |
| Hedeflenen iyileşme eşiklerine ulaşılamaması | Ulaşılan iyileşme düzeyi ve iyileşmeyi sınırlayan kaynaklar raporlanacaktır. Bu sonuç da kapasite planlaması için kullanılabilir bir bulgudur. |
