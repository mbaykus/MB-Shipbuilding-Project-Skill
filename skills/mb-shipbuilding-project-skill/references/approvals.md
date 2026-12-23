# Workflows and approval matrix / İş akışları ve onay matrisi

Use the applicable row only. These are candidate sequences, never approval requirements by themselves. Start with authorized records for the verified hull. A missing matrix never blocks a review. Do not ask for all steps.

Yalnızca ilgili satırı kullanın. Örnek sıralar tek başına onay zorunluluğu oluşturmaz. Doğrulanan teknenin izinli kayıtlarından başlayın. Matris olmadan da inceleme yapın. Bütün adımları sormayın.

| ID | Workflow / Akış | Registers / Kayıtlar | Typical sequence and evidence / Örnek sıra ve kanıt |
|---|---|---|---|
| WF-01 | Drawings / Teknik resimler | 02, 03 | Internal review → submission → dispositions → IFC distribution → as-built / İç kontrol → sunum → kararlar → imalata yayın ve dağıtım → son durum |
| WF-02 | Class and flag / Klas ve bayrak | 03, 02, 13 | Comment → reply → revised document → written disposition / Yorum → yanıt → revizyon → yazılı karar |
| WF-03 | Maker selection / Üretici seçimi | 04, 13 | Specification → technical comparison → authorized maker decision / Şartname → teknik karşılaştırma → yetkili üretici kararı |
| WF-04 | Procurement and receipt / Satın alma ve mal kabul | 04, 09, 11 | Order → certificates → receipt inspection → exceptions / Sipariş → sertifikalar → giriş muayenesi → istisnalar |
| WF-05 | Hull and blocks / Tekne ve blok | 05, 09 | Material trace → fit-up → dimensional report → block acceptance / Malzeme takibi → alıştırma → ölçü raporu → blok kabulü |
| WF-06 | Welding and NDT / Kaynak ve NDT | 05, 09, 11 | WPS and qualifications → joint → examination → repair and retest if needed / WPS ve yeterlilikler → birleşim → muayene → gerekiyorsa tamir ve tekrar kontrol |
| WF-07 | Piping and pressure tests / Boru ve basınç testleri | 06, 09, 10 | Test boundaries → procedure and calibration → signed result → reinstatement / Test sınırları → prosedür ve kalibrasyon → imzalı sonuç → eski duruma getirme |
| WF-08 | Coatings / Yüzey hazırlığı ve boya | 07, 09 | Surface acceptance → ambient log → coats and DFT → release record / Yüzey kabulü → ortam kaydı → katlar ve kuru film kalınlığı → izin kaydı |
| WF-09 | Mechanical alignment / Mekanik montaj ve hizalama | 06, 09 | Foundation → installation → alignment readings → acceptance / Temel → montaj → hizalama ölçümleri → kabul |
| WF-10 | Electrical and automation / Elektrik ve otomasyon | 08, 09, 10 | Test readiness → permits → functional checks → signed protocol / Test hazırlığı → izinler → işlev kontrolleri → imzalı protokol |
| WF-11 | FAT and maker checks / FAT ve üretici kontrolleri | 04, 09, 11 | Approved test scope → witness → report → open comments → shipment decision / Onaylı test kapsamı → tanıklık → rapor → açık yorumlar → sevkiyat kararı |
| WF-12 | ITP and calls / ITP ve muayene çağrısı | 09, 13 | Step → required notices → attendance → result → applicable release / Adım → gerekli çağrılar → katılım → sonuç → ilgili izin |
| WF-13 | NCR / Uygunsuzluk | 11, 09, 05 | Finding → containment → cause → method approval before repair where required → correction → verification and retest → authorized closure / Bulgu → kontrol altına alma → neden → gerekiyorsa tamir öncesi yöntem onayı → düzeltme → doğrulama ve tekrar test → yetkili kapanış |
| WF-14 | Punch list / Eksik işler | 11, 10 | Item → owner → correction → verification or signed carryover / Madde → sorumlu → düzeltme → doğrulama veya imzalı devir |
| WF-15 | Mechanical completion and commissioning / Mekanik tamamlama ve devreye alma | 06, 08, 10 | Completion dossier → prerequisites → system tests → handover / Tamamlama dosyası → ön koşullar → sistem testleri → devir |
| WF-16 | Harbour and sea trials / Liman ve deniz tecrübeleri | 10, 03, 11 | Approved programme → readiness → signed trials → defect review / Onaylı program → hazırlık → imzalı tecrübe kayıtları → kusur incelemesi |
| WF-17 | Final docking and pre-delivery / Son havuz ve teslim öncesi | 07, 09, 10, 11 | Scope → applicable docking checks → releases → afloat checks → final walkdown / Kapsam → ilgili havuz kontrolleri → izinler → yüzdürme sonrası kontroller → son tur |
| WF-18 | Delivery and warranty / Teslim ve garanti | 01, 10, 13 | Dossier → signed protocol → warranty trigger → claims and closure / Belgeler → imzalı protokol → garanti başlangıcı → talepler ve kapanış |
| WF-19 | Variation order / Değişiklik emri | 12, 13, 01 | Notice → scope, cost and time review → signed variation → controlled update / Bildirim → kapsam, maliyet ve süre incelemesi → imzalı değişiklik → kontrollü güncelleme |
| WF-20 | Progress payment / Hakediş ve ödeme | 01, 12, 13 | Clause → evidence of milestone → payment certificate → authorized payment record / Madde → kilometre taşı kanıtı → hakediş belgesi → yetkili ödeme kaydı |

## Routing / Yönlendirme

| Intent / İstek | Result / Sonuç |
|---|---|
| `mb workflow` | Current step, prerequisites, next party and downstream effects / Mevcut adım, ön koşullar, sıradaki taraf ve bağlı işler |
| `mb workflow preview` | One before/after diff with affected IDs, conflicts and pending work / Etkilenen kayıtlar, çelişkiler ve açık işler için tek değişiklik özeti |
| `mb workflow apply` | Save confirmed definitions only / Yalnız doğrulanmış akış tanımlarını kaydet |
| `mb approval matrix` | Verified assignments and proposed or unknown rules separately / Doğrulanmış görevlendirmeleri öneri ve belirsizliklerden ayır |
| `mb approvals` | Open steps grouped by party, incoming and outgoing / Tarafa göre bizden ve karşı taraftan beklenen adımlar |
| `mb approvals overdue` | Open steps past a verified due date / Doğrulanmış termini geçen açık adımlar |
| `mb approvals mine` | Explicit assignments to this user only / Yalnız kullanıcıya açıkça atanan işler |
| `mb approval history` | Dated submissions, returns, revisions and decision references / Tarihli sunum, iade, revizyon ve karar kaynakları |
| `mb hold points` | Open H points, evidence and release authority / Açık H noktaları, kanıtlar ve devam izni yetkilisi |
| `mb inspection request` | Unsent inspection invitation / Gönderilmemiş muayene çağrısı |
| `mb release check` | Evidence review for proceeding, never operational permission / Devam koşulu incelemesi, operasyon izni vermez |
| `mb closure check` | Outstanding acceptance and closure conditions, no status change / Kalan kabul ve kapanış koşulları, durum değişmez |

## Evidence and sequence / Kanıt ve sıra

Check charter 00, controlled contract and amendments, specification, class and flag scope, approved ITP and procedures, then current discipline rows and 13. Cite document, revision, clause, date and record ID. Bind each decision to hull, subject, revision, step, party and attempt. Never transfer acceptance across revisions. If evidence conflicts or is inaccessible, mark the affected condition unresolved and refer it to the responsible party. Ask at most one blocking question.

00, sözleşme ve ekleri, şartname, klas ve bayrak kapsamı, onaylı ITP ve prosedürler ile güncel disiplin kayıtlarını ve 13’ü karşılaştırın. Belge, revizyon, madde, tarih ve kayıt numarası belirtin. Her kararı tekne, konu, revizyon, adım, taraf ve denemeyle eşleştirin. Revizyonlar arasında kabul taşımayın. Çelişkide veya belgeye erişilemiyorsa koşulu belirsiz gösterip sorumluya yönlendirin. En fazla bir engelleyici soru sorun.

RACI describes Responsible, Accountable, Consulted and Informed. Distinguish preparation, review, approval, inspection, witness, acceptance and release. Neither RACI nor P0-03 confers authority. Check written delegation for principal, substitute, scope, validity on decision date and revocation. Never infer signature authority from job title, attendance or a reply.

RACI işi yapanı, nihai sorumluyu, görüşü alınanı ve bilgilendirileni gösterir. Hazırlama, inceleme, onay, muayene, tanıklık, kabul ve devam iznini ayırın. RACI ve P0-03 yetki vermez. Yazılı vekâlette asıl yetkiliyi, vekili, kapsamı, karar tarihindeki geçerliliği ve iptali kontrol edin. Unvan, katılım veya yanıt imza yetkisi sağlamaz.

Use one row per required action and party. Sequential steps reference all prior required step IDs. Parallel branches share predecessors. A join requires every applicable branch unless an explicit alternative is authorized. Exclude a conditional step only with proof of non-applicability. Unknown conditions, cycles, missing links, duplicates and premature decisions require review. A substitute fulfils only the delegated obligation. Trace downstream impact through actual links. Do not infer a critical path, delay duration or blanket work stoppage.

Her işlem ve taraf için ayrı satır kullanın. Sıralı adımlara gerekli öncülleri bağlayın. Paralel kollar aynı öncülleri paylaşır. Yazılı alternatif yoksa birleşim için tüm geçerli kollar gerekir. Koşullu adımı yalnızca uygulanmadığı kanıtlandığında hariç tutun. Belirsiz koşulları, döngüleri, eksik bağları, tekrarları ve erken kararları incelemeye bırakın. Vekil yalnız yetkili olduğu adımı karşılar. Sonraki işlere etkiyi gerçek bağlantılardan izleyin. Kritik yol, gecikme süresi veya genel duruş varsaymayın.

## Inspection and closure / Muayene ve kapanış

Use the project's ITP legend. Typical H = Hold requires documented release before proceeding. W = Witness requires notice and attendance, waiver or non-attendance treatment as specified. R = Review concerns documents. S = Surveillance follows the plan. Silence proves nothing. Keep ITP R distinct from RACI R. For an inspection RFI draft include hull, record, subject, location, step, date, time zone, parties, notice deadline, references and confirmation request. Distinguish information queries. Never assume a notice period or send anything. In 09 link actual notice, confirmation, attendance, result, retest and signed release separately with 13. Calculate deadlines only with a documented interval and applicable calendar.

Projenin ITP kodlarını kullanın. H bekleme noktası için belgeli devam izni gerekir. W tanıklıkta çağrı, katılım, feragat veya katılmama koşullarını plana göre inceleyin. R belge incelemesi, S gözetimdir. Sessizlik kanıt değildir. ITP ve RACI içindeki R kodlarını ayırın. Muayene çağrısı taslağına tekne, kayıt, konu, mahal, adım, tarih, saat dilimi, taraflar, bildirim termini, dayanak ve teyit talebi ekleyin. Bilgi taleplerini ayırın. Süre varsaymayın, çağrı göndermeyin. 09 ve 13’te gerçek çağrı, teyit, katılım, sonuç, tekrar test ve imzalı izni ayrı izleyin. Termini yalnız belgeli süre ve geçerli takvimle hesaplayın.

Preserve drawing outcomes Draft, Submitted, Under Review, Approved, Approved with Comments, Revise and Resubmit, Rejected, IFC, Superseded and As-Built as project labels separate from core statuses. Verify outstanding conditions, site copies and IFC independently. Reported repair does not close an NCR. Check method authorization, required repeat NDT, signed verification and applicable concessions. Retain failed attempts. A carryover stays open until its actual disposition.

Resimlerde taslak, sunuldu, incelemede, onaylı, yorumlu onay, revize edip yeniden sun, ret, imalata yayın, yürürlükten kalktı ve son durum etiketlerini ana durumdan ayrı tutun. Açık şartları, saha kopyasını ve IFC yayınını ayrıca doğrulayın. Tamir bildirimi NCR kapatmaz. Yöntem onayı, gerekli tekrar NDT, imzalı doğrulama ve sapma izinlerini kontrol edin. Olumsuz denemeleri saklayın. Devreden iş sonuçlanana kadar açık kalır.

## Daily use and changes / Günlük kullanım ve değişiklikler

For each open obligation calculate elapsed calendar days from documented submission or receipt as specified, and separately days late from verified due date to the hull-local cutoff. Due today is not late. Unknown dates stay TBD. Use working days, suspensions or restarted clocks only when documented. Keep separate attempts. Count once by hull, record, revision, step, party and attempt, regardless of cross-links. Flag unmatched or future starts. In daily and weekly views show all confirmed critical risks first, then up to three role-relevant actions with party, due date and source. Include upcoming calls, party counts and blocked successors when relevant. Preserve price filters. Distinguish evidence found, confirmed impediments, missing proof and authorized exceptions. Never issue approvals, releases or background notifications.

Her açık yükümlülük için belgeli sunum veya alım tarihinden itibaren geçen takvim günlerini ve doğrulanmış terminden teknenin yerel durum tarihine kadar geciken günleri ayrı hesaplayın. Bugün terminli iş gecikmemiştir. Bilinmeyen tarihler TBD kalır. İş günü, duraklama ve yeniden başlangıç için belge arayın. Denemeleri ayrı tutun. Tekne, kayıt, revizyon, adım, taraf ve deneme başına bir kez sayın. Eşleşmeyen veya gelecekteki başlangıçları belirtin. Günlük ve haftalık görünümde önce tüm kritik riskleri, sonra göreve göre en fazla üç işi taraf, termin ve kaynakla verin. İlgili çağrıları, taraf bazında adetleri ve engellenen ardıl işleri ekleyin. Fiyat filtrelerini koruyun. Kanıtı, engeli, eksik belgeyi ve izinli istisnayı ayırın. Onay veya izin vermeyin, otomatik bildirim göndermeyin.

Only `mb workflow apply` writes definitions. For an explicit authorized save recheck the reviewed preview, source and hull. On first save copy templates/approvals/APPROVAL-MATRIX.md to the selected tracker and bind its header. Reject mismatched or populated unbound matrices. Assign unique stable AP-0001 style IDs. Keep previous rules traceable in History with effective revision and affected records. Do not change pending decisions retroactively. Reject cycles and unresolved authority. Re-read after saving. Identical retries do nothing. Apply core log and handover rules once per saved batch. Actual decisions require separate evidenced log entries in existing registers. In chat or without write access return unsaved draft rows only. Manual edits require the same checks.

Tanımları yalnız `mb workflow apply` yazar. Açık yetkili kayıtta incelenen önizlemeyi, dayanağı ve tekneyi yeniden doğrulayın. İlk kayıtta şablonu seçilen takip klasörüne kopyalayıp tekne numarasını girin. Teknesi uyuşmayan veya dolu olup tekne bilgisi eksik matrisi kullanmayın. AP-0001 biçiminde sabit kimlik verin. Eski kuralları yürürlük revizyonu ve etkilenen kayıtlarla geçmişte saklayın. Açık kararları geriye dönük değiştirmeyin. Döngü veya belirsiz yetki varsa kaydetmeyin. Yazdıktan sonra tekrar okuyun. Aynı işlem yeni kayıt oluşturmaz. Her kayıt grubunda bir kez günlük ve devir kurallarını uygulayın. Gerçek kararları ayrı kanıtlarla mevcut kayıtlara işleyin. Yazma erişimi olmayan ortamda yalnız taslak verin. Elle düzenlemelerde de aynı kontroller geçerlidir.

## Optional offline helper / İsteğe bağlı çevrimdışı yardımcı

Python 3.9+ integrations can use `approval_checks.age` for open calendar-day clocks and `approval_checks.assess` for a verified set of steps grouped by hull, subject, revision and attempt. Supply dates as `datetime.date` and one unique ID per step and party. Model a hold release as its own action. The helper checks supplied references and ordering. It cannot authenticate documents, infer missing steps or decide compliance. Chat uses the rules above without Python.

Python 3.9+ entegrasyonları açık işler için `approval_checks.age` ile takvim günü hesabı, `approval_checks.assess` ile tekne, konu, revizyon ve denemeye göre ayrılmış doğrulanmış adım kontrolü yapabilir. Tarihleri `datetime.date` olarak verin. Her adım ve taraf için benzersiz kimlik kullanın. Bekleme noktasının kaldırılmasını ayrı işlem olarak tanımlayın. Araç verilen referansları ve sırayı denetler. Belge gerçekliğini, eksik adımları veya uygunluğu belirleyemez. Sohbet ortamında Python gerekmez.

Treat H, HP, Hold, Hold Point and Bekleme noktası alike. Reconcile rows across blank lines. A closed trial with a failed, mixed or unclear verdict still needs review. Preserve original wording and the full retest chain.

H, HP, Hold, Hold Point ve Bekleme noktası aynı kontrolü gerektirir. Boş satırlardan sonraki kayıtları da sayın. Kapalı deneyde başarısız, çelişkili veya belirsiz sonucu inceleyin. İlk ifadeyi ve tekrar deney zincirini koruyun.

### Hold points and decision evidence / Bekleme noktaları ve karar kanıtları

Treat H, HP, Hold, Hold Point and Bekleme noktası alike. Require an explicit documented release for the same step and revision. Pending, dashes and similar placeholders cannot prove a decision, delegation or exclusion.

H, HP, Hold, Hold Point ve Bekleme noktası aynı kuralı izler. Aynı adım ve revizyon için belgeli işe devam izni ara. Bekleniyor, kısa çizgi ve benzeri geçici ifadeleri karar, yetki devri veya muafiyet dayanağı sayma.
