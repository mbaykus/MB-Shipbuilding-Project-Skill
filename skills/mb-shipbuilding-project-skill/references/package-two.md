# Package 2 / Paket 2

## Contracts and claims / Sözleşme ve talepler

`mb claims` — “Which notices and guarantees need action this week?” Reuse authorized registers 12 and 13. Link a claim to a correspondence ID using Notice ID. Report each obligation once, earliest disputed dates first, with owner, clause, evidence, action and remaining calendar days. Separate requested and decision-backed extensions from schedule impact. Keep commercial amounts restricted. Do not send letters, alter delivery, declare rights lost or renew guarantees.

`mb claims` — “Bu hafta hangi ihbar ve teminatlara işlem gerekiyor?” Yetki kapsamındaki 12 ve 13 kayıtlarını kullan. Talebi Notice ID ile yazışmaya bağla. Aynı yükümlülüğü bir kez göster. Çelişkili tarihlerde erken olanı öne al. Sorumlu, madde, kanıt, işlem ve kalan takvim gününü belirt. Talep edilen ve karara bağlanan süreleri program etkisinden ayrı tut. Ticari tutarları koru. İhbar gönderme, teslimi değiştirme, hak kaybı ilan etme veya teminat yenileme.

`python3 tools/claims.py path/to/nb-tracker "NB-DEMO" 2028-03-01`

Use the exact charter hull and yard. For calendar days enter Clause, Trigger date, Notice days and Counting. Include counts the trigger as day one. Exclude starts the next day. For business days, time zones or special service rules use a reviewed Notice deadline and leave Counting blank. Confirm recipient, method and time against the contract. Service date needs Service proof. Granted EOT requires Decision ref. Renew by and Guarantee expiry are independent of Warranty end. Check status, including historical closed rows. This is a review aid only.

00 kaydındaki tekne ve tersane değerini aynen kullanın. Takvim günü hesabında maddeyi, başlangıcı, süreyi ve sayım yöntemini girin. Include başlangıcı ilk gün sayar. Exclude ertesi gün başlar. İş günü, saat dilimi veya özel tebliğ koşullarında doğrulanmış Notice deadline girip Counting alanını boş bırakın. Muhatap, yöntem ve saati sözleşmeden doğrulayın. Tebliğ için kanıt, verilen süre için karar referansı gerekir. Teminat yenileme ve bitişini garanti sonundan ayrı tutun. Kapalı geçmiş kayıtların durumunu kontrol edin. Çıktı yalnızca inceleme desteğidir.

Apply choices.md to both workflows. Reuse clear answers. For unresolved items offer single choice for counting, multiple IDs for scope, Other / Your note and text fallback such as A+C with a note. Never use defaults for evidence or approval.

İki iş akışında choices.md geçerlidir. Açık yanıtı tekrar sorma. Belirsizlikte sayım için tekli, kapsam için çoklu seçim, Diğer / Notunuz ve A+C ile not gibi metin alternatifi sun. Kanıt ve onay varsayma.
