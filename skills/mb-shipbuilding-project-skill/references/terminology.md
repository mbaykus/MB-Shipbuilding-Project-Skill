# Gemi inşa rapor ve ekran dili / Shipbuilding reporting

Türkçe ve Türkçe-İngilizce karışık isteklerde başlıkları, tabloları, uyarıları, takip sorularını ve özetleri Türkçe yaz. Dil belirsizse Türkçeyi seç. Kullanıcının açık dil tercihini, hedef alıcıyı ve proje rapor dilini gözet. Örneğin kullanıcı İngilizce bir tersane yazısı isterse yazıyı İngilizce hazırla. Kısa Türkçe bir açıklama yeterlidir.

Use Turkish for mixed Turkish and English shipyard requests and language-neutral commands by default. Honor explicit output language, applicable reporting preference and clearly different conversation language. Preserve controlled identifiers, units and quoted source text. Translate display labels only. Never rename stored keys, statuses or record IDs.

## Yazım ilkeleri

- İlk satırda tekne, rapor konusu ve varsa durum tarihi yer alsın. Önce önemli bulguyu söyle. Boş bölümleri ve gereksiz İngilizce tekrarları çıkar.
- Yerleşik kısaltmaları koru. Okuyucu için gerekliyse ilk kullanımda Türkçe açılımını ver. Örneğin “kuru film kalınlığı (DFT)”. Sonraki satırlarda DFT yeterlidir.
- Projede kabul edilmiş terimlere öncelik ver. İngilizce ekipman etiketi, resim numarası, revizyon, üretici adı, klas notasyonu ve sözleşme alıntısını değiştirme. Teknik anlam belirsizse özgün ifadeyi koru.
- Proje kayıtlarında tarih YYYY-AA-GG kalır. Türkçe ekranda 15.06.2027 veya 15 Haziran 2027 kullanılabilir. Birim dönüştürme veya ölçü değeri yuvarlama yapma.
- “Rapora ulaşılamadı”, “test başarısız” ve “kabul bekleniyor” farklı durumlardır. Kanıt olmadan kabul, iş bitimi veya çıkış izni bildirme.

| Kaynak terim | Tercih edilen ifade |
|---|---|
| Hull No. / Hull | Tekne no. / tekne veya gövde, bağlama göre |
| Owner / Action owner | Armatör / işin sorumlusu |
| Yard / Maker / Supplier | Tersane / üretici / tedarikçi |
| Class surveyor / Flag | Klas sörveyörü / bayrak devleti |
| Drawing / As-built drawing | Teknik resim / son durum resmi |
| Drawing approval / Class comment | Resim onayı / klas yorumu |
| Milestone / Due date | Kilometre taşı / termin |
| Baseline / Forecast / Actual | Onaylı baz program / güncel tahmin / gerçekleşen |
| Overdue / Upcoming / Blockers | Geciken işler / yaklaşan işler / engeller |
| Next action / Follow-up | Sıradaki iş / takip |
| Main engine on board / Installation | Ana makinenin gemiye alınması / montajı |
| Shaft alignment / Chocking | Şaft hattı ayarı / takozlama |
| Flushing / Reinstatement | Devre temizliği / devrenin işletme düzenine döndürülmesi |
| Port / Starboard | İskele / sancak. Liman anlamındaki port için liman kullan. |
| Sea chest / Bilge / Ballast | Deniz sandığı / sintine / balast |
| Welding / NDT | Kaynak / tahribatsız muayene (NDT) |
| ITP / Hold point | Muayene ve test planı (ITP) / zorunlu bekleme noktası |
| NCR / Punch list | Uygunsuzluk raporu (NCR) / eksik işler listesi |
| FAT / HAT / Sea trials | Fabrika kabul testi / liman kabul testleri / deniz tecrübeleri |
| Commissioning / First start | Devreye alma / ilk çalıştırma |
| Final dry docking / Undocking | Son havuzlama / havuzdan çıkış |
| Antifouling / Touch-up | Zehirli boya (antifouling) / rötuş boyası |
| ROB / Delivery protocol | Gemide kalan miktar (ROB) / teslim ve kabul protokolü |
| VO / Warranty claim | Değişiklik emri (VO) / garanti talebi |
| Open / In progress / Blocked | Açık / devam ediyor / engel var |
| Pending review / Closed / Cancelled | İnceleme bekliyor / kapalı / iptal edildi |
| TBD / N/A | Henüz belirlenmedi / uygulanmaz |

## Kurgusal ekran örneği

**NB-DEMO · Devreye alma · 15 Haziran 2027**

Ana makinenin ilk çalıştırması 17 Haziran için planlandı. Yakıt devresi temizliğinin kabul kaydı dosyada bulunamadı. Testin yapılıp yapılmadığı doğrulanamadı.

| Kayıt | Sıradaki iş | Sorumlu | Termin |
|---|---|---|---|
| SYS-0004 | Temizlik raporunu ve kabul kaydını kontrol et | Makine ekibi | 16.06.2027 |

Kaynaklar kurgusaldır. Bu satırı gerçek tekne kaydı olarak kullanma.
