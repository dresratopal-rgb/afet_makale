# Literatür Taraması — G Grubu: Parametrelendirme İçin Veri Dönemi (#107–#112)

Tarih: 10.12.2026. Yazarın sorusu: Parametrelendirmede son 2 yılın mı, daha uzun bir dönemin mi hasta kayıtları kullanılmalı?

**Yöntem:** OpenAlex'te 6 sorgu ("pediatric emergency department visits COVID-19", "emergency department arrivals forecasting seasonality", "seasonal variation pediatric emergency department" vb.). DOI'ler Crossref'te doğrulandı. İçerik notları makalelerin özetlerine dayanır. **SJR çeyrekliği doğrulanmadı** (özellikle JAMIA Open ve Int J Health Plann Manage kontrol edilmeli).

| # | Künye | DOI | İçerik |
|---|---|---|---|
| 107 | DeLaroche AM ve ark. 2021. Pediatric emergency department visits at US children's hospitals during the COVID-19 pandemic. *Pediatrics* 147(4):e2020039628 | 10.1542/peds.2020-039628 | 27 çocuk hastanesinde pandemi döneminde çocuk acil başvuruları 2017–2019 ortalamasına göre %45,7 azalmış; en büyük düşüş solunum yolu başvurularında (%70); kronik hastalığı olan çocukların payı artmış |
| 108 | Finkelstein Y ve ark. 2021. Effect of the COVID-19 pandemic on patient volumes, acuity, and outcomes in pediatric emergency departments: a nationwide study. *Pediatr Emerg Care* 37(8):427–434 | 10.1097/PEC.0000000000002484 | Kanada'da 11 çocuk acil servisinde erken pandemide haftalık başvurular %58 azalmış; aynı dönemde aciliyet, servis ve yoğun bakım yatış oranları artmış |
| 109 | Be'er M ve ark. 2022. Unforeseen changes in seasonality of pediatric respiratory illnesses during the first COVID-19 pandemic year. *Pediatr Pulmonol* 57(6):1425–1431 | 10.1002/ppul.25896 | Pandeminin ilk yılında solunum yolu acil başvuruları önceki altı yıla göre %40 azalmış ve mevsimsel örüntü değişmiş |
| 110 | Lenglart L ve ark. 2025. Surge of pediatric respiratory tract infections after the COVID-19 pandemic and the concept of "immune debt". *J Pediatr* 284:114420 | 10.1016/j.jpeds.2024.114420 | 13 Avrupa ülkesinde 25 çocuk acil servisi (2018–Haziran 2022): kısıtlamalar döneminde solunum yolu enfeksiyonları azalmış, kısıtlamalar kalkınca güçlü artışlar (bronşiyolitte +%329) görülmüş |
| 111 | Akbasli IT, ve ark. 2025. Artificial intelligence-driven forecasting and shift optimization for pediatric emergency department crowding. *JAMIA Open* 8(2):ooae138 | 10.1093/jamiaopen/ooae138 | Türkiye'de bir çocuk acil servisinde 2018–2023 arası 352.843 başvuru ile kalabalık tahmini; modellerin COVID-19 gibi olayların yarattığı veri kaymasına (data drift) karşı sürekli güncellenmesi |
| 112 | Silva E ve ark. 2023. Predicting hospital emergency department visits accurately: a systematic review. *Int J Health Plann Manage* 38(4):904–917 | 10.1002/hpm.3629 | Acil servis günlük başvuru tahmin modellerinin sistematik derlemesi; model seçimi ve doğruluğunun acil servisin büyüklüğüne duyarlı olduğu |

## Sonuç ve öneri

1. **2020–2022 dönemi parametrelendirmede kullanılmamalıdır.** Pandemi döneminde çocuk acil başvurularının hacmi [#107, #108], hasta karışımı ve aciliyeti [#107, #108] ve mevsimselliği [#109] olağan dönemden belirgin biçimde farklıdır; kısıtlamaların kalkmasından sonra da 2022 ortasına kadar olağan dışı solunum yolu artışları görülmüştür [#110]. Bu dönemi içeren uzun bir seri, "olağan dönem" profilini bozar.
2. **İki yıl alt sınırdır.** Çocuk acil başvurularındaki mevsimsellik (özellikle kış solunum yolu dönemi) her mevsimin en az iki kez gözlenmesini gerektirir. Ancak iki yıllık verinin tamamı parametre kestiriminde kullanılırsa geçerleme için bağımsız veri kalmaz.
3. **Öneri: son üç tam yıl.** Pandemi sonrası son üç tam yılın kayıtları kullanılmalı; ilk iki yıl parametre kestirimi ve kalibrasyon için, son yıl kalibrasyonda hiç kullanılmayan bağımsız geçerleme verisi olarak ayrılmalıdır. Türkiye'deki bir çocuk acil servis çalışması da veri kaymasına karşı modelin dönemsel güncellenmesini önermektedir [#111]; bu yaklaşım dijital ikizin dönemsel güncelleme ilkesiyle örtüşür.
