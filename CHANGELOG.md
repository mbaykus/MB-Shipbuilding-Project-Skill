# Changelog / Sürüm geçmişi

## v1.47.1 — Consistent Excel checks and short chats / Tutarlı Excel kontrolleri ve kısa sohbetler

- Check selected sheets, explicit row numbers and matching cell addresses across Excel readers. Re-export files that omit row numbers before review.
- Use Quick with a single topic for short read-only chats. Keep the same two chat downloads. Document optional tools and annotate report entry points.

- Tüm Excel okuyucuları seçilen sayfaları, açık satır numaralarını ve hücre adreslerini denetler. Satır numaraları eksik dosyaları incelemeden önce yeniden dışa aktarın.
- Kısa, salt okunur sohbetlerde Quick ile tek konu kullanın. Aynı iki sohbet dosyası korunur. İsteğe bağlı araçlar belgelendi ve rapor işlevlerine tip ipuçları eklendi.

## v1.47.0 — Focused skill and AI pilot / Sade çekirdek ve yapay zekâ pilotu

- Load only relevant instructions. Compare six additional bilingual scenarios across four assistants and record user effort separately from offline checks.

- Yalnız ilgili talimatları yükleyin. Altı ek iki dilli senaryoyu dört asistanda karşılaştırın ve kullanıcı iş yükünü çevrimdışı kontrollerden ayrı kaydedin.

## v1.46.6 — Report regression checks / Rapor karşılaştırma testleri

- Separate owner report sections, block delay checks and spreadsheet mapping. Compare NB-DEMO reports with saved outputs.

- Armatör raporu bölümlerini, blok gecikme kontrolünü ve Excel eşlemeyi ayırın. NB-DEMO raporlarını kayıtlı çıktılarla karşılaştırın.

## v1.46.5 — Distribution checks / Dağıtım kontrolleri

- Check approved filenames and shared agent rules. Generate both guide and FAQ copies. Verify release status on GitHub.

- Yayın dosyalarını adlarıyla ve ortak ajan kurallarını içerikleriyle denetleyin. Kılavuz ve SSS kopyalarını otomatik üretin. Yayın durumunu GitHub üzerinden doğrulayın.

## v1.46.4 — Excel dates and validation / Excel tarihleri ve doğrulama

- Read both Excel calendars for deadlines and replies. Share workbook validation across intake, source preview, document control and WBS.

- Termin ve yanıtları iki Excel tarih sisteminde de okuyun. Form, kaynak önizleme, belge kontrolü ve WBS ortak dosya doğrulaması kullanır.

## v1.46.3 — Versioning and documentation / Sürüm yönetimi ve belgeler

- Use one software version in the README, guides, assistant instructions, chat downloads and release drafts.
- Find the full version history in ROADMAP.md. Existing Git tags and shipyard document revisions are unchanged.

- README, kılavuzlar, yapay zekâ talimatları, sohbet dosyaları ve yayın taslaklarında tek yazılım sürümü gösterilir.
- Tüm sürüm geçmişi ROADMAP.md dosyasındadır. Mevcut Git etiketleri ve tersane belgelerindeki revizyonlar korunur.

## v1.46.2 — Field report checks and community support / Saha raporu kontrolleri ve topluluk desteği

**Combined release · v1.43.0 through v1.46.2** — Track block progress and exclusions, compare snapshots, review order dates and risk bands, preview Excel sources and prepare a private owner report.

- Count unfinished work without plan dates. Mark measurable progress and common-scope changes separately from hull totals.
- Skip block subtotals, preserve numeric tonnes and group routine warnings. Keep individual errors and conflicting cell addresses visible. Check risk arrows against the trend.
- Use six bilingual issue forms, the code of conduct and accessibility guidance. Maintainers can prepare a draft from a checked tag.

**Toplu sürüm · v1.43.0 ile v1.46.2 arası** — Blok ilerlemesini ve kapsam dışı işleri takip edin, raporları karşılaştırın, sipariş tarihlerini ve risk eşiklerini inceleyin, Excel kaynaklarını önizleyin ve özel armatör raporu hazırlayın.

- Plan tarihi olmayan bitmemiş işleri sayın. Hesaplanabilen ilerlemeyi ve ortak kapsamdaki farkı tekne genelinden ayrı gösterin.
- Blok ara toplamlarını atlayın, sayısal tonajı koruyun ve tekrarlanan uyarıları gruplayın. Hataları ve çelişen hücre adreslerini görünür tutun. Risk oklarıyla eğilimleri karşılaştırın.
- Altı iki dilli bildirim formu, davranış kuralları ve erişilebilirlik rehberini kullanın. Yöneticiler doğrulanmış etiketten yayın taslağı hazırlayabilir.

## v1.46.1 — Block scope, Excel preview, owner and order checks / Blok kapsamı, Excel önizlemesi, armatör ve sipariş kontrolleri

- Compare tonnes per block and flag older snapshots without that detail.
- Merge complementary sheets, flag conflicts, read columns under blank headers, group cached formulas and clean numeric Excel values.
- Recognize full class society names, count unprefixed open records privately and keep past order deadlines visible when inputs are invalid.

- Her bloğun tonajı karşılaştırılır. Eski raporda bu bilgi yoksa uyarı verilir.
- Birbirini tamamlayan sayfalar birleştirilir, çelişkiler gösterilir. Başlıksız sütunlar harfle okunur, kayıtlı formüller gruplanır ve sayısal Excel değerleri yuvarlanır.
- Klas kuruluşlarının tam adları tanınır. Öneksiz açık kayıtların yalnız sayısı verilir. Hatalı girdiler geçmiş son sipariş tarihini gizlemez.

## v1.46.0 — Weekly owner draft / Haftalık armatör taslağı

For `mb weekly` requests naming “owner report” or “armatör raporu”, use the owner draft. Leave ordinary weekly reviews unchanged. Show the source and data date for each section. Flag stale, missing, excluded, future and unassessed items. Group open questions once. Do not send the draft.

`mb weekly` içinde “armatör raporu” veya “owner report” istenirse armatör taslağını kullanın. Normal haftalık incelemeyi koruyun. Her bölümde kaynak ve veri tarihini verin. Eski, eksik, kapsam dışı, ileri tarihli ve değerlendirilemeyen kayıtları belirtin. Soruları tek seferde gruplayın. Taslağı göndermeyin.

## v1.45.0 — Source mapping and Excel preview / Kaynak eşleme ve Excel önizleme

For mapped yard Excel reports, use `mb intake preview` or “preview the steel sheet”. Copy `templates/intake/DATA-SOURCES.md` to the tracker. Use the report role, last date, frequency, authority and target. Show stale or unknown sources. Keep the MB-Form workflow unchanged. Group missing mappings in one question.

Eşlenmiş tersane Excel raporları için `mb intake preview` veya “çelik tablosunu önizle” isteğini kullanın. DATA-SOURCES.md dosyasını takip klasörüne kopyalayın. Görev, son tarih, sıklık, yetki ve hedefi girin. Eski veya güncelliği bilinmeyen kaynakları gösterin. MB-Form akışını koruyun. Eksik eşlemeleri tek soruda gruplayın.

## v1.44.0 — Order deadlines and risk bands / Sipariş tarihleri ve risk eşikleri

`mb supply` and `mb risks weekly` check register 04 even without a delivery promise. Subtract Lead days and known Inspection days from Required on site. Mark omitted inspection time. Show both dates if Latest order differs and use the earlier one. Flag overdue orders, deadlines within 14 days and late or future Order dates. A PO, shipment or receipt without an Order date needs verification. Skip closed and cancelled orders.

`mb supply` ve `mb risks weekly` teslim sözü olmadan da 04 kaydını kontrol eder. Sahada gereken tarihten tedarik süresini ve bilinen muayene günlerini çıkarın. Muayene payı hariçse belirtin. Elle girilen son tarih farklıysa ikisini gösterip erken olanı kullanın. Geciken, 14 gün içinde yaklaşan, geç veya ileri tarihli siparişleri belirtin. Sipariş no, sevk veya teslim varsa eksik sipariş tarihini doğrulayın. Kapalı ve iptal edilmiş siparişleri atlayın.

## v1.43.4 — Block report comparison / Blok raporu karşılaştırması

For `mb progress`, compare an earlier same-hull JSON report with `--previous old.json`. Show reported and accepted changes in percentage points only where both totals exist. Flag changes in tonnes, stages, weights or exclusions and unknown prior weights. Group missing inputs in one question.

`mb progress` ile aynı teknenin eski JSON raporunu `--previous old.json` üzerinden karşılaştırın. İki toplam da biliniyorsa bildirilen ve kabul edilen farkları yüzde puanla verin. Tonaj, kademe, ağırlık veya kapsam değişimini ve eski ağırlık eksiklerini belirtin. Eksikleri tek soruda gruplayın.

## v1.43.3 — Non-applicable block stages / Bloklarda uygulanmayan kademeler

- Exclude explicitly marked block stages with a reason from progress, coverage, variance and delay checks. Show their weight share and explain how a scope change affects the hull percentage. Missing or conflicting entries stay in scope as unknown.
- Açıkça işaretlenmiş ve gerekçesi yazılmış uygulanmayan kademeleri ilerleme, kapsam, sapma ve gecikme hesaplarından çıkarır. Ağırlık payını ve kapsam değişikliğinin tekne yüzdesine etkisini gösterir. Eksik veya çelişkili kayıtlar kapsamda bilinmeyen olarak kalır.

## v1.43.2 — Flag unusable baseline dates / Geçersiz baz plan tarihlerini işaretleme

- Flag unknown delay status when the selected plan has dates but no usable finish and reported progress is below 100% or missing. A valid finish alone still supports the delay check. Undated pairs stay out of both lists.
- Kullanılan planda tarih girilmiş ancak geçerli bitiş yoksa ve bildirilen ilerleme %100’ün altında veya boşsa işin gecikmesi değerlendirilemez. Tek başına geçerli bitiş gecikme kontrolüne yeter. Tarihsiz çiftler iki listeye de girmez.

## v1.43.1 — Block report validation and delay checks / Blok raporunda veri ve gecikme kontrolleri

- Check decimal notation and duplicate codes. Show included tonnes, records after cutoff and jobs with unknown delay status. Group missing pairs, reject four more evidence placeholders and use UTF-8 for command-line output. Progress formulas are unchanged.
- Ondalık yazım ve tekrarlanan kodlar denetlenir. Hesaba giren tonaj, rapor sonrasındaki kayıtlar ve gecikmesi değerlendirilemeyen işler gösterilir. Eksik çiftler gruplanır. Dört ek yer tutucu kanıt sayılmaz. Komut satırı UTF-8 kullanır. İlerleme formülleri korunmuştur.

## v1.43.0 — Hull block production progress / Tekne blok imalat ilerlemesi

- Extend `mb progress` with a private block tracker and a read-only report. Compare baseline, revised, reported and evidenced acceptance on matching scope. Show gaps and late work separately from WBS.
- `mb progress` artık özel blok tablosunu salt okunur raporlar. Baz plan, revize plan, bildirilen ve kanıtlı kabulü ortak kapsamda karşılaştırır. Eksikleri ve geciken işleri WBS’den ayrı gösterir.

## v1.42.1 — Node.js 24 for GitHub Actions / GitHub Actions için Node.js 24

- Pin actions/checkout v7.0.1 and actions/setup-python v7.1.0 to their Node.js 24 releases in both CI jobs. No changes to skill behavior, commands or project templates.
- Her iki test işinde actions/checkout v7.0.1 ve actions/setup-python v7.1.0 bileşenlerini Node.js 24 kullanan sürümlerine sabitledik. Skill davranışı, komutlar ve proje şablonları değişmedi.

## v1.42.0 — Release validation / Yayın doğrulaması

- Add reproducible numerical checks and audit coverage. Flag circular retests and open NCRs linked through inspections. Show measured and target values together. Leave technical acceptance to the authorized reviewer. Excluding a step does not release its predecessors.
- Tekrarlanabilir sayısal testler ve denetim kapsamı eklendi. Döngüsel tekrar testlerini ve muayeneye bağlı açık NCR kayıtlarını işaretle. Ölçüm ve hedefi birlikte göster. Teknik kabulü yetkili kişiye bırak. Bir adımı kapsam dışı tutmak önceki adımlara devam izni vermez.

## v1.41.0 — Cross-platform pilot kit and offline checks / Ortamlar arası pilot paketi ve çevrimdışı kontroller

- Use the same fictional NB-DEMO cases in clean sessions. Record missed IDs, repeated questions and unsupported approvals. Offline input checks alone do not validate a hosted model.
- Temiz oturumlarda aynı kurgusal NB-DEMO örneklerini kullan. Atlanan kayıtları, tekrarlanan soruları ve dayanaksız onayları kaydet. Çevrimdışı girdi kontrolleri tek başına canlı modeli doğrulamaz.

## v1.40.0 — Usability and performance / Kullanım ve performans

- The homepage now separates chat, ZIP and editor setup and lists 119 commands and subcommands. Return to the earlier maker choice in the same open form. Hidden selections stay out of the summary and export. Deferred answers count separately. Keep draft JSON private. If saved labels conflict with indexes, review the original form before importing.
- Ana sayfa sohbet, ZIP ve editör seçeneklerini ayırır ve 119 komut ve alt komutu listeler. Aynı açık formda önceki maker seçimine dön. Gizli seçimler özete ve dışa aktarıma girmez. Ertelenenler ayrı sayılır. JSON taslağını özel tut. Kayıtlı seçenek metni ile sıra numarası uyuşmazsa içe aktarmadan önce özgün formu kontrol et.

## v1.39.0 — Project privacy / Proje gizliliği

- Keep live files outside the public repository. Copy blank templates into a private hull folder. Git ignores common private paths even under NB-105, but renamed files and tracked files still need review. Check the staged list before publishing.
- Gerçek verileri açık kaynak deposunun dışında tut. Boş şablonları özel tekne klasörüne kopyala. Git, NB-105 altındaki yaygın özel yolları da dışlar. Yeniden adlandırılmış veya önceden izlenen dosyaları ayrıca denetle. Yayımdan önce eklenen dosyaları kontrol et.

## v1.38.0 — Claims and notices / Sözleşme ve bildirimler

- Keep the notice deadline visible. A recorded date and proof do not establish contractual service. Verify the clause, recipient and delivery method. Show an identical linked deadline once and retain both IDs. Pending in the reply date field is unanswered.
- İhbar tarihini görünür tut. Tarih ve kanıt kaydı tek başına sözleşmeye uygun tebliği göstermez. Maddeyi, alıcıyı ve yöntemi doğrula. Bağlı aynı vade için iki kimliği tek satırda göster. Yanıt tarihinde Pending varsa yazıyı yanıtsız say.

## v1.37.0 — Planning, WBS and supply / Planlama, WBS ve tedarik

- A closed order needs receipt, release and evidence. Verify missing records before relying on closure. A WBS predecessor with TBD evidence still blocks its successor. Keep one baseline, scope and cutoff per progress report. Changing the source hull requires a fresh sister-ship preview.
- Kapalı siparişte teslim alma, serbest bırakma ve kanıtı kontrol et. Eksik kayıt varsa kapanışı doğrula. Kanıtı TBD olan öncül iş, sonraki işi engeller. İlerleme raporunda tek baz plan, kapsam ve kesim tarihi kullan. Kaynak tekne değişirse kardeş gemi önizlemesini yenile.

## v1.36.0 — Register integrity and weekly coverage / Kayıt bütünlüğü ve haftalık kapsam

- Flag duplicate headers and interrupted tables with file and line. Put shift notes after the last row. If a source is unavailable, mark the weekly review incomplete and withhold any all-clear until reread.
- Yinelenen başlık veya bölünmüş tablo için dosya ve satırı göster. Vardiya notlarını son satırdan sonra tut. Kaynak okunamadığında haftalık incelemeyi eksik işaretle ve tekrar okuyana kadar sorun yok deme.

## v1.35.0 — Production and trial verdicts / İmalat ve deney sonuçları

- Review adverse, conditional, ambiguous or mixed results in registers 05–08 and 10 even when closed. Use a clear final result such as “QC pass”. Keep the original result and link any signed retest. A positive label alone never establishes technical compliance.
- 05–08 ve 10 kayıtlarında durum kapalı olsa bile olumsuz, şartlı, belirsiz veya çelişkili sonucu incele. “QC başarılı” gibi açık bir nihai sonuç kullan. İlk sonucu koru ve imzalı tekrar testini bağla. Olumlu ifade tek başına teknik uygunluğu kanıtlamaz.

## v1.34.0 — Hold points and decision evidence / Bekleme noktaları ve karar kanıtları

- Treat H, HP, Hold, Hold Point and Bekleme noktası alike. Require an explicit documented release for the same step and revision. Pending, dashes and similar placeholders cannot prove a decision, delegation or exclusion.
- H, HP, Hold, Hold Point ve Bekleme noktası aynı kuralı izler. Aynı adım ve revizyon için belgeli işe devam izni ara. Bekleniyor, kısa çizgi ve benzeri geçici ifadeleri karar, yetki devri veya muafiyet dayanağı sayma.

## v1.33.0 — Verified delivery packages / Doğrulanmış teslim paketleri

- Require one active issue per document number, a completed requirement with a real acceptance reference, and a matching verified SHA-256 in File History for that MDR ID. Keep one ID per hull and revision. Check before preview and staging. If history is missing, conflicting or changed, stop and request independent verification. Never replace the baseline from the current file automatically.
- Her doküman numarası için tek aktif yayın, gerçek kabul referansıyla tamamlanmış gereklilik ve ilgili MDR kimliğinin File History kaydında eşleşen doğrulanmış SHA-256 değeri ara. Her tekne ve revizyon için ayrı kimlik kullan. Önizlemede ve paket hazırlığında denetle. Geçmiş eksik, çelişkili veya içerik değişmişse dur ve bağımsız doğrulama iste. Mevcut dosyadan doğrulama değerini otomatik yenileme.

## v1.32.1 — Browser test setup / Tarayıcı testi kurulumu

- Use the GitHub runner’s Chrome for browser tests. No change to project data or skill behavior.
- Tarayıcı testinde GitHub ortamındaki Chrome kullanılır. Proje verileri ve skill davranışı değişmedi.

## v1.32.0 — Regression and portability / Regresyon ve taşınabilirlik

- Check portable entry points, UTF-8 workspaces, the task index and browser workflows. Publish a separate host pilot.
- Taşınabilir girişleri, Türkçe klasörleri, görev dizinini ve tarayıcıyı sına. Ayrı ortam pilotunu belgele.

## v1.31.0 — Context and session continuity / Bağlam ve oturum sürekliliği

- Add a compact read-only guide and a portable handover format. Exclude private hull folders from Git by default.
- Kısa salt okunur rehber ve taşınabilir devir biçimi eklendi. Özel tekne klasörleri varsayılan olarak Git dışında tutulur.

## v1.30.0 — Choices and navigation / Seçimler ve gezinme

- Preserve deferred selections privately and add a task index to the guide.
- Ertelenen seçimleri özel taslakta tutun ve görev dizininden komut bulun.

## v1.29.0 — Consistent reports / Tutarlı raporlar

- Align supply margins and validate evidence, dependencies, baseline context and dates.
- Tedarik paylarını eşleştir, kanıtları, bağımlılıkları, baz verileri ve tarihleri doğrula.

## v1.28.0 — Closure evidence / Kapatma kanıtları

- Read past blank lines, unify hold checks and flag failed or unclear trial verdicts.
- Boş satır sonrasını tara, bekleme noktalarını tutarlı denetle ve olumsuz veya belirsiz deneyleri işaretle.

## v1.27.0 — Commercial scope / Ticari kapsam

- Add a commercial rights review and private worksheet for training, support, libraries and ERP.
- Eğitim, destek, kütüphane ve ERP için ticari hak değerlendirmesi ve özel çalışma tablosu eklendi.

## v1.26.0 — Open source quality / Açık kaynak kalitesi

- Add GitHub checks, a disposable example project, security reporting and contribution checks.
- GitHub testleri, geçici örnek proje, güvenlik bildirimi ve katkı kontrolleri eklendi.

## v1.25.0 — System handover / Sistem teslimi

- Index mechanical completion, commissioning, retest evidence and signed system handover.
- Mekanik tamamlama, devreye alma, tekrar deneyi ve imzalı sistem devir kayıtlarını bir arada inceleyin.

## v1.24.0 — Tanks, blocks and spaces / Tank, blok ve mahal

- Review tank, block and space closure evidence, outstanding work and permit records.
- Tank, blok ve mahal kapatma kanıtlarını, açık işleri ve izin kayıtlarını inceleyin.

## v1.23.0 — Weight and stability / Ağırlık ve stabilite

- Reconcile weight changes, three-axis moments and stability document references.
- Ağırlık değişimlerini, üç eksendeki momentleri ve stabilite belge referanslarını karşılaştırın.

## v1.22.0 — Contracts and claims / Sözleşme ve talepler

- Review notices, claims, time extensions and guarantee deadlines using registers 12 and 13.
- 12 ve 13 kayıtlarından ihbar, talep, süre uzatımı ve teminat tarihlerini inceleyin.

## v1.21.0 — Maker and logistics tracking / Üretici ve sevkiyat takibi

- Track long-lead equipment through manufacturing, dispatch, receipt and release in register 04.
- 04 kaydında uzun terminli ekipmanları imalattan sevke, mal kabule ve kullanım iznine kadar izleyin.

## v1.20.0 — Class and flag applicability / Klas ve bayrak uygulanabilirliği

- Compare rule entry into force and vessel event dates separately in register 03.
- 03 kaydında mevzuat yürürlüğünü ve tekne olay tarihini ayrı değerlendirin.

## v1.19.0 — Management dashboard / Yönetim raporu

- Export a schedule dashboard and Gantt to HTML, printable PDF and Excel.
- Yönetim raporunu ve Gantt çizelgesini HTML, yazdırılabilir PDF ve Excel olarak alın.

## v1.18.0 — Critical path and schedule / Kritik yol ve iş programı

- Critical path and schedule. Compare delivery scenarios against a working calendar.
- Kritik yol ve iş programı. Teslim senaryolarını çalışma takvimine göre karşılaştırın.

## v1.17.0 — Physical progress and earned value / Fiziksel ilerleme ve kazanılmış değer

- Physical progress and earned value. Measure approved quantities separately from cost performance.
- Fiziksel ilerleme ve kazanılmış değer. Onaylı miktarları maliyet performansından ayrı ölçün.

## v1.16.7 — Weekly early warning / Haftalık erken uyarı

- Weekly early warning. Show urgent holds before ranked risks and the next seven days of actions.
- Haftalık erken uyarı. Önce acil engelleri, ardından öncelikli riskleri ve yedi günlük aksiyonları göster.

## v1.16.6 — Mitigation actions / Önleyici aksiyonlar

- Mitigation actions. Link each intervention to an owner, due date, trigger, fallback and evidence in 00.
- Önleyici aksiyonlar. Her önlemi sorumlu, termin, tetikleyici, yedek plan ve dayanakla 00 kaydına bağla.

## v1.16.5 — Technical and class risks / Teknik riskler ve klas

- Technical and class risks. Cross-check drawing release, open class comments, hold points, inspection results and NCR verification by linked ID.
- Teknik riskler ve klas. İlgili kimliklerle resim yayını, açık klas yorumları, bekleme noktası, muayene ve NCR doğrulamasını kontrol et.

## v1.16.4 — Supply exposure / Tedarik riski

- Supply exposure. Compare promised arrival with required-on-site date and actual receipt.
- Tedarik riski. Vaat edilen tarihi sahada ihtiyaç tarihi ve gerçek teslimle karşılaştır.

## v1.16.3 — Schedule exposure / Termin riski

- Schedule exposure. Compare baseline, forecast and actual separately against the cutoff.
- Termin riski. Onaylı plan, tahmin ve gerçekleşmeyi rapor tarihiyle ayrı karşılaştır.

## v1.16.2 — Risk matrix / Risk matrisi

- Risk matrix. Group open IDs by likelihood row and impact column.
- Risk matrisi. Açık kodları olasılık satırı ve etki sütununda grupla.

## v1.16.1 — Likelihood and impact / Olasılık ve etki

- Likelihood and impact. Use the approved hull scale first.
- Olasılık ve etki. Önce teknenin onaylı ölçeğini kullan.

## v1.16.0 — Risk register / Risk kaydı

- Risk register. Use the existing 00 risk register as the sole decision log for risks.
- Risk kaydı. Riskler için mevcut 00 tablosunu tek ana kayıt olarak kullan.

## v1.15.7 — Excel import / Excel aktarımı

- Excel import. Read only the WBS sheet and compare validated rows with existing project codes.
- Excel aktarımı. Yalnızca WBS sayfasını oku ve doğrulanan satırları proje kodlarıyla karşılaştır.

## v1.15.6 — Yard code mapping / Tersane kod eşleştirmesi

- Yard code mapping. Keep the original local code and its revision in private mapping records.
- Tersane kod eşleştirmesi. Özgün tersane kodunu ve sürümünü özel eşleştirmede koru.

## v1.15.5 — Discipline interfaces / Disiplinler arası bağımlılıklar

- Discipline interfaces. Trace direct and upstream predecessor packages across disciplines.
- Disiplinler arası bağımlılıklar. Disiplinler arası doğrudan ve dolaylı öncülleri izle.

## v1.15.4 — Work packages / İş paketleri

- Work packages. Use a unique package ID per executable work item.
- İş paketleri. Her uygulanabilir iş için benzersiz paket kodu kullan.

## v1.15.3 — Equipment tags / Ekipman kodları

- Equipment tags. Use hull and equipment tag together as the asset key.
- Ekipman kodları. Varlık anahtarı olarak tekne ile ekipman kodunu birlikte kullan.

## v1.15.2 — Systems and subsystems / Sistem ve alt sistem

- Systems and subsystems. Link subsystem to its parent system across all locations.
- Sistem ve alt sistem. Alt sistemi tüm mahallerde ana sisteme bağla.

## v1.15.1 — Blocks, zones and spaces / Blok, bölge ve mahal

- Blocks, zones and spaces. Filter block, zone and space independently.
- Blok, bölge ve mahal. Blok, bölge ve mahali ayrı süz.

## v1.15.0 — Work breakdown structure / İş kırılım yapısı

- Work breakdown structure. Build a hull-specific tree using stable text codes and explicit parents.
- İş kırılım yapısı. Sabit metin kodları ve açık üst kodlarla tekneye özgü ağaç kur.

## v1.14.7 — Template history / Şablon geçmişi

- Template history. Pin the adopted template revision for each hull.
- Şablon geçmişi. Teknenin kullandığı şablon sürümünü sabitle.

## v1.14.6 — Personal preferences / Kişisel tercihler

- Personal preferences. Store only explicitly requested presentation preferences in a private PERSONAL-TEMPLATE.
- Kişisel tercihler. Yalnız istenen sunum tercihlerini özel PERSONAL-TEMPLATE içinde sakla.

## v1.14.5 — Shared documents / Ortak belgeler

- Shared documents. Link a controlled master to each authorized hull by document ID and pinned revision.
- Ortak belgeler. Ortak belgeyi yetkili teknelere belge kodu ve sabit revizyonla bağla.

## v1.14.4 — Lessons and prevention / Dersler ve önleyici kontroller

- Lessons and prevention. Filter authorized LESSONS_LEARNED by phase, cause and relevant equipment.
- Dersler ve önleyici kontroller. Yetkili LESSONS_LEARNED kaydını aşama, neden ve ekipmana göre süz.

## v1.14.3 — Historical durations / Geçmiş süreler

- Historical durations. Show planned versus actual working days for comparable work.
- Geçmiş süreler. Eşdeğer işlerin planlanan ve gerçekleşen iş günlerini göster.

## v1.14.2 — Design differences / Tasarım farkları

- Design differences. Accept both changes without reopening the form.
- Tasarım farkları. İki değişikliği form açmadan al.

## v1.14.1 — Sister ship setup / Kardeş gemi kurulumu

- Sister ship setup. Verify both hulls independently and keep the source read-only.
- Kardeş gemi kurulumu. İki tekneyi ayrı doğrula ve kaynağı salt okunur tut.

## v1.14.0 — Company templates / Şirket şablonları

- Company templates. Extract only selected definitions into a private COMPANY-TEMPLATE draft.
- Şirket şablonları. Yalnızca seçilen tanımları özel COMPANY-TEMPLATE taslağına çıkar.

## v1.13.11 — Universal interactive selections / Evrensel etkileşimli seçimler

- Universal interactive selections. Use the offline form or send all selections in one message. Clear requests skip the form.
- Evrensel etkileşimli seçimler. Çevrimdışı formu kullanın veya tüm seçimleri tek mesajda gönderin. Bilgi yeterliyse form açılmaz.

## v1.13.10 — Access and archive integrity / Erişim ve arşiv bütünlüğü

- Access and archive integrity. Confirm actual rights and restrict the report to the intended audience.
- Erişim ve arşiv bütünlüğü. Gerçek yetkiyi doğrulayın ve raporu izinli alıcılarla sınırlayın.

## v1.13.9 — Delivery evidence and controlled copies / Teslim kanıtları ve kontrollü kopyalar

- Delivery evidence and controlled copies. Check omissions and obtain acceptance before distribution.
- Teslim kanıtları ve kontrollü kopyalar. Dağıtımdan önce eksikleri kontrol edip kabul alın.

## v1.13.8 — Field photos and video / Saha fotoğraf ve videoları

- Field photos and video. Pair the images and check the signed disposition.
- Saha fotoğraf ve videoları. Görüntüleri eşleştirin ve imzalı kararı kontrol edin.

## v1.13.7 — Search and technical answers / Arama ve teknik yanıtlar

- Search and technical answers. Check the applicable maker procedure and cite the exact conditions.
- Arama ve teknik yanıtlar. Geçerli maker prosedürünü ve uygulama koşullarını kontrol edin.

## v1.13.6 — Transmittals and owners / Gönderimler ve sorumlular

- Transmittals and owners. Keep it open until disposition is evidenced.
- Gönderimler ve sorumlular. Sonuç kanıtlanana kadar açık tutun.

## v1.13.5 — Revision impact and field drawings / Revizyon etkisi ve saha resimleri

- Revision impact and field drawings. Verify the release scope, hold points and distribution first.
- Revizyon etkisi ve saha resimleri. Önce yayın kapsamını, bekleme noktalarını ve dağıtımı doğrulayın.

## v1.13.4 — Document links and requirements / Belge ilişkileri ve gereklilikler

- Document links and requirements. Check the PO and due trigger before marking it missing.
- Belge ilişkileri ve gereklilikler. Eksik saymadan önce sipariş ve termin koşulunu kontrol edin.

## v1.13.3 — Register and duplicates / Belge takibi ve mükerrer dosyalar

- Register and duplicates. Compare names and SHA-256 locally. Keep both originals.
- Belge takibi ve mükerrer dosyalar. Ad ve SHA-256 değerlerini yerelde karşılaştırın. İki asıl dosyayı da koruyun.

## v1.13.2 — Project folders and classification / Proje klasörleri ve sınıflandırma

- Project folders and classification. Reuse existing paths and preview only needed folders.
- Proje klasörleri ve sınıflandırma. Mevcut yolları koruyup yalnızca gereken klasörleri önerin.

## v1.13.1 — Master Document Register / Ana belge takip tablosu

- Track each file version, project path, dates and approval evidence in one workbook.
- Her dosya sürümünü, proje yolunu, tarihleri ve onay dayanaklarını tek çalışma kitabında izleyin.

## v1.13.0 — Project document review and cross-checking / Proje belgelerinin incelenmesi ve çapraz kontrolü

- Review available sources, compare revisions and scope, cite discrepancies and transfer selected findings to existing registers. File reading depends on the host assistant.
- Mevcut belgeleri inceleyin, revizyon ve kapsam farklarını dayanaklarıyla karşılaştırın ve seçtiğiniz bulguları mevcut kayıtlara aktarın. Dosya okuma imkânı kullanılan asistana bağlıdır.

## v1.12.1 — Chat command prefix and help / Sohbet komutlarında ön ek ve yardım

- Breaking change. Prefix all chat shortcuts with `mb`. Use `mb help` for examples. Plain language, project records and Python commands remain unchanged.
- Kısa sohbet komutları artık `mb` ön eki gerektirir. Eski kısaltmalar kaldırıldı. Örnekler için `mb help` yazın. Doğal dil, proje kayıtları ve Python komutları korunur.

## v1.12.0 — Setup and Excel import / Kurulum ve Excel aktarımı

- Compare intake data, resume from verified records and apply selected changes. The optional Python helper fills five supported blank charter fields. Existing workbooks remain compatible.
- Form verilerini karşılaştırın, doğrulanmış kayıtlardan devam edin ve seçilen değişiklikleri uygulayın. İsteğe bağlı Python aracı proje tanımında desteklenen beş boş alanı doldurur. Mevcut formlar korunur.

## v1.11.0 — Workflows and approval matrix / İş akışları ve onay matrisi

- Added 20 reference workflows, 12 requests and an optional approval matrix. Daily and weekly reports separate waiting time from overdue days and flag hold points. Evidence checks never grant operational authority.
- 20 örnek iş akışı, 12 komut ve isteğe bağlı onay matrisi eklendi. Günlük ve haftalık raporlar bekleme ile gecikmeyi ayırır, açık bekleme noktalarını gösterir. Kanıt incelemesi operasyon yetkisi vermez.

## v1.10.0 — Modules and custom fields / Modüller ve özel alanlar

- Hide routine module details, group insulation work and preserve critical alerts. Reuse existing columns or define and check custom fields without replacing register tables.
- Modüllerin rutin ayrıntılarını gizleyin, izolasyonu ayrı gruplayın ve kritik uyarıları koruyun. Ana tabloları değiştirmeden mevcut sütunları kullanın veya özel alan tanımlayıp denetleyin.

## v1.9.1 — English-first bilingual documentation / Önce İngilizce, ardından Türkçe belgeler

- GitHub descriptions, release notes and public guides now show English first and Turkish second.
- GitHub açıklamaları, sürüm notları ve kullanıcı belgelerinde önce İngilizce, ardından Türkçe gösterilir.

## v1.9.0 — Project-specific milestones / Projeye özel kilometre taşları, etki kontrolü, faaliyet bağlantıları ve geçmiş

- Added hull-specific milestone selection, impact preview and history in register 01. Existing trackers work without migration.
- Tekneye özel kilometre taşı seçimleri, kayıt öncesi etki kontrolü ve geçmiş takibi mevcut 01 dosyasına eklendi. Yeni zorunlu alan yok.

## v1.8.0 — Project settings and user preferences / Proje ayarları, tercih kaynakları, kişisel görünüm, geçmiş ve geri alma

- Added layered settings, personal views, one-report language choices, source tracing, history and undo. The intake workbook is unchanged.
- Proje ayarları, kişisel görünüm, tek rapor için dil seçimi, ayar kaynağı, değişiklik geçmişi ve geri alma eklendi. Excel formu değişmedi.

## v1.7.0 — Weekly work plan and daily project assistant / Haftalık plan, planlanan ve gerçekleşen iş takibi, dosyasız günlük özet ve vardiya devri

- Added one editable weekly plan, progress comparisons, carryovers and role-aware daily views with shift handover. No daily files required.
- Tek haftalık plana saha notlarından veri girişi, plan ve gerçekleşme karşılaştırması, açık iş devri ve görev odaklı günlük özet eklendi. Günlük dosya gerekmez.

## v1.6.3 — Software roadmap and shipbuilding terminology / Kalıcı yol haritası, Türkçe rapor dili ve profil önizlemesi

- Added a maintained roadmap and Turkish shipyard reporting guidance. Use `--lang en` for English CLI previews.
- Kalıcı yol haritası ve Türkçe gemi inşa terminolojisi eklendi. Profil önizlemesinde İngilizce çıktı için `--lang en` kullanın.

## v1.6.2 — P0-03 personal context / P0-03 profil önceliği ve kapsam tercihleri

- Prioritize P0-03 with one contextual question. Support exclusions, task-specific ordering and general assistance with an empty profile. Updated both Excel files without new fields.
- P0-03 tek soruyla önceliklendirildi. Kapsam dışı konular ve göreve göre sıralama eklendi. İki Excel dosyası yeni alan eklenmeden güncellendi.

## v1.6.1 — Project responsibilities and professional background / Meslek, organizasyon, görev ve disiplin ayrımı

- Separate professional background, represented organization, duties and disciplines. Remove the profession-to-stability shortcut. No workbook migration required.
- Meslek, organizasyon, görev ve disiplin ayrıldı. Klas sörveyi ve stabilite takibi ayrı iş alanlarıdır. Excel P0-03 ve eski yanıtlar korunur.

## v1.6.0 — Role-aware assistance / Göreve göre yardım

- Optional role-aware reports and next steps, including mixed roles, one-off perspectives and reset. Reuses P0-03.
- Göreve göre raporlama, birden çok görev, tek rapor için bakış açısı ve sıfırlama eklendi. Mevcut P0-03 kullanılır.

## v1.5.0 — Universal AI support / Tek dosyalık evrensel sürüm ve ajan girişleri

- Added a portable chat attachment, shared instruction entry points, cross-tool handovers and read-only draft behavior. Existing trackers and workbooks remain compatible.
- Tek dosyalık sohbet sürümü, ortak ajan talimatları, araçlar arası devir ve yazma erişimi olmayan ortamlar için taslak akışı eklendi.

## v1.4.0 — Pre-delivery management / Son havuz ve teslim öncesi inceleme

- Integrated pre-delivery evidence review in delivery. No new required fields.
- Teslim öncesi inceleme mevcut delivery komutuna bağlandı. Yeni zorunlu alan yok.

## v1.3.0 — Master Newbuilding Activity List / 81 faaliyet ve aşama incelemesi

- Added a lifecycle reference, phase review and bilingual command examples.
- Ana faaliyet listesi, kısa aşama incelemesi ve örnekli komutlar eklendi.

## v1.2.2 — Excel project intake / Excel başlangıç formu ve örnek tekne

- Turkish Excel intake template, synthetic tug example and agent-assisted review before saving.
- Excel başlangıç formu, örnek römorkör ve kayıt öncesi inceleme akışı eklendi.

## v1.2.1 — User guides and FAQs / İki dilde kullanım kılavuzu, SSS ve P0–P3 görüşmesi

- Add Turkish and English guides, FAQs and a 20-question P0–P3 intake prompt. Skill behavior remains at v1.2.0.
- Türkçe ve İngilizce kılavuzlar, SSS ve 20 soruluk P0–P3 görüşme istemi eklendi. Beceri davranışı değişmedi.

## v1.2.0 — Vessel profiles / 17 gemi tipi ve özel profil

- Add 17 vessel types, a custom template, multi-profile scope in charter 00 and an optional read-only Python preview. No tracker migration required.
- 17 gemi tipi, özel profil şablonu, çoklu seçim ve salt okunur önizleme eklendi. Mevcut takip dosyaları korunur.

## v1.1.1 — Community Edition licensing / Topluluk sürümü lisansı · 2026-12-21

- Community Edition now uses AGPL-3.0-only for the combined release. Preserve the original MIT notice. Review [licensing](LICENSING.md) before upgrading.
- Add guidance for commercial licensing, contributions, branding, marine safety and public examples. No register migration required.
- Lisans kapsamı, ticari talepler, katkı izinleri, marka, denizcilik emniyeti ve örnek veri paylaşımı açıklandı. Takip kayıtları değişmedi.

## v1.1.0 — Project memory and context / Proje hafızası ve oturum devri

- Add five hull-specific memory templates, read-only resume and explicit checkpoint.
- Extend init and log with a verified handover. Install the entire skill directory.
- Tekneye özel hafıza ve oturum devri eklendi. Mevcut 14 takip şablonu değişmedi.
- Upgrade / Geçiş — [README](README.md#memory)

## v1.0.0 — Initial release / 14 takip dosyası ve ortak talimatlar

Original 18-file release with 14 registers. İlk sürüm, 14 takip şablonu ve toplam 18 dosya.
