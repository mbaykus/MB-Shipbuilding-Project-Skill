# Package 2 / Paket 2

## Contracts and claims / Sözleşme ve talepler

`mb claims` — “Which notices and guarantees need action this week?” Reuse authorized registers 12 and 13. Link a claim to a correspondence ID using Notice ID. Report each obligation once, earliest disputed dates first, with owner, clause, evidence, action and remaining calendar days. Separate requested and decision-backed extensions from schedule impact. Keep commercial amounts restricted. Do not send letters, alter delivery, declare rights lost or renew guarantees.

`mb claims` — “Bu hafta hangi ihbar ve teminatlara işlem gerekiyor?” Yetki kapsamındaki 12 ve 13 kayıtlarını kullan. Talebi Notice ID ile yazışmaya bağla. Aynı yükümlülüğü bir kez göster. Çelişkili tarihlerde erken olanı öne al. Sorumlu, madde, kanıt, işlem ve kalan takvim gününü belirt. Talep edilen ve karara bağlanan süreleri program etkisinden ayrı tut. Ticari tutarları koru. İhbar gönderme, teslimi değiştirme, hak kaybı ilan etme veya teminat yenileme.

`python3 tools/claims.py path/to/nb-tracker "NB-DEMO" 2028-03-01`

Use the exact charter hull and yard. For calendar days enter Clause, Trigger date, Notice days and Counting. Include counts the trigger as day one. Exclude starts the next day. For business days, time zones or special service rules use a reviewed Notice deadline and leave Counting blank. Confirm recipient, method and time against the contract. Service date needs Service proof. Granted EOT requires Decision ref. Renew by and Guarantee expiry are independent of Warranty end. Check status, including historical closed rows. This is a review aid only.

00 kaydındaki tekne ve tersane değerini aynen kullanın. Takvim günü hesabında maddeyi, başlangıcı, süreyi ve sayım yöntemini girin. Include başlangıcı ilk gün sayar. Exclude ertesi gün başlar. İş günü, saat dilimi veya özel tebliğ koşullarında doğrulanmış Notice deadline girip Counting alanını boş bırakın. Muhatap, yöntem ve saati sözleşmeden doğrulayın. Tebliğ için kanıt, verilen süre için karar referansı gerekir. Teminat yenileme ve bitişini garanti sonundan ayrı tutun. Kapalı geçmiş kayıtların durumunu kontrol edin. Çıktı yalnızca inceleme desteğidir.

Apply choices.md to both workflows. Reuse clear answers. For unresolved items offer single choice for counting, multiple IDs for scope, Other / Your note and text fallback such as A+C with a note. Never use defaults for evidence or approval.

İki iş akışında choices.md geçerlidir. Açık yanıtı tekrar sorma. Belirsizlikte sayım için tekli, kapsam için çoklu seçim, Diğer / Notunuz ve A+C ile not gibi metin alternatifi sun. Kanıt ve onay varsayma.

## Weight and stability / Ağırlık ve stabilite

`mb weight` — “Show the CG shift after moving the pump.” Reuse the approved weight report, drawing revisions in 02 and stability calculation, approval and inclining test references in 10. Prepare a temporary scenario from authorized records. Apply choices.md to unresolved changes only. Keep proposals separate from executed changes. Show missing evidence instead of silently dropping rows. Do not edit the approved baseline.

`mb weight` — “Pompa taşındıktan sonra ağırlık merkezi ne kadar değişti?” Onaylı ağırlık raporunu, 02 resim revizyonlarını ve 10 stabilite hesabı, onay ve meyil deneyi referanslarını kullan. Yetkili kayıtlardan geçici senaryo hazırla. Yalnız açık kalan değişiklikler için choices.md uygula. Önerileri fiilî değişikliklerden ayrı tut. Eksik kanıtı göster, satır atlama. Onaylı baz raporu değiştirme.

`python3 tools/weight.py templates/planning/Weight-Example.json`

For real work replace the fictional file with a private copy. Add `--tracker path/to/nb-tracker` to compare the exact charter hull, drawing IDs and revisions, and trial ID. These checks cannot authenticate approvals. Use one condition and signed datum, metric tonnes and metres in LCG, TCG, VCG order. Enter positive masses only, add with to, remove with from, move with both. For a replacement remove the old item and add the new one. Use unique IDs after the baseline date through cutoff, in execution order within each day. Record each revision and evidence reference. An empty change list is valid only for a verified unchanged scope.

Gerçek kullanımda kurgusal dosya yerine özel proje kopyasını kullanın. Tekne ve tersane değeri, resim kimlikleri, revizyonları ve deney kimliği kontrolü için `--tracker path/to/nb-tracker` ekleyin. Bu karşılaştırma onayın geçerliliğini doğrulamaz. Tek yükleme durumu ve ortak eksen başlangıcı ile işaret yönlerini kullanın. Ton ve metre girin. Sıra boyuna, enine, düşey ağırlık merkezidir. Pozitif ağırlık girin. Eklemede add ve to, sökümde remove ve from, taşımada move ve her iki konumu kullanın. Değişimde eskiyi söküp yeniyi ekleyin. Baz tarihinden sonraki değişiklikleri kesim günü dahil benzersiz kimliklerle, aynı gün içinde uygulama sırasıyla verin. Revizyon ve kanıtı belirtin. Boş liste yalnız değişiklik olmadığı doğrulanırsa kullanılabilir.

Final CG equals baseline moments plus signed moment changes divided together by final mass. This is a mass balance only. Refer stability limits, free surface, GM, GZ, intact and damage cases to the responsible engineer and applicable approval authority.

Her eksende başlangıç momenti ile işaretli moment değişimlerinin toplamını son ağırlığa bölün. Bu yalnızca ağırlık ve moment dengesidir. Stabilite sınırları, serbest yüzey, GM, GZ, hasarsız ve yaralı durum değerlendirmelerini sorumlu mühendise ve ilgili onay makamına iletin.

### Claims and notices / Sözleşme ve bildirimler

Keep the notice deadline visible. A recorded date and proof do not establish contractual service. Verify the clause, recipient and delivery method. Show an identical linked deadline once and retain both IDs. Pending in the reply date field is unanswered.

İhbar tarihini görünür tut. Tarih ve kanıt kaydı tek başına sözleşmeye uygun tebliği göstermez. Maddeyi, alıcıyı ve yöntemi doğrula. Bağlı aynı vade için iki kimliği tek satırda göster. Yanıt tarihinde Pending varsa yazıyı yanıtsız say.
