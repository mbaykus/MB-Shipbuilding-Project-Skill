# MB Shipbuilding Project Skill · Frequently asked questions / Sık sorulan sorular · v1.47.1

[Home / Ana sayfa](../README.md) · [User guide / Kullanım kılavuzu](USER-GUIDE.md) · [FAQ / SSS](FAQ.md)

[Short chats / Kısa sohbetler](UNIVERSAL.md#one-topic) · [Excel checks / Excel kontrolleri](USER-GUIDE.md#excel-checks)

### 1. Do I need programming experience?

No. Ask “Show overdue class comments and owners.” Python is optional for offline profile previews.

### 1. Yazılım bilmem gerekiyor mu?

Hayır. Kurulumdan sonra “Bu hafta geciken klas yorumlarını sorumlularıyla göster” diye yazabilirsiniz. Python yalnızca isteğe bağlı çevrimdışı profil önizlemesinde gerekir.

### 2. What do I enter first?

Use the [guided intake](USER-GUIDE.md#guided-intake). P0 covers hull, folder and edit scope. Your role is optional. Related choices can be answered together.

### 2. İlk olarak hangi bilgileri vermeliyim?

[Adım adım bilgi girişi](KULLANIM-KILAVUZU.md#adım-adım-bilgi-girişi) bölümündeki istemi kullanın. P0’da tekne, çalışma klasörü ve düzenleme kapsamı netleşir. Rol isteğe bağlıdır. İlgili seçimleri birlikte yanıtlayabilirsiniz. Bu yöntem sohbet üzerinden uygulanır.

### 3. What if I do not know an answer?

Say “unknown” for TBD or “skip” to keep it pending. Explain N/A. Stay in draft mode with unresolved P0 items. Defer payment decisions until you have evidence.

### 3. Bir bilgiyi bilmiyorsam ne olur?

“Bilmiyorum” deyin. Ajan TBD kaydeder. “Geç” derseniz soru beklemede kalır. N/A yalnızca uygulanmayan konular içindir. P0 eksikken taslak hazırlayın. Ödeme belgesi eksikse ödeme kararı vermeyin.

### 4. Is P0 a safety classification?

No. These are intake priorities. Use the project quality plan for defect severity and delivery blockers.

### 4. P0 bir emniyet sınıfı mı?

Hayır. Bu kılavuzdaki P0, kayıt açmadan önce gereken bilgiyi gösterir. NCR ve teslim engellerini proje kalite planına göre sınıflandırın.

### 5. Is engine boarding always a milestone?

Check the contract, payment schedule and approved programme. If only an activity, track it in 06. See [milestones](USER-GUIDE.md#milestones).

### 5. Ana makinenin gemiye alınması her zaman milestone mu?

Hayır. Sözleşmeyi, ödeme planını ve onaylı iş programını inceleyin. Sadece üretim faaliyeti ise 06’da izleyebilirsiniz. [Örnek](KULLANIM-KILAVUZU.md#kilometre-taşları)

### 6. Can I hide budget and procurement?

Yes. Ask “Hide 04 and 12 for this chat” or explicitly save a shared project default. Critical dependencies remain visible without prices. Restrict file permissions separately. See [modules](USER-GUIDE.md#modules).

### 6. Bütçe ve satın almayı gizleyebilir miyim?

Evet. “Bu sohbette 04 ve 12’yi gizle” deyin veya açıkça proje ayarı olarak kaydedin. Kritik bağlantılar fiyat açıklanmadan gösterilir. Dosya yetkilerini ayrıca sınırlayın. [Modüller](KULLANIM-KILAVUZU.md#modüller)

### 7. Can I validate a custom field?

Yes. Define its type and allowed values. Ask `mb fields check` to identify inconsistencies. Archiving preserves prior values. See [custom fields](USER-GUIDE.md#custom-fields).

### 7. Özel alan değerlerini denetleyebilir miyim?

Evet. Türü ve izinli değerleri belirtin. Tutarsızlıkları görmek için `mb fields check` isteyin. Arşivleme eski değerleri korur. [Özel alanlar](KULLANIM-KILAVUZU.md#özel-alanlar)

### 8. Can I combine profiles?

Yes. Try `mb profile preview 10 11`. Confirm common equipment boundaries before saving the full selection with `mb profile apply 10 11`.

### 8. Birden fazla gemi tipi seçebilir miyim?

Evet. Önce `mb profile preview 10 11` deneyin. Ortak kontrolün aynı ekipmanı kapsadığını doğrulayın. Kaydetmek için tam seçimle `mb profile apply 10 11` kullanın.

### 9. Where is memory and how do I continue?

Look in the private nb-tracker/memory folder. Run checkpoint after manual edits and resume in the next session. Retain draft questions separately and ask to continue at the first pending answer.

### 9. Proje hafızası nerede? Yarım kalan girişe nasıl dönerim?

Hafıza özel çalışma kopyasındaki nb-tracker/memory altında bulunur. Elle düzenlemeden sonra checkpoint kullanın. Sonraki oturumda resume çalıştırın. Taslakta kalan soru listesini ayrıca saklayıp “İlk bekleyen sorudan devam et” deyin.

### 10. Why is the skill or template missing?

Check that the assistant can read MB-Universal.txt or the full skill folder. If project instructions are not discovered automatically, point to SKILL.md directly.

### 10. Komut görünmüyor veya şablon bulunamıyor. Ne yapmalıyım?

Asistanın MB-Universal.txt veya beceri klasörünün tamamını okuyabildiğini kontrol edin. Talimatlar kendiliğinden bulunmazsa doğrudan SKILL.md dosyasını gösterin.

### 11. How do I upgrade safely?

Back up the private project. Replace only the installed skill directory. Keep working records intact and run review.

### 11. Güncelleme sırasında proje verilerimi nasıl korurum?

Özel klasörünüzü yedekleyin. Yalnızca kurulu beceri klasörünü güncelleyin. Eski çalışma kayıtlarının üzerine boş şablonları kopyalamayın. Güncelleme sonrası review çalıştırın.

### 12. Should project records go on public GitHub?

No. Keep private records outside the public repository. Check AI retention settings and sharing permissions. See [licensing](../LICENSING.md) and [safety](../DISCLAIMER.md).

### 12. Gerçek belgeleri veya ticari kayıtları GitHub’a koymalı mıyım?

Hayır. Özel kayıtları açık depodan ayrı tutun. AI sağlayıcısının saklama ayarlarını ve paylaşım izinlerini kontrol edin. [Lisans](../LICENSING.md) ve [emniyet](../DISCLAIMER.md) belgelerine bakın.

### 13. Can I upload a partially completed workbook?

Yes. Use the [blank workbook](../templates/intake/MB-Form.xlsx). Flag unknowns and request a draft. No automatic import or access grant occurs.

### 13. Formu eksik doldurup gönderebilir miyim?

Evet. [Boş formda](../templates/intake/MB-Form.xlsx) eksikleri Bilinmiyor olarak işaretleyip taslak isteyin. Dosyayı yüklemek otomatik kayıt veya yetki vermez.

### 14. Must I complete all 81 activities?

No. Ask “What comes next?” Only relevant records are reviewed.

### 14. 81 faaliyeti tek tek dolduracak mıyım?

Hayır. “Sırada ne var?” demeniz yeterli. Ajan mevcut kayıtlardan ilgili işleri seçer.

### 15. Do I need a docking checklist for every project?

No. Ask “What blocks delivery?” A documented exclusion skips dock-only checks. Unknown scope is flagged once. Independent obligations still apply.

### 15. Her projede havuz listesi dolduracak mıyım?

Hayır. “Teslimi ne engelliyor?” diye sorun. Belgeli kapsam dışı işlerde havuza özgü kontroller atlanır. Belirsiz kapsam tek başlıkta gösterilir. Bağımsız yükümlülükler korunur.

### 16. Can I switch from ChatGPT to Gemini or another assistant?

Yes. Bring the guide, a checkpoint and current records. [See the handover example](UNIVERSAL.md#english).

### 16. ChatGPT’den Gemini’ye veya başka bir asistana geçebilir miyim?

Evet. Rehberi, devir özetini ve güncel kayıtları taşıyın. [Devir örneği](UNIVERSAL.md#türkçe).

### 17. Do I need to pick a role?

No. Use ordinary language, combine jobs or request a one-off perspective. Use `mb role reset` to clear it.

### 17. Rol seçmek zorunda mıyım?

Hayır. Görevinizi kendi sözlerinizle anlatabilir, birden fazla görev belirtebilir veya yalnızca bir rapor için rol isteyebilirsiniz. Genel anlatıma dönmek için `mb role reset` yazın.

### 18. Does my degree determine my project duties?

No. A naval architect can handle piping design or class surveys. State the actual assignment if useful. “Piping” alone is enough for a piping focus. No access or acceptance rights follow from these statements.

### 18. Gemi inşa mühendisi olduğumu söylersem bana otomatik hesap veya onay görevi atanır mı?

Hayır. Tasarım, saha veya klas görevlerinizi isterseniz tek cümleyle belirtin. “Borucuyum” demek boru işlerini öne çıkarmak için yeterlidir. Görev tanımı erişim veya kabul yetkisi vermez.

### 19. Is P0-03 required to start?

No. It is the first personalization input. Enter one sentence in Form!C7 or chat. A blank profile means general help. Excluding prices leaves relevant deadlines and critical obligations in scope. Use `mb role reset` to clear your preferences.

### 19. P0-03 öncelikliyse doldurmak zorunda mıyım?

Hayır. Kişiselleştirme için ilk bakılan bilgidir. Form!C7 hücresine veya sohbete tek cümle yazın. Boşsa genel yardım alırsınız. Fiyatları hariç tutmak kritik yükümlülükleri ve ilgili tarihleri kaldırmaz. Tercihleri temizlemek için `mb role reset` yazın.

### 20. Can I mix languages?

Yes. Mixed Turkish-English prompts default to Turkish. Ask for English when required. See the [roadmap](../ROADMAP.md) for planned features.

### 20. Türkçe ve İngilizce terimleri birlikte kullanabilir miyim?

Evet. Örneğin “FAT sonrası punch list açıklarını göster” isteğine Türkçe yanıt verilir. İngilizce rapor da isteyebilirsiniz. [Yol haritası](../ROADMAP.md) her sürümde güncellenir.

### 21. Do I need a file every day?

No. Enter work once in the [weekly plan](USER-GUIDE.md#weekly-plan). “What is on today?” reads it with accessible records. Reminders are drafts on request.

### 21. Her gün yeni dosya doldurmam gerekiyor mu?

Hayır. [Haftalık plana](KULLANIM-KILAVUZU.md#haftalık-plan) bir kez iş girin. “Bugün ne var?” aynı planı ve erişilebilir kayıtları okur. Hatırlatma ancak istediğinizde taslak olarak hazırlanır.

### 22. What happens to unfinished work and the original deadline?

Say “Carry the remaining work on WP-0001 into next week and save.” The original row and due date stay intact. Only the balance becomes the next target. In read-only chat save the proposed row yourself.

### 22. Hafta bitince kalan iş ve eski termin ne oluyor?

“WP-0001 kalanını gelecek haftaya aktar ve kaydet” deyin. Önceki satır ve ilk termin korunur. Yeni haftada yalnızca kalan miktar hedeflenir. Yazma erişimi yoksa satırı kendiniz kaydedebilirsiniz.

### 23. Do I need a settings file?

No. [Settings](USER-GUIDE.md#settings) reuse available information. “Use English for this report” creates no permanent entry. Personal choices stay out of shared files.

### 23. Ayar dosyası açmak zorunlu mu?

Hayır. [Ayarlar](KULLANIM-KILAVUZU.md#ayarlar) mevcut bilgilerle çalışır. “Bu raporu İngilizce ver” kalıcı kayıt oluşturmaz. Kişisel seçimler ortak dosyaya yazılmaz.

### 24. How do reset and undo differ?

Reset removes a selected override and uses the inherited value. Undo reverses a recorded change unless later edits conflict. Both retain history.

### 24. Sıfırlama ile geri alma arasında ne fark var?

Sıfırlama seçili tercihi kaldırır ve altındaki geçerli değeri kullanır. Geri alma önceki işlemin etkisini tersine çevirir. Aynı alan sonradan değiştiyse işlem durur. Geçmiş korunur.

### 25. Is engine boarding always a milestone?

No. [Preview the impact](USER-GUIDE.md#milestones) against the contract, payments and approved schedule. Where discretionary, track boarding as an activity in 06.

### 25. Ana makinenin gemiye alınması her projede kilometre taşı mı?

Hayır. [Kilometre taşı önizlemesi](KULLANIM-KILAVUZU.md#kilometre-taşları) ile bu teknenin sözleşmesini, ödeme koşullarını ve programını kontrol edin. Uygunsa iş 06’da faaliyet olarak izlenebilir.

### 26. Does changing a selection erase dates?

No. Existing IDs and dates remain traceable and the activity stays tracked. Repeating the same choice adds no duplicate entry.

### 26. Seçimi kaldırırsam eski tarihler silinir mi?

Hayır. Mevcut numara ve tarihler korunur. Faaliyetin takibi sürer. Aynı seçimi tekrar kaydetmek ikinci bir kayıt oluşturmaz.

### 27. Do I need to complete an approval matrix?

No. Ask [who owes a decision](USER-GUIDE.md#workflows-and-approvals) with the available records. Save an optional matrix only for reusable rules.

### 27. Onay matrisi doldurmak zorunda mıyım?

Hayır. Mevcut kayıtlarla [kimden karar beklendiğini](KULLANIM-KILAVUZU.md#onaylar-tr) sorun. Tekrar kullanacağınız kurallar için isteğe bağlı matris kaydedin.

### 28. Does a reply clear a hold point?

No. Check the applicable ITP step and documented release by the authorized party. An inspection request produces an unsent draft.

### 28. Gelen yanıt bekleme noktasını kaldırır mı?

Hayır. İlgili ITP adımını ve yetkili tarafın belgeli devam iznini kontrol edin. Muayene çağrısı isteği yalnızca gönderilmemiş taslak oluşturur.

### 29. Can I resume after a partial import?

Yes. Supply the latest workbook, tracker and any saved handover. Use `mb intake resume`. Recheck changed rows before approving them again. A blank value never erases an existing entry.

### 29. Yarım kalan aktarıma devam edebilir miyim?

Evet. Güncel formu, takip dosyalarını ve varsa devir özetini verip `mb intake resume` isteyin. Değişen satırları tekrar onaylamadan önce inceleyin. Boş değer mevcut kaydı silmez.

### 30. Can I use my yard’s spreadsheet?

Ask for a proposed column mapping in chat. The optional local tool reads only the standard MB workbook. The fictional example is always read-only. See [import and resume](USER-GUIDE.md#import-and-resume).

### 30. Tersanemin Excel tablosunu kullanabilir miyim?

Sohbette sütun eşleştirme taslağı isteyin. İsteğe bağlı yerel araç yalnız standart MB formunu okur. Kurgusal örnek her zaman salt okunurdur. [Aktarım ve devam](KULLANIM-KILAVUZU.md#aktarım-ve-devam)

### 31. How do I avoid conflicts with other skills?

Start short commands with `mb`. Use `mb help` for examples. If another assistant also uses this prefix, name MB Shipbuilding Project Skill explicitly. A clear request such as “List open hull inspections” still works.

### 31. Diğer skill’lerle komut karışıklığını nasıl önlerim?

Kısa komutlara `mb` ile başlayın. Örnekler için `mb help` yazın. Başka bir araç da bu ön eki kullanıyorsa MB Shipbuilding Project Skill adını açıkça belirtin. “Açık tekne yapı muayenelerini listele” gibi doğal dil taleplerini de kullanabilirsiniz.

### 32. Can I review a scan or part of a contract?

Yes, within the assistant’s reading capabilities. Check the coverage summary. Supply only missing relevant pages as readable text if needed. An unread annex can change a finding.

### 32. Taranmış belge veya sözleşmenin bir bölümünü inceleyebilir miyim?

Evet, asistanın okuyabildiği ölçüde. Kapsam özetini kontrol edin. Gerekirse yalnızca ilgili eksik sayfaları okunabilir biçimde verin. Okunamayan bir ek sonucu değiştirebilir.

### 33. Does a discrepancy automatically change the schedule or create an NCR?

No. [Review the evidence](USER-GUIDE.md#document-review) and select the proposed entries. Approval and notice requirements remain in force. A draft in chat does not update files.

### 33. Her fark iş programını değiştirir veya NCR açar mı?

Hayır. [Dayanakları inceleyip](USER-GUIDE.md#document-review) kaydedilecek önerileri seçin. Onay ve bildirim kuralları geçerliliğini korur. Sohbetteki taslak dosyaları değiştirmez.

### 34. Does a new revision replace the approved drawing?

Add a separate row. Change the in-use flag only with release evidence. Unknown upload dates remain blank.

### 34. Yeni revizyon onaylı resmin yerini alır mı?

Yeni revizyona ayrı satır açın. Geçerlilik alanını yalnızca yetkili yayın dayanağıyla değiştirin. Bilinmeyen yükleme tarihini boş bırakın.

### 35. Must I reorganize the yard archive?

Reuse existing paths and preview only needed folders.

### 35. Tersane arşivini değiştirmem gerekir mi?

Mevcut yolları koruyup yalnızca gereken klasörleri önerin.

### 36. Will matching files disappear?

Compare names and SHA-256 locally. Keep both originals.

### 36. Mükerrer dosya silinir mi?

Ad ve SHA-256 değerlerini yerelde karşılaştırın. İki asıl dosyayı da koruyun.

### 37. Is every missing manual overdue?

Check the PO and due trigger before marking it missing.

### 37. Her bulunamayan el kitabı gecikmiş midir?

Eksik saymadan önce sipariş ve termin koşulunu kontrol edin.

### 38. Can the newest file authorize production?

Verify the release scope, hold points and distribution first.

### 38. Son gelen resim imalat izni verir mi?

Önce yayın kapsamını, bekleme noktalarını ve dağıtımı doğrulayın.

### 39. Does a reply close an action?

Keep it open until disposition is evidenced.

### 39. Yanıt geldiğinde iş kapanır mı?

Sonuç kanıtlanana kadar açık tutun.

### 40. Can the register confirm a torque value?

Check the applicable maker procedure and cite the exact conditions.

### 40. Tablo sıkma torkunu doğrular mı?

Geçerli maker prosedürünü ve uygulama koşullarını kontrol edin.

### 41. Does a photo close an NCR?

Pair the images and check the signed disposition.

### 41. Fotoğraf NCR kapatır mı?

Görüntüleri eşleştirin ve imzalı kararı kontrol edin.

### 42. Is a staged copy final delivery?

Check omissions and obtain acceptance before distribution.

### 42. Hazırlık klasörü nihai teslim midir?

Dağıtımdan önce eksikleri kontrol edip kabul alın.

### 43. Does an access label grant permission?

Confirm actual rights and restrict the report to the intended audience.

### 43. Erişim etiketi yetki verir mi?

Gerçek yetkiyi doğrulayın ve raporu izinli alıcılarla sınırlayın.

### 44. Why can I only pick one answer in chat?

Use the offline form or send all selections in one message. Clear requests skip the form.

### 44. Sohbette neden tek seçenek işaretleyebiliyorum?

Çevrimdışı formu kullanın veya tüm seçimleri tek mesajda gönderin. Bilgi yeterliyse form açılmaz.

### 45. Keep our yard layout and reporting format.

Use `mb templates save`. Extract only selected definitions into a private COMPANY-TEMPLATE draft.

### 45. Tersane klasörlerini ve rapor biçimini sakla.

`mb templates save` kullanın. Yalnızca seçilen tanımları özel COMPANY-TEMPLATE taslağına çıkar.

### 46. Prepare NB-026 from NB-025 without maker data.

Use `mb sister`. Verify both hulls independently and keep the source read-only.

### 46. NB-025 üzerinden NB-026 için maker verisi olmadan taslak hazırla.

`mb sister` kullanın. İki tekneyi ayrı doğrula ve kaynağı salt okunur tut.

### 47. Only the main engine and BWTS change.

Use `mb sister compare`. Accept both changes without reopening the form.

### 47. Yalnızca ana makine ve BWTS değişiyor.

`mb sister compare` kullanın. İki değişikliği form açmadan al.

### 48. Estimate block assembly from the previous hull.

Use `mb sister schedule`. Show planned versus actual working days for comparable work.

### 48. Önceki tekneye göre blok montaj süresini tahmin et.

`mb sister schedule` kullanın. Eşdeğer işlerin planlanan ve gerçekleşen iş günlerini göster.

### 49. What should we check before engine seating?

Use `mb lessons`. Filter authorized LESSONS_LEARNED by phase, cause and relevant equipment.

### 49. Ana makine oturtma öncesi nelere dikkat edelim?

`mb lessons` kullanın. Yetkili LESSONS_LEARNED kaydını aşama, neden ve ekipmana göre süz.

### 50. Which hulls need a review after GA R05?

Use `mb sister documents`. Link a controlled master to each authorized hull by document ID and pinned revision.

### 50. GA R05 sonrası hangi tekneler incelenmeli?

`mb sister documents` kullanın. Ortak belgeyi yetkili teknelere belge kodu ve sabit revizyonla bağla.

### 51. Keep my Turkish reporting style.

Use `mb templates personal`. Store only explicitly requested presentation preferences in a private PERSONAL-TEMPLATE.

### 51. Türkçe raporlama tercihimi koru.

`mb templates personal` kullanın. Yalnız istenen sunum tercihlerini özel PERSONAL-TEMPLATE içinde sakla.

### 52. Show changes from 1.1 to 1.2.

Use `mb templates history`. Pin the adopted template revision for each hull.

### 52. 1.1 ile 1.2 arasındaki farkları göster.

`mb templates history` kullanın. Teknenin kullandığı şablon sürümünü sabitle.

### 53. Show the work breakdown for NB-026.

Use `mb wbs`. Build a hull-specific tree using stable text codes and explicit parents.

### 53. NB-026 iş kırılımını göster.

`mb wbs` kullanın. Sabit metin kodları ve açık üst kodlarla tekneye özgü ağaç kur.

### 54. Show open B12 engine room work.

Use `mb wbs area`. Filter block, zone and space independently.

### 54. B12 makine dairesindeki açık işleri göster.

`mb wbs area` kullanın. Blok, bölge ve mahali ayrı süz.

### 55. Which blocks carry cooling lines?

Use `mb wbs system`. Link subsystem to its parent system across all locations.

### 55. Soğutma hatları hangi bloklardan geçiyor?

`mb wbs system` kullanın. Alt sistemi tüm mahallerde ana sisteme bağla.

### 56. Where is P-001 used?

Use `mb wbs tag`. Use hull and equipment tag together as the asset key.

### 56. P-001 hangi işlerde kullanılıyor?

`mb wbs tag` kullanın. Varlık anahtarı olarak tekne ile ekipman kodunu birlikte kullan.

### 57. Show B12 piping packages by owner.

Use `mb wbs packages`. Use a unique package ID per executable work item.

### 57. B12 boru iş paketlerini sorumluya göre göster.

`mb wbs packages` kullanın. Her uygulanabilir iş için benzersiz paket kodu kullan.

### 58. What blocks first start?

Use `mb wbs interfaces`. Trace direct and upstream predecessor packages across disciplines.

### 58. İlk çalıştırmayı ne engelliyor?

`mb wbs interfaces` kullanın. Disiplinler arası doğrudan ve dolaylı öncülleri izle.

### 59. Keep yard code 001-A.

Use `mb wbs map`. Keep the original local code and its revision in private mapping records.

### 59. Tersane kodu 001-A olarak kalsın.

`mb wbs map` kullanın. Özgün tersane kodunu ve sürümünü özel eşleştirmede koru.

### 60. Check my WBS spreadsheet.

Use `mb wbs import`. Read only the WBS sheet and compare validated rows with existing project codes.

### 60. İş kırılımı tablomu kontrol et.

`mb wbs import` kullanın. Yalnızca WBS sayfasını oku ve doğrulanan satırları proje kodlarıyla karşılaştır.

### 61. What risks affect NB-026?

Use `mb risks`. Use the existing 00 risk register as the sole decision log for risks.

### 61. NB-026 için hangi riskler var?

`mb risks` kullanın. Riskler için mevcut 00 tablosunu tek ana kayıt olarak kullan.

### 62. How significant is late shaft delivery?

Use `mb risks score`. Use the approved hull scale first.

### 62. Şaft teslim gecikmesinin önemi nedir?

`mb risks score` kullanın. Önce teknenin onaylı ölçeğini kullan.

### 63. Show open risk IDs by priority.

Use `mb risks matrix`. Group open IDs by likelihood row and impact column.

### 63. Açık riskleri önceliklerine göre göster.

`mb risks matrix` kullanın. Açık kodları olasılık satırı ve etki sütununda grupla.

### 64. How late is the forecast?

Use `mb risks schedule`. Compare baseline, forecast and actual separately against the cutoff.

### 64. Tahmin ne kadar gecikiyor?

`mb risks schedule` kullanın. Onaylı plan, tahmin ve gerçekleşmeyi rapor tarihiyle ayrı karşılaştır.

### 65. Will the generator arrive on time?

Use `mb risks supply`. Compare promised arrival with required-on-site date and actual receipt.

### 65. Jeneratör zamanında gelecek mi?

`mb risks supply` kullanın. Vaat edilen tarihi sahada ihtiyaç tarihi ve gerçek teslimle karşılaştır.

### 66. Which holds may prevent testing?

Use `mb risks technical`. Cross-check drawing release, open class comments, hold points, inspection results and NCR verification by linked ID.

### 66. Hangi bekleme noktaları testi engelleyebilir?

`mb risks technical` kullanın. İlgili kimliklerle resim yayını, açık klas yorumları, bekleme noktası, muayene ve NCR doğrulamasını kontrol et.

### 67. Which mitigations are overdue?

Use `mb risks actions`. Link each intervention to an owner, due date, trigger, fallback and evidence in 00.

### 67. Hangi risk azaltma işleri gecikti?

`mb risks actions` kullanın. Her önlemi sorumlu, termin, tetikleyici, yedek plan ve dayanakla 00 kaydına bağla.

### 68. What needs attention this week?

Use `mb risks weekly`. Show urgent holds before ranked risks and the next seven days of actions.

### 68. Bu hafta hangi işlere öncelik vermeliyim?

`mb risks weekly` kullanın. Önce acil engelleri, ardından öncelikli riskleri ve yedi günlük aksiyonları göster.

### 69. Why do physical progress and EV divided by BAC differ?

The first uses approved physical weights. The second uses budgets. Keep both bases visible to authorized readers.

### 69. Fiziksel ilerleme ile EV / BAC neden farklı?

İlki onaylı fiziksel ağırlıkları, ikincisi bütçe paylarını kullanır. Yetkili okuyucuya iki dayanağı da gösterin.

### 70. Do four extra workdays always delay delivery by four days?

No. Recalculate the network. Available float, competing branches and nonworking dates affect the result.

### 70. Dört iş günü uzayan iş teslimi dört gün geciktirir mi?

Ağı yeniden hesaplayın. Mevcut bolluk, diğer kollar ve çalışılmayan günler sonucu etkiler.

### 71. Why is the hull percentage blank for one series?

Check the missing pairs and tonnes. Each series has its own coverage. A positive acceptance without evidence is excluded. With partial data the report shows the measured scope only. A missing revised plan stays undefined. Late work uses the baseline finish when the pair has no revision. If the selected plan has dates but no usable finish, jobs without a 100% report appear under unknown delay status.

### 71. Bir seride tekne yüzdesi neden boş?

Eksik çiftleri ve tonajları kontrol edin. Her serinin kapsamı ayrıdır. Kanıtsız pozitif kabul hesaba girmez. Eksik veride yalnız hesaplanabilen kapsam gösterilir. Revize plan girilmemişse tanımsız kalır. Geciken işler listesinde revizyonu olmayan çiftin baz bitişi kullanılır. Kullanılan planda tarih girilmiş ancak geçerli bitiş yoksa %100 bildirilmeyen işler “Gecikmesi değerlendirilemeyen işler” bölümünde gösterilir.

### 72. How do I exclude a stage for one block?

**NB-DEMO · B02/ST-01** — If this stage does not apply, enter `Not applicable` or `Uygulanmaz` in `Reported %` and “No panel, plan note P-01” in `Evidence`. Leave `Accepted %` blank or repeat the marker. Leave actual dates blank. A blank row or N/A means unknown. Record the change in History. Removing work from scope can change the hull percentage without new production.

### 72. Tek bir blokta uygulanmayan kademeyi nasıl belirtirim?

**NB-DEMO · B02/ST-01** — Bu kademe uygulanmıyorsa `Reported %` hücresine `Uygulanmaz` veya `Not applicable`, `Evidence` hücresine “Panel yok, plan notu P-01” yazın. `Accepted %` boş kalsın veya aynı ifadeyi tekrarlayın. Gerçek tarihleri boş bırakın. Boş satır veya N/A, bilinmeyen veridir. Değişikliği History / Geçmiş bölümüne kaydedin. Kapsamdan çıkarma, yeni iş yapılmadan tekne yüzdesini değiştirebilir.

<a id="dashboard"></a>

## Management dashboard / Yönetim raporu

**Is 54% the whole vessel?** In the example it covers B12 assembly and piping only. The Gantt covers remaining work through delivery.

**%54 geminin tamamı mı?** Örnekte yalnız B12 montaj ve boru işlerini kapsar. Gantt teslimata kadar kalan işleri gösterir.

<a id="rules"></a>

## Class and flag applicability / Klas ve bayrak uygulanabilirliği

**Does an effective rule apply automatically?** No. A fictional keel threshold of 1 May 2026 is met by a keel laid that day, but vessel scope and written authority decisions still matter.

**Yürürlükteki kural otomatik uygulanır mı?** Hayır. Kurgusal örnekte 1 Mayıs 2026 dahil omurga eşiğini aynı gün karşılayan teknede bile kapsam ve makamın yazılı kararı incelenir.

<a id="supply"></a>

## Maker and logistics tracking / Üretici ve sevkiyat takibi

**Can an early arrival still be late for installation?** Yes. An ETA of 12 January plus three inspection days means readiness on 15 January. A 13 January installation has a two-day shortfall.

**Erken gelen ekipman montaja gecikebilir mi?** Evet. 12 Ocak varış tahminine üç günlük muayene eklenince ekipman 15 Ocak’ta hazır olur. 13 Ocak montajı için iki gün eksik kalır.

<a id="claims"></a>

## Contracts and claims / Sözleşme ve talepler

**Is dispatch enough?** Check contractual service. Two calendar days after 28 February 2028 excluding the trigger ends on 1 March. Including it gives 29 February.

**Gönderim yeterli mi?** Sözleşmedeki tebliğ koşulunu kontrol edin. 28 Şubat 2028’den itibaren iki takvim günü, ilk gün hariçse 1 Mart’ta, dahilse 29 Şubat’ta biter.

<a id="weight"></a>

## Weight and stability / Ağırlık ve stabilite

**Can CG change with zero net weight change?** Yes. The 1,000 t example shifts 50 mm forward, 10 mm to starboard and 20 mm up. Verify the revised calculation independently.

**Toplam ağırlık aynı kalınca ağırlık merkezi değişir mi?** Evet. 1.000 tonluk örnekte merkez 50 mm başa, 10 mm sancağa ve 20 mm yukarı kayar. Revize hesabı ayrıca doğrulayın.

<a id="spaces"></a>

## Tanks, blocks and spaces / Tank, blok ve mahal

**All welds are closed. Can we close the tank?** Check the complete scope. For example a reopened coating NCR or missing hold release still needs review, even with a recorded permit.

**Kaynaklar kapandı. Tankı kapatabilir miyiz?** Kapsamın tamamını kontrol edin. Örneğin yeniden açılan boya NCR’ı veya eksik bekleme noktası izni, kayıtlı bir izin olsa bile inceleme gerektirir.

<a id="handover"></a>

## System handover / Sistem teslimi

**Does a successful retest erase the failure?** No. Keep both protocols. Confirm the retest resolves the original finding, then check the signed transfer and remaining exceptions.

**Başarılı tekrar deneyi ilk başarısızlığı siler mi?** Hayır. İki protokolü de saklayın. İlk bulgunun giderildiğini doğrulayıp imzalı devir belgesini ve kalan eksikleri inceleyin.

<a id="demo"></a>

## Open source quality / Açık kaynak kalitesi

**Can I try this without project data?** Yes. The demo defaults to a temporary directory and refuses to reuse an existing destination.

**Proje verisi olmadan deneyebilir miyim?** Evet. Demo varsayılan olarak geçici klasör kullanır. Mevcut klasörün üzerine yazmaz.

<a id="commercial"></a>

## Commercial scope / Ticari kapsam

**Does paid support change the license?** No. Review delivered patches, modified network services and any separate licensing request individually. See [commercial review](../COMMERCIAL.md).

**Ücretli destek lisansı değiştirir mi?** Hayır. Verilen yamaları, değiştirilmiş ağ hizmetlerini ve ayrı lisans taleplerini tek tek inceleyin. [Ticari değerlendirme](../COMMERCIAL.md) bölümüne bakın.

<a id="qa28"></a>

## Closure evidence / Kapatma kanıtları

**Is Closed sufficient?** An unclear or failed trial still needs review. Blank lines within a table no longer hide later NCRs.

**Closed yeterli mi?** Belirsiz veya başarısız deney yine incelenir. Tablo içindeki boş satırlar sonraki NCR’ları gizlemez.

<a id="qa29"></a>

## Consistent reports / Tutarlı raporlar

**Does Pending count as evidence?** No. Check references before crediting work, service or extensions.

**Bekleniyor kanıt sayılır mı?** Hayır. İlerleme, tebliğ ve süre uzatımı için dayanağı kontrol edin.

<a id="qa30"></a>

## Choices and navigation / Seçimler ve gezinme

**Does deferring clear selections?** No. Download JSON to keep drafts across sessions. Clear explicitly to discard.

**Erteleme seçimleri siler mi?** Hayır. Oturumlar arasında taslakları korumak için JSON indirin. Silmek için temizleyin.

<a id="qa31"></a>

## Context and session continuity / Bağlam ve oturum sürekliliği

**Which attachment?** Quick covers today, weekly review and resuming. Use Universal for other workflows. Keep live records outside the public repository.

**Hangi dosya?** Bugün, haftalık inceleme ve kaldığınız yerden devam için Quick yeterlidir. Diğer işlerde Universal kullanın. Canlı kayıtları açık depo dışında tutun.

<a id="qa32"></a>

## Regression and portability / Regresyon ve taşınabilirlik

**Does CI test live AI answers?** It checks files, tools and browser behavior. Use the separate pilot for hosted responses.

**Otomatik testler canlı model yanıtlarını ölçüyor mu?** Dosyalar, araçlar ve tarayıcı sınanır. Canlı yanıtlar için ayrı pilot kullanılır.

### Why is GA rev.04 on hold?

Require one active issue per document number, a completed requirement with a real acceptance reference, and a matching verified SHA-256 in File History for that MDR ID. Keep one ID per hull and revision. Check before preview and staging. If history is missing, conflicting or changed, stop and request independent verification. Never replace the baseline from the current file automatically.

### GA rev.04 neden bekliyor?

Her doküman numarası için tek aktif yayın, gerçek kabul referansıyla tamamlanmış gereklilik ve ilgili MDR kimliğinin File History kaydında eşleşen doğrulanmış SHA-256 değeri ara. Her tekne ve revizyon için ayrı kimlik kullan. Önizlemede ve paket hazırlığında denetle. Geçmiş eksik, çelişkili veya içerik değişmişse dur ve bağımsız doğrulama iste. Mevcut dosyadan doğrulama değerini otomatik yenileme.

### Does an accepted HP inspection release work?

Treat H, HP, Hold, Hold Point and Bekleme noktası alike. Require an explicit documented release for the same step and revision. Pending, dashes and similar placeholders cannot prove a decision, delegation or exclusion.

### HP muayenesinin kabulü işe devam izni verir mi?

H, HP, Hold, Hold Point ve Bekleme noktası aynı kuralı izler. Aynı adım ve revizyon için belgeli işe devam izni ara. Bekleniyor, kısa çizgi ve benzeri geçici ifadeleri karar, yetki devri veya muafiyet dayanağı sayma.

### Can a closed coating check still require review?

Review adverse, conditional, ambiguous or mixed results in registers 05–08 and 10 even when closed. Use a clear final result such as “QC pass”. Keep the original result and link any signed retest. A positive label alone never establishes technical compliance.

### Kapatılmış boya kontrolü yeniden inceleme gerektirebilir mi?

05–08 ve 10 kayıtlarında durum kapalı olsa bile olumsuz, şartlı, belirsiz veya çelişkili sonucu incele. “QC başarılı” gibi açık bir nihai sonuç kullan. İlk sonucu koru ve imzalı tekrar testini bağla. Olumlu ifade tek başına teknik uygunluğu kanıtlamaz.

### Why is the NCR register unavailable?

Flag duplicate headers and interrupted tables with file and line. Put shift notes after the last row. If a source is unavailable, mark the weekly review incomplete and withhold any all-clear until reread.

### NCR defteri neden okunamadı?

Yinelenen başlık veya bölünmüş tablo için dosya ve satırı göster. Vardiya notlarını son satırdan sonra tut. Kaynak okunamadığında haftalık incelemeyi eksik işaretle ve tekrar okuyana kadar sorun yok deme.

### Why is pump installation still on the weekly list?

A closed order needs receipt, release and evidence. Verify missing records before relying on closure. A WBS predecessor with TBD evidence still blocks its successor. Keep one baseline, scope and cutoff per progress report. Changing the source hull requires a fresh sister-ship preview.

### Pompa montajı neden hâlâ haftalık listede?

Kapalı siparişte teslim alma, serbest bırakma ve kanıtı kontrol et. Eksik kayıt varsa kapanışı doğrula. Kanıtı TBD olan öncül iş, sonraki işi engeller. İlerleme raporunda tek baz plan, kapsam ve kesim tarihi kullan. Kaynak tekne değişirse kardeş gemi önizlemesini yenile.

### Does a meeting minute prove notice?

Keep the notice deadline visible. A recorded date and proof do not establish contractual service. Verify the clause, recipient and delivery method. Show an identical linked deadline once and retain both IDs. Pending in the reply date field is unanswered.

### Toplantı tutanağı tebliği kanıtlar mı?

İhbar tarihini görünür tut. Tarih ve kanıt kaydı tek başına sözleşmeye uygun tebliği göstermez. Maddeyi, alıcıyı ve yöntemi doğrula. Bağlı aynı vade için iki kimliği tek satırda göster. Yanıt tarihinde Pending varsa yazıyı yanıtsız say.

### Where do I save a filled form?

Keep live files outside the public repository. Copy blank templates into a private hull folder. Git ignores common private paths even under NB-105, but renamed files and tracked files still need review. Check the staged list before publishing.

### Doldurduğum formu nereye kaydetmeliyim?

Gerçek verileri açık kaynak deposunun dışında tut. Boş şablonları özel tekne klasörüne kopyala. Git, NB-105 altındaki yaygın özel yolları da dışlar. Yeniden adlandırılmış veya önceden izlenen dosyaları ayrıca denetle. Yayımdan önce eklenen dosyaları kontrol et.

### Can I recover a hidden equipment note?

Return to the earlier maker choice in the same open form. Hidden selections stay out of the summary and export. Deferred answers count separately. Keep draft JSON private. If saved labels conflict with indexes, review the original form before importing.

### Gizlenen ekipman notunu geri alabilir miyim?

Aynı açık formda önceki maker seçimine dön. Gizli seçimler özete ve dışa aktarıma girmez. Ertelenenler ayrı sayılır. JSON taslağını özel tut. Kayıtlı seçenek metni ile sıra numarası uyuşmazsa içe aktarmadan önce özgün formu kontrol et.

### How can I compare AI environments?

Use the same fictional NB-DEMO cases in clean sessions. Record missed IDs, repeated questions and unsupported approvals. Offline input checks alone do not validate a hosted model.

### Yapay zekâ ortamlarını nasıl karşılaştırabilirim?

Temiz oturumlarda aynı kurgusal NB-DEMO örneklerini kullan. Atlanan kayıtları, tekrarlanan soruları ve dayanaksız onayları kaydet. Çevrimdışı girdi kontrolleri tek başına canlı modeli doğrulamaz.

### What should I review before system handover?

Flag circular retests and open NCRs linked through inspections. Show measured and target values together. Leave technical acceptance to the authorized reviewer. Excluding a step does not release its predecessors.

### Sistem devrinden önce neleri incelemeliyim?

Döngüsel tekrar testlerini ve muayeneye bağlı açık NCR kayıtlarını işaretle. Ölçüm ve hedefi birlikte göster. Teknik kabulü yetkili kişiye bırak. Bir adımı kapsam dışı tutmak önceki adımlara devam izni vermez.

## Block report comparison / Blok raporu karşılaştırması

For `mb progress`, compare an earlier same-hull JSON report with `--previous old.json`. Use common scope when a hull total is missing. Flag changes in tonnes, stages, weights or exclusions and unknown prior weights. Group missing inputs in one question.

`mb progress` ile aynı teknenin eski JSON raporunu `--previous old.json` üzerinden karşılaştırın. Tekne toplamı eksikse ortak kapsamı kullanın. Tonaj, kademe, ağırlık veya kapsam değişimini ve eski ağırlık eksiklerini belirtin. Eksikleri tek soruda gruplayın.

**Can an unverified exclusion hide a delay?** Keep it missing in all series. If the selected finish is overdue or unusable, flag the delay as unknown. Unknown acceptance placeholders are blank. Check a valid actual finish below 100% reported.

**Doğrulanmamış kapsam dışı iş gecikmeyi gizler mi?** Dört seride eksik tutun. Seçilen bitiş geçmiş veya geçersizse gecikmeyi belirsiz gösterin. Kabuldeki yer tutucular boştur. Geçerli gerçek bitişte %100 altı bildirimi kontrol edin.

## Order deadlines and risk bands / Sipariş tarihleri ve risk eşikleri

`mb supply` and `mb risks weekly` check register 04 even without a delivery promise. Subtract Lead days and known Inspection days from Required on site. Mark omitted inspection time. Show both dates if Latest order differs and use the earlier one. Flag overdue orders, deadlines within 14 days and late or future Order dates. A PO, shipment or receipt without an Order date needs verification. Skip closed and cancelled orders.

`mb supply` ve `mb risks weekly` teslim sözü olmadan da 04 kaydını kontrol eder. Sahada gereken tarihten tedarik süresini ve bilinen muayene günlerini çıkarın. Muayene payı hariçse belirtin. Elle girilen son tarih farklıysa ikisini gösterip erken olanı kullanın. Geciken, 14 gün içinde yaklaşan, geç veya ileri tarihli siparişleri belirtin. Sipariş no, sevk veya teslim varsa eksik sipariş tarihini doğrulayın. Kapalı ve iptal edilmiş siparişleri atlayın.

**Which risk bands apply?** For an approved five-level scale use `PROJECT-SETTINGS.md` key `risk.bands` (default 20/10/5, descending integers 25–1). Stop scoring if invalid. Show trend and fallback from 00. Flag unknown trends and missing critical fallbacks. Group missing inputs in one question. Run `python3 tools/risks.py NB-DEMO/nb-tracker NB-DEMO 2027-01-06 --five-level`.

**Hangi risk eşikleri geçerli?** Onaylı beşli ölçekte `risk.bands` kullanın (varsayılan 20/10/5, 25–1 azalan tam sayılar). Geçersizse puanlamayı durdurun. 00 kaydından eğilim ve yedek planı gösterin. Bilinmeyen eğilimi ve kritik risklerde eksik planı işaretleyin. Eksikleri tek soruda gruplayın.

## Source mapping and Excel preview / Kaynak eşleme ve Excel önizleme

For mapped yard Excel reports, use `mb intake preview` or “preview the steel sheet”. Copy `templates/intake/DATA-SOURCES.md` to the tracker. Use the report role, last date, frequency, authority and target. Show stale or unknown sources. Keep the MB-Form workflow unchanged. Group missing mappings in one question.

Eşlenmiş tersane Excel raporları için `mb intake preview` veya “çelik tablosunu önizle” isteğini kullanın. DATA-SOURCES.md dosyasını takip klasörüne kopyalayın. Görev, son tarih, sıklık, yetki ve hedefi girin. Eski veya güncelliği bilinmeyen kaynakları gösterin. MB-Form akışını koruyun. Eksik eşlemeleri tek soruda gruplayın.

**How do I compare files?** Run `python3 tools/data_sources.py NB-DEMO/nb-tracker --preview S1 steel.xlsx --preview S2 other.xlsx`. Only explicitly supplied workbooks are opened. Use `--json` for structured output. Without a file, check freshness only. A source is stale after the last data date plus its frequency. Limits are 32 MiB, 500 archive entries and row 100000. Never execute formulas, macros or links. Mark cached results. Leave errors and unavailable results blank.

**Dosyaları nasıl karşılaştırırım?** Her dosya için `--preview` seçeneğini tekrarlayın. Yalnız açıkça verilen dosyalar açılır. Dosya verilmezse yalnız güncellik incelenir. Son veri tarihi ile sıklık toplamı geçince veri eskidir. Sınırlar 32 MiB, 500 arşiv girdisi ve 100000. satırdır. Formül, makro veya bağlantı çalıştırmayın. Kayıtlı sonucu belirtin. Hataları ve eksik sonuçları boş bırakın.

NB-DEMO · Map Code to Block with none. Map Cut and Build to Reported % with stages ST-01 and ST-02 and x100 for fractions. Use date for Excel dates. Never infer Accepted %. List unmapped columns, skips and both sides of conflicts with dates and authority. Never choose a source. Show the draft first. Only a separate explicit approval permits normal tracker edits.

NB-DEMO · Code → Block için none seçin. Kesim ve imalat sütunlarını ST-01 ve ST-02 ile Reported % alanına eşleyin. Oranlar için x100, Excel tarihi için date kullanın. Kabulü varsaymayın. Eşlenmemiş sütunları, atlanan satırları ve çelişen değerleri tarih ve yetkiyle gösterin. Kaynağı seçmeyin. Önizlemeden sonra kayıt değişikliği yalnız açık onay ve mevcut kurallarla yapılır.

## Weekly owner draft / Haftalık armatör taslağı

For `mb weekly` requests naming “owner report” or “armatör raporu”, use the owner draft. Leave ordinary weekly reviews unchanged. Show the source and data date for each section. Flag stale, missing, excluded, future and unassessed items. Group open questions once. Do not send the draft.

`mb weekly` içinde “armatör raporu” veya “owner report” istenirse armatör taslağını kullanın. Normal haftalık incelemeyi koruyun. Her bölümde kaynak ve veri tarihini verin. Eski, eksik, kapsam dışı, ileri tarihli ve değerlendirilemeyen kayıtları belirtin. Soruları tek seferde gruplayın. Taslağı göndermeyin.

**What does the owner see?** Run `python3 tools/owner_report.py NB-DEMO/nb-tracker NB-DEMO 2027-01-06`. English is the default. Use `--lang tr`, `--previous old.json` or separately authorized `--details risks,orders`. The draft limits each section to five entries plus a remainder. Default risk and order sections contain counts. Check identifiers and any requested free text for sensitive content before sharing.

**Armatör ne görür?** Varsayılan dil İngilizcedir. Türkçe için `--lang tr`, önceki blok raporu için `--previous old.json`, ayrıca yetkilendirilmiş ayrıntılar için `--details risks,orders` kullanın. Her bölümde beş kayıt ve kalan sayı gösterilir. Varsayılan risk ve sipariş bölümleri sayısaldır. Paylaşmadan önce kimlikleri ve istenen serbest metinleri gizlilik açısından inceleyin.

Without Python use the same rules. Take block scope, coverage and percentage-point differences from the block report, never as whole-ship progress. Include late and uncertain pairs, open class IDs from 03, milestones and inspections from 01 and 09 for the next 14 days after cutoff. Use the five-level thresholds in 00 and project settings. Count outstanding overdue orders from 04. Use only open 13 rows explicitly prefixed “Owner decision:” or “Armatör kararı:” in Decision or defect. Show the ID and due date only. Use DATA-SOURCES frequencies where available. No invented dates.

Python yoksa aynı kuralları uygulayın. Blok kapsamı, ölçüm oranı ve yüzde puan farkını blok raporundan alın. Bu tüm gemi ilerlemesi değildir. Geciken ve belirsiz çiftleri, 03 açık klas kayıtlarını, rapor gününden sonraki 14 gün için 01 kilometre taşlarını ve 09 muayenelerini gösterin. 00 ve proje ayarlarındaki beşli eşikleri kullanın. 04 kaydındaki verilmemiş gecikmiş siparişleri sayın. Yalnız 13 kaydında Decision or defect alanı “Owner decision:” veya “Armatör kararı:” ile başlayan açık işlerin kimliğini ve terminini gösterin. Varsa DATA-SOURCES sıklıklarını kullanın. Tarih uydurmayın.

## Why is a mapped field blank? / Eşlenen alan neden boş?

Check the sheet names and values for a conflict, then check cell errors and missing formula results. The preview never chooses between disagreeing sheets or edits the workbook.

Çelişki için sayfa adlarını ve değerleri kontrol edin. Hücre hatalarına ve eksik formül sonuçlarına bakın. Önizleme çelişen sayfalardan birini seçmez ve dosyayı değiştirmez.

Compare block IDs and tonnes per block in both progress and owner reports. A swap can change progress even when total tonnes stay constant. If an older JSON lacks `block_tonnes`, state that block tonnage changes could not be checked.

İlerleme ve armatör raporlarında blok kodlarını ve her bloğun tonajını karşılaştırın. Toplam tonaj aynı kalsa da tonajların yer değiştirmesi ilerlemeyi değiştirebilir. Eski JSON dosyasında `block_tonnes` yoksa blok tonajı değişiminin denetlenemediğini belirtin.

## Partial reports / Eksik verili raporlar

**How much changed this week?** Compare reported and accepted work separately. Use hull totals when both exist. Otherwise match block and stage codes with valid values in both reports. Weight the differences with current tonnes × current stage weight. Divide by the matched weight. Show its share of current applicable work. With missing tonnes, label the result “known-tonnage blocks only” and withhold the coverage percentage. If old pair data or overlap is missing, state that no change can be calculated.

**Bu hafta ne kadar ilerledik?** Bildirilen işi ve kabulü ayrı karşılaştırın. Her iki tekne toplamı varsa bunları kullanın. Aksi halde iki raporda da geçerli değeri olan blok ve kademe kodlarını eşleyin. Farkları güncel tonaj × güncel kademe ağırlığıyla çarpıp toplamı ortak ağırlığa bölün. Güncel uygulanabilir işteki ortak payı gösterin. Tonaj eksikse “yalnız tonajı bilinen bloklar” yazın ve kapsam yüzdesi vermeyin. Eski çift verisi veya ortak iş yoksa farkın hesaplanamadığını belirtin.

**NB-DEMO** · With B02/ST-03 unreported, the measurable result is 16.77 at 77.50% coverage. B01/ST-02 moving from 40 to 50 adds 1.94 percentage points on common scope. Label these figures in the owner draft. Count unfinished rows without any plan date by stage as unassessed. Exclude valid non-applicable rows. Group missing actual dates by stage and reason. Keep row details in JSON.

**NB-DEMO** · B02/ST-03 bildirilmemişse hesaplanabilen sonuç 16,77 ve kapsam %77,50 olur. B01/ST-02’nin 40’tan 50’ye çıkması ortak kapsamda +1,94 yüzde puan getirir. Armatör taslağında bu değerlerin kapsamını belirtin. Plan tarihi bulunmayan bitmemiş işleri kademeye göre sayın, gecikmenin değerlendirilemediğini yazın. Geçerli uygulanmaz işleri saymayın. Eksik gerçek tarihleri kademe ve nedene göre gruplayın. Satır ayrıntılarını JSON’da tutun.

**Excel** · Skip subtotal IDs such as “7 blok”, “1 block” and “8 blocks”. Reject duplicate real IDs on one sheet. Write numeric tonnes such as 32.178 as 32.1780. Keep separator warnings for text such as 1.200. Treat numeric zero in a date mapping as blank and count it by column. Group empty IDs and unmapped columns by sheet. Ignore unused empty columns without headers. Show errors, invalid dates and conflicts first with their addresses.

**Excel** · “7 blok”, “1 block” ve “8 blocks” gibi ara toplamları atlayın. Aynı sayfada yinelenen gerçek kodları reddedin. Sayısal 32.178 tonajını 32.1780 yazın. Metin 1.200 için ayırıcı uyarısını koruyun. Tarih dönüşümündeki sayısal sıfırı boş bırakıp sütuna göre sayın. Boş kimlikleri ve eşlenmemiş sütunları sayfaya göre gruplayın. Kullanılmayan başlıksız ve boş sütunları atlayın. Hataları, geçersiz tarihleri ve çelişkileri adresleriyle önce gösterin.

**Trend** · Accept ↑ Rising, → Stable and ↓ Falling. Warn if the arrow contradicts the word or the word is unknown. Preserve the entry.

**Eğilim** · ↑ Artıyor, → Sabit ve ↓ Azalıyor geçerlidir. Ok ve sözcük çelişiyorsa veya sözcük bilinmiyorsa uyarın. Kaydı koruyun.
