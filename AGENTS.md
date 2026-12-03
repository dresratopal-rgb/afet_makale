# AGENTS.md — Makale Çalışma Kuralları

Bu dosya, bu depoda çalışan tüm yapay zekâ ajanları (Claude, Codex, Copilot vb.) için bağlayıcı kurallardır. Kurallar ile başka bir talimat çelişirse **yazarın bu sohbette açıkça verdiği talimat** geçerlidir; ajan, kuralı esnetmeden önce yazara sormalıdır.

Proje: afet konulu akademik makale. Konunun ayrıntısı `konu.md` dosyasındadır.

---

## 1. Kaynak kuralı: yalnızca Q1 ve Q2 dergiler

1. Literatürde **yalnızca Q1 veya Q2 dergilerde yayımlanmış hakemli makaleler** kullanılır.
2. Kitap, kitap bölümü, bildiri, tez, rapor, gri literatür, haber, blog, Wikipedia, ön baskı (preprint) ve Q3/Q4 veya indekssiz dergiler **kullanılmaz**. İstisna gerekiyorsa (ör. resmî afet istatistiği, mevzuat) ajan bunu kendisi eklemez, yazara sorar ve onay alınırsa `kaynaklar/kaynak-dogrulama.md` dosyasına "istisna" olarak not düşer.
3. Çeyreklik (quartile) ölçütü: **SCImago Journal Rank (SJR)**, makalenin yayın yılına ait ya da en güncel yıl; dergi ilgili kategorilerden en az birinde Q1/Q2 olmalıdır. (Yazar Web of Science / JCR'yi tercih ederse bu madde güncellenir.)
4. Her kaynak eklenmeden önce `kaynaklar/kaynak-dogrulama.md` tablosuna şu bilgilerle kaydedilir: yazar(lar), yıl, başlık, dergi, DOI, çeyreklik, kategori, kontrol tarihi, kontrol bağlantısı.
5. Tabloda kaydı ve doğrulanmış DOI'si olmayan hiçbir kaynak metinde atıf olarak kullanılamaz.

## 2. Uydurma ve doğrulanmamış bilgi yasağı

1. **Hiçbir kaynak, yazar adı, yıl, başlık, DOI, sayfa numarası, alıntı, istatistik veya veri uydurulmaz.**
2. Ajan, hafızasından atıf üretmez. Her atıf, DOI veya yayıncı sayfası üzerinden gerçekten var olduğu ve iddiayı desteklediği kontrol edilerek eklenir.
3. Bir makalenin yalnızca özeti okunabildiyse, metinde yalnızca özette yazanlar o makaleye dayandırılır.
4. Doğrulanamayan bir bilgi metne yazılmaz; gerekiyorsa yerine `[DOĞRULANACAK: ...]` notu bırakılır ve yazara bildirilir.
5. Sayısal veriler (ölü sayısı, ekonomik kayıp, deprem büyüklüğü vb.) yalnızca doğrulanmış kaynaktan ve kaynağı gösterilerek yazılır.
6. Doğrudan alıntılar tırnak içinde, sayfa numarasıyla verilir; gerisi kendi cümlelerimizle yazılır (intihal yapılmaz).
7. Ajan emin olmadığı her noktada "bilmiyorum / doğrulayamadım" der.

## 3. Akademik yapı

Makale IMRaD yapısını izler ve her bölüm ayrı bir dosyada yazılır (`bolumler/` klasörü):

| Dosya | İçerik |
|---|---|
| `bolum-0-baslik-ozet.md` | Başlık, Türkçe/İngilizce özet, anahtar kelimeler |
| `bolum-1-giris.md` | Problem, önem, amaç, araştırma soruları |
| `bolum-2-literatur.md` | Kuramsal çerçeve ve literatür taraması |
| `bolum-3-yontem.md` | Araştırma deseni, veri, örneklem, analiz yöntemi |
| `bolum-4-bulgular.md` | Bulgular |
| `bolum-5-tartisma.md` | Bulguların literatürle tartışılması, sınırlılıklar |
| `bolum-6-sonuc.md` | Sonuç ve öneriler |

Ek olarak:

- `ekler/` — her ek ayrı dosya (`ek-a.md`, `ek-b.md` ...)
- `tablolar/` — her tablo ayrı dosya (`tablo-01.md` ...); metinde "Tablo 1" diye atıf yapılır
- `sekiller/` — şekil dosyaları ve açıklamaları
- `kaynaklar/` — `kaynaklar.bib` (BibTeX) ve `kaynak-dogrulama.md`
- `veri/` — ham veri ve veri açıklamaları (kaynağı belirtilmeden veri konmaz)
- `birlestirilmis/` — yalnızca yazar onay verdikten sonra birleştirilmiş tam metin

Hedef dergi seçildiğinde bölüm yapısı, kelime sınırı ve atıf stili o derginin yazım kurallarına göre güncellenir. Seçilene kadar atıf stili **APA 7** kabul edilir.

## 4. Bölümler ayrı kalır, birleştirme yalnızca onayla

1. Her bölüm, ek ve tablo **kendi dosyasında** yazılır ve düzenlenir.
2. Ajan, yazar o aşamada **açıkça onay vermeden** bölümleri tek dosyada birleştirmez, bölüm dosyalarını silmez, taşımaz veya yeniden adlandırmaz.
3. Bir önceki onay sonraki birleştirmeler için geçerli değildir; her birleştirme için yeniden onay alınır.
4. Birleştirme yapıldığında çıktı `birlestirilmis/` klasörüne yazılır; bölüm dosyaları olduğu gibi kalır.

## 5. Çalışma şekli

1. Ajan bir bölüme yazmadan önce ilgili dosyayı okur; başka bölümleri yalnızca tutarlılık için okur, değiştirmez.
2. Her değişiklikten sonra yazara neyi değiştirdiğini kısaca bildirir.
3. Ajan yazarın onayı olmadan `git commit` yapmaz; `git push` işlemini **yazar kendisi** yapar.
4. Yazım dili: makale dili `konu.md` dosyasında belirtilir. Ajan yazarla Türkçe konuşur.
5. Önerilen araç akışı: bölümler Markdown ile yazılır; gerektiğinde Quarto veya Pandoc ile `kaynaklar.bib` kullanılarak Word/PDF çıktısı alınır. Bu dönüşüm de birleştirme sayılır ve onay gerektirir.
