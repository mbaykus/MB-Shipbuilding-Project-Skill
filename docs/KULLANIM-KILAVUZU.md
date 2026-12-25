# MB Shipbuilding Project Skill · User guide / Kullanım kılavuzu · v1.47.1

[One-topic chat / Tek konulu sohbet](UNIVERSAL.md#one-topic) · [AI pilot / Yapay zekâ pilotu](VALIDATION.md) · Keep the complete skill directory in editors. In chat, use MB-Universal.txt for full instructions or MB-Quick.txt for short read-only reviews.

Editörlerde skill klasörünü eksiksiz tutun. Sohbette tam talimatlar için MB-Universal.txt, kısa ve salt okunur incelemeler için MB-Quick.txt kullanın.

[Find a command / Komut bul](#task-index) · [Home / Ana sayfa](../README.md) · [FAQ / SSS](FAQ.md)

[Company templates / Şirket şablonları](#company-templates) · [Sister ship setup / Kardeş gemi kurulumu](#sister-ships) · [Session handover / Oturum devri](#handover) · [System handover / Sistem teslimi](#system-handover)

v1.47.1 includes document review and Excel intake. Examples are fictional. Start in a disposable project. Use “show a draft only” to avoid edits.

[Start in any AI assistant](UNIVERSAL.md#english) · [Single text attachment](../MB-Universal.txt)

Use ordinary text in ChatGPT, Gemini, Claude or another assistant. Only short commands require the mb prefix. In read-only chats all write requests produce drafts. The write column assumes authorized workspace access.

**v1.47.1** — Belge incelemesini ve Excel ile toplu girişi kapsar. Örnek proje NB-DEMO kurgusaldır. Önce boş bir deneme klasöründe çalışın. Aşağıdaki alıntıları ajana iletebilirsiniz. Dosya değişikliği istemiyorsanız “Yalnızca taslak göster” ekleyin.

[Kurulum](#kurulum) · [Belge inceleme](#document-review) · [P0–P3 giriş](#adım-adım-bilgi-girişi) · [İlk kayıt](#kayıt-örneği) · [Kilometre taşları](#kilometre-taşları) · [Modüller](#modüller) · [Özel alanlar](#özel-alanlar) · [Oturum devri](#oturum-devri)

[Herhangi bir yapay zekâda başlayın](UNIVERSAL.md#türkçe) · [Tek dosya](../MB-Universal.txt)

ChatGPT, Gemini, Claude veya başka bir asistana örnekleri doğrudan yazın. Ön ek gerekmez. Yazma sütunu izinli çalışma klasörü için geçerlidir. Salt okunur sohbetlerde değişiklikler taslak olarak verilir.

## P0-03 · Personalize the answer

> Which party do you represent on this project and what work do you cover?

For tailored work, the assistant checks known context before asking this once. Type a single sentence in chat or Form!C7. The profile sets priorities without changing project requirements. Leave C7 blank for general help. The summary counts this as skipped. Existing workbooks remain usable.

“I cover machinery and piping for the owner. Exclude commercial detail.” Expect inspection evidence and open tests before budget questions. Critical delivery dependencies stay visible without prices. “Include payment dates but keep amounts hidden” narrows the exclusion. Use `mb role` to check it or `mb role reset` to clear all preferences for this conversation.

Say “I’m a pipe fitter. What needs attention?” or use your own P0-03 in the Excel form. No selection is required. [Role examples](../skills/mb-shipbuilding-project-skill/references/roles.md) cover both duties and disciplines. Use your own wording or combine duties.

Your profession, organization, project roles and disciplines are independent. Use one sentence in chat or in the existing P0-03 cell. No extra fields are required.

- “I am a naval architect.” General help. No assumed stability or approval work.
- “I am a naval architect working as a class surveyor.” Review assigned survey evidence and open class items.
- “I represent the yard as production engineer for piping.” Prioritize pipe work and dependencies without adding machinery installation.
- “I also coordinate commissioning.” Add that duty. “I no longer coordinate commissioning” removes it.

Use `mb role` to check the interpretation. Corrections apply in this conversation. Existing single labels still work.

| Example | Result |
|---|---|
| `mb role` | Show current perspective |
| `mb role commissioning engineer` | Prioritize test prerequisites in this conversation |
| `mb weekly as planner for this report only` | Emphasize dates and dependencies once |
| `mb role reset` | Restore general answers |

A role changes emphasis only. Access and approval rights stay unchanged. Ask for a personal handover when switching tools.

## P0-03 · Göreve göre yardım

> Bu projede hangi tarafı temsil ediyorsunuz ve hangi işlerden sorumlusunuz?

Kişisel yardım istediğinizde ajan önce mevcut bilgileri kullanır. Gerekirse yukarıdaki soruyu bir kez sorar. Sohbete veya Form sayfasındaki C7 hücresine tek cümle yazın. Boş bırakırsanız genel yardım devam eder ve özet bu alanı atlanmış sayar. Eski formlar da kullanılabilir.

“Armatör adına makine ve boru işlerini takip ediyorum. Ticari ayrıntıları hariç tut.” Ajan muayene kanıtlarını ve açık testleri öne alır. Fiyat sormaz. Teslimi etkileyen bir bağımlılığı tutar vermeden belirtir. “Ödeme tarihlerini göster ama tutarları gizle” diyerek kapsamı daraltabilirsiniz. `mb role` tercihlerinizi gösterir. `mb role reset` bu sohbetteki profili ve kapsam dışı konuları temizler.

“Ben borucuyum. Bugün neyi takip edeyim?” demeniz yeterli. Excel’deki kendi P0-03 yanıtınızı da kullanabilirsiniz. [Görev ve disiplin örnekleri](../skills/mb-shipbuilding-project-skill/references/roles.md) var. Listeden seçim zorunlu değildir. “Hem çarkçıyım hem devreye almayı takip ediyorum” gibi bir ifade de geçerlidir.

Meslek, temsil ettiğiniz taraf, projedeki görevler ve disiplinler ayrı değerlendirilir. Sohbete veya Excel’deki mevcut P0-03 hücresine tek cümle yazabilirsiniz.

- “Gemi inşa mühendisiyim.” Genel yardım alırsınız. Stabilite veya onay görevi varsayılmaz.
- “Gemi inşa mühendisiyim, klas sörveyörüyüm.” Atanmış sörveyler ve açık klas maddeleri öne çıkar.
- “Tersane adına boru donatımı üretim mühendisiyim.” Boru imalatı ve bağımlılıkları öne çıkar. Makine montajı ayrıca eklenmez.
- “Devreye almayı da koordine ediyorum.” Bu görev eklenir. “Artık devreye almayı takip etmiyorum” diyerek çıkarabilirsiniz.

`mb role` yazarak nasıl anlaşıldığınızı kontrol edin. Düzeltmeler bu sohbette geçerlidir. Önceki tek ifadeli yanıtlar da kullanılabilir.

| Örnek | Sonuç |
|---|---|
| `mb role` | Şu anki bakış açısını gösterir |
| `mb role start-upçı` | Bu sohbette test ön koşullarını öne alır |
| `mb weekly sadece bu raporu planlamacı gözüyle hazırla` | Bir defaya mahsus tarih ve bağımlılıkları öne alır |
| `mb role reset` | Genel anlatıma döner |

Rol, dosya erişimi veya onay yetkisi vermez. Ortak proje kayıtlarına yazılmaz. Araç değiştirirken kişisel devir özetine rolünüzü eklemesini isteyebilirsiniz.

## Report language

“Review open NCRs in English” selects English. Mixed Turkish-English requests default to Turkish while retaining equipment IDs, units and accepted abbreviations. Use `python3 skills/mb-shipbuilding-project-skill/preview.py 08 --lang en` for the English offline preview. Custom text remains as supplied. Ask “Show the [software roadmap](../ROADMAP.md)” for the current and proposed versions.

## Rapor ve ekran dili

“Main engine first start öncesi açık işleri göster” dediğinizde başlık “Ana makinenin ilk çalıştırması öncesi açık işler” olur. “Bu raporu armatöre İngilizce hazırla” diyerek tek raporun dilini değiştirebilirsiniz. [Terimler ve örnek ekran](../skills/mb-shipbuilding-project-skill/references/terminology.md).

`python3 skills/mb-shipbuilding-project-skill/preview.py 08` römorkör önizlemesini Türkçe gösterir. İngilizce için sonuna `--lang en` ekleyin. Özel profil metinleri girildiği biçimde kalır. “Yol haritasını göster” isteği [yazılım sürümlerini](../ROADMAP.md) özetler.

<a id="task-index"></a>

## Find a command / Komut bul

Use plain language or copy an example. “Review” reads records. “Edit” may write only after the applicable scope and authorization checks. Select a topic with `mb help` for details.

Doğal dille yazın veya örneği kopyalayın. “İncele” kayıtları okur. “Düzenle” yalnız kapsam ve yetki kontrolünden sonra kayıt yapabilir. Konu ayrıntıları için `mb help` kullanın.

| Example / Örnek | Related commands / İlgili komutlar | Result / Sonuç | Effect / Etki |
|---|---|---|---|
| `mb help delivery` | `mb demo` | Examples and fictional data / Örnekler ve kurgusal veri | Review / İncele |
| `mb today` | `mb daily`, `mb tomorrow`, `mb my-tasks`, `mb overdue`, `mb waiting`, `mb follow-up` | Priorities and owners / Öncelikler ve sorumlular | Review / İncele |
| `mb lookahead 14` | `mb weekly`, `mb weekly-plan`, `mb blockers`, `mb missing` | Weekly outlook and gaps / Haftalık görünüm ve eksikler | Review / İncele |
| `mb daily-update` | `mb log`, `mb end-day`, `mb checkpoint` | Changes and handover / Değişiklik ve devir | Edit on request / İstekle düzenle |
| `mb resume` | `mb role`, `mb profile`, `mb intake preview` | Context and setup / Bağlam ve kurulum | Review or session / İncele veya oturum |
| `mb init` | `mb intake apply`, `mb profile apply` | Working tracker / Çalışma kayıtları | Edit / Düzenle |
| `mb sister compare` | `mb templates`, `mb lessons` | Reuse options / Aktarım seçenekleri | Review / İncele |
| `mb modules` | `mb fields`, `mb settings`, `mb milestones`, `mb workflow` | Project options / Proje seçenekleri | Review, edit on request / İncele, istekle düzenle |
| `mb docs compare` | `mb docs check`, `mb rules`, `mb supply` | Revisions and procurement / Revizyonlar ve tedarik | Review / İncele |
| **`mb approvals mine`** | `mb approval matrix`, `mb hold points`, `mb inspection request`, `mb release check`, `mb closure check` | Evidence and draft requests / Kanıt ve taslak talepler | Review / İncele |
| `mb dashboard` | `mb wbs`, `mb progress`, `mb evm`, `mb cpm`, `mb risks` | Schedule and performance / Program ve performans | Review, optional export / İncele, isteğe bağlı dışa aktar |
| `mb spaces TK-01` | `mb handover SW-01`, `mb weight`, `mb review activities` | Outstanding checks / Açık kontroller | Review / İncele |
| `mb final-docking` | `mb docking-checklist`, `mb final-painting`, `mb underwater-inspection`, `mb undocking-review` | Docking evidence / Havuzlama kanıtları | Review / İncele |
| `mb delivery` | `mb pre-delivery`, `mb cosmetic-review` | Delivery blockers / Teslim engelleri | Review / İncele |
| `mb claims` | `mb commercial` | Contract dates or software rights / Sözleşme tarihleri veya yazılım hakları | Review / İncele |

## Commands

Type `mb help` in chat to see commands by task. Try `mb help delivery` to see delivery examples without opening project files. Use `mb delivery` or ask “What blocks vessel delivery?” Short commands require the separate word `mb`. Python terminal examples stay unchanged.

Start with “What comes next?” The [81 activities](../skills/mb-shipbuilding-project-skill/references/activities.md) are a reference. Skip the workbook and guided intake unless helpful. Replace sample IDs, paths and dates. “Draft only” prevents edits.

| Example request | Purpose and expected result | Writes |
|---|---|---|
| `mb init from /data/templates/nb-tracker for NB-DEMO` | Copy missing registers into a new project | Tracker |
| `mb profile` | List types or preview the known type | No |
| `mb profile preview 10 11` | Show combined Ro-Ro and Ro-Pax candidates | No |
| `mb profile apply 10 11` | Save complete profile selection, primary first | 00 and memory |
| `mb profile custom X-barge` | Create a private barge template | profiles/ |
| `mb log Add CL-17 item 4 to 03, owner Design, due 2027-06-10` | Record a class comment and return its ID | 03 and memory |
| `mb review as of 2027-06-11` | Find overdue work, conflicts and missing evidence | No |
| `mb review activities after launch` | Match actual status to candidate next actions | No |
| `mb weekly 2027-06-05 to 2027-06-11` | Summarize the week and lookahead (default 14 days) | No |
| `mb delivery as of 2027-12-01` | Separate blockers, carryovers and missing proof | No |
| `mb checkpoint after manual edits` | Save an evidence-based handover | Memory |
| `mb resume engine delivery` | Recover the last decision and next step | No |

Authorized writes respect hull checks and handover settings. Optional terminal tool from repository root: `python3 skills/mb-shipbuilding-project-skill/preview.py 10 11` prints a read-only table. Append `--custom /private/X-barge.md` to include a local profile.

## Komutlar

Sohbete `mb help` yazın. Komutları iş gruplarına göre görürsünüz. `mb help delivery` proje dosyalarını açmadan teslim örneklerini gösterir. İnceleme için `mb delivery` yazın veya “Geminin teslimini ne engelliyor?” diye sorun. Kısa komutlar `mb` ile başlar. Terminaldeki Python örnekleri aynı kalır.

“Sırada ne var?” diye başlayabilirsiniz. [81 faaliyet](../skills/mb-shipbuilding-project-skill/references/activities.md) başvuru listesidir. Excel ve adım adım görüşme isteğe bağlıdır. Örnek kimlik, yol ve tarihleri değiştirin. Dosya değişikliği istemiyorsanız “yalnızca taslak” deyin.

| Örnek istek | Ne yapar, ne gösterir? | Nereye yazar? |
|---|---|---|
| `mb init /veri/templates/nb-tracker ile NB-DEMO kur` | Eksik takip dosyalarını kopyalar | Takip klasörü |
| `mb profile` | Tipleri veya bilinen tipin önizlemesini gösterir | Yazmaz |
| `mb profile preview 10 11` | Ro-Ro ve Ro-Pax kontrollerini birleştirir | Yazmaz |
| `mb profile apply 10 11` | Tam seçimi ilk kod ana profil olacak şekilde kaydeder | 00 ve hafıza |
| `mb profile custom X-barge` | Özel mavna şablonu oluşturur | profiles/ |
| `mb log CL-17 madde 4 yorumunu 03’e ekle, sorumlu Tasarım, termin 2027-06-10` | Klas yorumunu kaydeder ve kimliğini verir | 03 ve hafıza |
| `mb review 2027-06-11 itibarıyla kontrol et` | Gecikme, çelişki ve eksik kanıtları gösterir | Yazmaz |
| `mb review activities denize indirme sonrası` | Kayda göre sıradaki işleri önerir | Yazmaz |
| `mb weekly 2027-06-05 ile 2027-06-11 arası` | Haftayı ve varsayılan olarak sonraki 14 günü özetler | Yazmaz |
| `mb delivery 2027-12-01 itibarıyla` | Teslim engellerini, devir maddelerini ve eksik kanıtları ayırır | Yazmaz |
| `mb checkpoint elle yaptığım değişiklikleri özetle` | Devir kaydını günceller | Hafıza |
| `mb resume ana makine teslimatı` | Son kararı ve sıradaki işi gösterir | Yazmaz |

Yazma işlemlerinde tekne doğrulaması ve hafıza ayarları geçerlidir. İsteğe bağlı terminal aracı için depo kökünde `python3 skills/mb-shipbuilding-project-skill/preview.py 10 11` çalıştırın. Salt okunur tablo verir. Özel profil için sonuna `--custom /ozel/X-barge.md` ekleyin.

## Before delivery

Ask “What blocks delivery?” or use `mb delivery`. No extra form. The [review](../skills/mb-shipbuilding-project-skill/references/pre-delivery.md) checks applicable evidence. A failed test linked to an NCR is one issue. A missing report alone is a gap. Only authorized personnel release work.

Optional read-only shortcuts work as plain text. Use only the one you need.

| Example | Result |
|---|---|
| `mb pre-delivery as of 2027-12-01` | Same full review as `mb delivery`, with blockers and next actions |
| `mb final-docking before trials` | Compare planned sequence and dock slot with requirements |
| `mb docking-checklist open work only` | Return outstanding dock work and attendance records |
| `mb underwater-inspection stern gear` | Trace seal and propeller findings to evidence |
| `mb final-painting port side` | Compare coating and immersion records with approved limits |
| `mb undocking-review open holds` | List missing signed releases and relevant afloat checks |
| `mb cosmetic-review crew cabins` | List damage, cleanup and handover gaps |

Example: “No final dock is planned. What proof is missing?” Expect the relevant contract reference or accepted alternative to be checked first. No plan alone cannot establish an exemption.

## Teslim öncesi

“Teslimi ne engelliyor?” demek veya `mb delivery` yazmak yeterli. Yeni form gerekmez. [İnceleme](../skills/mb-shipbuilding-project-skill/references/pre-delivery.md) yalnızca ilgili kapsamı ele alır. Başarısız test ile ona bağlı NCR aynı sorun olarak gösterilir. Eksik rapor tek başına testin başarısız olduğunu göstermez. İzinleri yetkili kişiler verir.

Aşağıdaki kısayollar isteğe bağlıdır. Hepsi salt okunur. Örneğin `mb final-painting iskele borda` yalnızca ilgili boya kayıtlarına odaklanır.

| Örnek istek | Ne gösterir? |
|---|---|
| `mb pre-delivery 2027-12-01 itibarıyla` | `mb delivery` ile aynı inceleme, teslim engelleri ve sıradaki işler |
| `mb final-docking tecrübeden önce` | Havuz rezervasyonu ve plan sırasının dayanaklarla uyumu |
| `mb docking-checklist yalnız açık işler` | Eksik havuz işleri ve muayene çağrıları |
| `mb underwater-inspection kıç bölge` | Şaft keçesi ve pervane bulgularının kanıtları |
| `mb final-painting iskele borda` | Boya ölçümleri ve suya indirme aralığının şartnameye göre durumu |
| `mb undocking-review açık bekleme noktaları` | Eksik çıkış izinleri ve ilgili su üstü kontrolleri |
| `mb cosmetic-review personel kamaraları` | Hasar, temizlik ve kabul eksikleri |

Örnek istek — “Son havuz planlanmadı. Hangi kanıt eksik?” Ajan önce sözleşmeyi ve varsa kabul edilmiş alternatif muayeneyi inceler. Takvimde havuz görünmemesi tek başına muafiyet sağlamaz.

## Excel intake

Use the Turkish [blank workbook](../templates/intake/MB-Form.xlsx) for each hull. The [example](../templates/intake/MB-Ornek.xlsx) is fictional. In Form enter answers in C, status in D and source or reason in E. Select Bildirildi for supplied answers, Bilinmiyor for unknowns, Beklemede to defer or Uygulanmaz with justification where allowed. In Olaylar distinguish milestones (Kilometre taşı) from activities (Faaliyet) and indicate payment links separately. Başlangıç summarizes the 20 questions only.

Upload the saved copy to an authorized private session with spreadsheet support. Ask “Review my intake, show conflicts and ask only unanswered questions one by one from P0. Show a draft before saving.” If the agent cannot read Excel, paste both input tables. Keep business records out of public GitHub.

## Excel ile hızlı giriş

Her tekneye ayrı bir [boş form](../templates/intake/MB-Form.xlsx) indirin. [Kurgusal örneği](../templates/intake/MB-Ornek.xlsx) rehber olarak kullanın. Form sayfasında C’ye yanıt, D’ye durum, E’ye dayanak veya gerekçe girin. Yanıt verdiğinizde Bildirildi seçin. Olaylar sayfasında faaliyet, kilometre taşı ve ödeme bağını ayrı belirtin. Başlangıç özeti yalnızca 20 soruyu sayar.

Dosyayı tekne numarasıyla kaydedin ve Excel okuyabilen yetkili özel oturuma yükleyin. “Formu incele, çelişkileri göster, P0’dan başlayarak sadece eksik bilgileri tek tek sor. Kaydetmeden önce taslağı göster.” Excel desteği yoksa Form ve Olaylar tablolarını metin olarak yapıştırın. Dolu formu açık GitHub deposuna yüklemeyin.

## Import and resume

| Request | Example | Result |
|---|---|---|
| `mb intake preview` | Compare this workbook with NB-105. Show conflicts first. | Read-only differences and source cells |
| `mb intake apply` | Save only the reviewed P1-04 and P1-05 changes. | Rechecks the hull and saves authorized changes or returns drafts |
| `mb intake resume` | Continue with the latest form and show only unresolved items. | Rechecks saved rows, skips unchanged values and flags new conflicts |

**Fictional example.** The form reports Türkiye as flag and Türk Loydu as class. The flag already matches. The charter lists another class society. Keep the existing society and check the approved document before changing it. If you pause, retain the handover and provide it with the current form and tracker when you return. For another yard format, ask for a mapping preview first.

## Aktarım ve devam

| Komut | Örnek | Sonuç |
|---|---|---|
| `mb intake preview` | Bu formu NB-105 ile karşılaştır. Önce çelişkileri göster. | Kayıt yapmadan farkları ve kaynak hücreleri gösterir |
| `mb intake apply` | Yalnız incelediğim P1-04 ve P1-05 değişikliklerini kaydet. | Tekneyi yeniden doğrular, izinli değişiklikleri kaydeder veya taslak verir |
| `mb intake resume` | Son formla devam et, yalnız çözülemeyenleri göster. | Kayıtları doğrular, aynı değerleri atlar ve yeni çelişkileri bildirir |

**Kurgusal örnek.** Formda bayrak Türkiye, klas Türk Loydu. Bayrak zaten aynı. Proje tanımında farklı klas kuruluşu var. Mevcut klası koruyun ve değiştirmeden önce onaylı belgeyi kontrol edin. Ara verirseniz devir özetini saklayın, döndüğünüzde güncel form ve takip kayıtlarıyla paylaşın. Farklı tersane tablosu için önce eşleştirme önizlemesi isteyin.

### Optional local tool / İsteğe bağlı yerel araç

<a id="excel-checks"></a>

**Excel input checks** — Only selected visible sheets are read. Each row needs a unique explicit XML row number (`row/@r`, 1–100,000). Gaps are allowed. Cell addresses must be unique and match their row. If an exporter omits row numbers, re-export a separate copy with explicit row numbers. Never guess missing positions or change the original.

**Excel girdi kontrolleri** — Yalnız seçilen görünür sayfalar okunur. Her satırda benzersiz XML satır numarası (`row/@r`, 1–100.000) bulunmalıdır. Arada boşluk olabilir. Hücre adresleri benzersiz olmalı ve satırla eşleşmelidir. Dışa aktarımda numara eksikse satır numaralarını içeren ayrı bir kopya alın. Konumu tahmin etmeyin ve asıl dosyayı değiştirmeyin.

Python 3.9+ reads the standard MB workbook locally. No packages are required. The helper writes only sourced blank components of a private 00 charter for vessel type, flag, class, time zone and currency (P1-01, P1-04, P1-05, P2-04, P2-05). Other fields and events remain for review. Use the exact hull value in 00 and a workbook marked “Onayla düzenleme”. Run in a private terminal. Review the JSON, replace SNAPSHOT with its full token and EDITOR with your identifier. Run the apply line only for IDs you approve. Resume refreshes the token. After manual or local changes use checkpoint for shared memory.

Python 3.9+ standart MB dosyasını yerelde ek paket olmadan okur. Araç özel 00 dosyasında yalnızca kaynaklı ve boş gemi tipi, bayrak, klas, saat dilimi ve para birimi bileşenlerini yazar (P1-01, P1-04, P1-05, P2-04, P2-05). Diğer alanlar ve olaylar incelemeye kalır. 00’daki tekne değerini aynen kullanın ve formda “Onayla düzenleme” seçin. Özel terminalde JSON çıktısını inceleyin. SNAPSHOT yerine tam önizleme kodunu, EDITOR yerine düzenleyen kimliğini yazın. Yalnız onayladığınız kimlikler için apply satırını çalıştırın. Resume kodu yeniler. Elle veya yerel araçla yapılan değişiklikten sonra ortak hafıza için checkpoint kullanın.

```bash
tool=skills/mb-shipbuilding-project-skill/intake.py
python3 "$tool" preview NB-105.xlsx --tracker nb-tracker --hull NB-105
python3 "$tool" apply NB-105.xlsx --tracker nb-tracker --hull NB-105 --snapshot SNAPSHOT --approve P1-04 P1-05 --editor EDITOR
python3 "$tool" resume NB-105.xlsx --tracker nb-tracker --hull NB-105
```

## Installation

For chat, attach MB-Universal.txt and ask your question. For workspace agents, extract the [release](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/releases), open the project and reference skills/mb-shipbuilding-project-skill/SKILL.md. Copy templates/nb-tracker into a private directory for each hull. Check files 00–13, complete charter 00 and try `mb profile preview 08` for a tug. Use `mb profile apply 08` only to save the confirmed selection. See the [profile catalog](../skills/mb-shipbuilding-project-skill/vessel-profiles/README.md).

## Kurulum

Sohbette MB-Universal.txt dosyasını ekleyip sorunuzu yazın. Proje dosyalarını yöneten ajanlarda [sürümü](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/releases) açın ve skills/mb-shipbuilding-project-skill/SKILL.md dosyasını gösterin. Her tekne için özel bir klasöre templates/nb-tracker klasörünü kopyalayın. 00–13 dosyalarını kontrol edin. 00’a tekne bilgilerini girin. Römorkör için `mb profile preview 08` deneyin. Seçim kesinleşince kaydetmek için `mb profile apply 08` kullanın. [Profil kataloğu](../skills/mb-shipbuilding-project-skill/vessel-profiles/README.md)

## Guided intake

Use this prompt after installation. This is a conversation pattern. The software does not enforce these priorities. P0 covers safe identification before saving. P0-03 takes priority for personalization. A blank profile allows general help. P1 is required before relying on the relevant project decision. P2 is needed for the specific calculation or task. P3 is optional. These levels concern missing inputs, not defect severity.

> Work in draft mode. Use the intake table below. Read only permitted sources. Show confirmed answers and their references once. Reuse my P0-03 answer. Ask it once only when needed. Skip unrelated topics and group related decisions in one selection list. Give one example and explain what depends on it. Never copy example values. Accept “unknown” as TBD, “skip” as pending and N/A only with a reason. Verify hull, workspace and write scope before editing. Keep working on independent drafts. Use a milestone matrix with separate payment effects. After each tier show answers, evidence and gaps. At the end show a proposed diff by file. Save only explicitly authorized changes after I say “save”. Respect draft-only scope until I change it.

Copy the table with the prompt if your agent cannot read this guide. Replace 03 with the register for the current task.

| Level | Question | Example | Target | Risk if missing |
|---|---|---|---|---|
| P0 | What is the hull ID? | NB-DEMO | 00 | Writing to the wrong hull |
| P0 | Which tracker is in scope? | NB-DEMO/nb-tracker | Session / Oturum | Editing master templates |
| P0 | Which party do you represent on this project and what work do you cover? | Piping for the owner | Session | General help |
| P0 | Which files may be edited? | Draft only / Yalnız taslak | Session / Oturum | Unauthorized edits |
| P1 | What type of vessel is this? | ASD tug | 00 | Wrong profile |
| P1 | Which contract revision governs? | C-01 Rev B §8 | 00 | Obligations unknown |
| P1 | Which specification governs? | TS-01 Rev C | 00 | Scope unknown |
| P1 | Which flag state applies? | Türkiye | 00 | Incomplete flag review |
| P1 | Which class society applies? | Türk Loydu | 00 | Incomplete class review |
| P1 | What is the approved delivery date? | 2027-12-15 | 00, 01 | No delivery variance |
| P1 | Which schedule is approved? | PLN-01 Rev 2 | 00, 01 | Unverified baseline |
| P1 | Who accepts this milestone? | Owner PM / Armatör PM | 00 | Acceptance pending |
| P1 | Which event triggers payment? | FAT, C-01 §8.2 | 01, 12 | Payment impact unknown |
| P2 | Who owns this task? | Design / Tasarım | 03 | Missing owner |
| P2 | When is it due? | 2027-06-10 | 03 | Unknown lateness |
| P2 | Which document supports it? | CL-17 Rev A §4 | 03 | Evidence missing |
| P2 | Which time zone applies? | Europe/Istanbul | 00 | Cutoff unclear |
| P2 | What is the budget currency? | EUR | 00, 12 | No aggregation |
| P3 | Which report language? | Turkish / Türkçe | Session / Oturum | Language unspecified |
| P3 | Which sections should appear? | QA, Engineering | Session / Oturum | Filter unspecified |

**Example exchange** — Agent asks “Is engine boarding a milestone?” You answer “No, track it as an activity.” Agent then asks “Does the contract link a payment to boarding?” You answer “Unknown.” Keep the payment check pending, request the payment schedule and retain the activity. Never treat silence as a waiver.

Track progress with one line per question, e.g. `P1 | Payment trigger | TBD | Missing schedule | Commercial team | Pending`. Resume by supplying this list and asking for the first pending item.

## Adım adım bilgi girişi

Kurulumdan sonra aşağıdaki istemle başlayın. Öncelikler bu kılavuzun önerdiği görüşme sırasıdır. Yazılım bunları otomatik olarak zorunlu kılmaz. Seviyeler veri ihtiyacını gösterir. Uygunsuzluk dereceleri ayrıca değerlendirilir.

- **P0 · Kayıt öncesi zorunlu.** Tekne, klasör ve yazma kapsamı netleşmeden taslakta kalın. P0-03 kişiselleştirmede önceliklidir. Boş kalması genel yardımı engellemez.
- **P1 · İlgili karar öncesi zorunlu.** Örneğin ödeme dayanağı yoksa ödeme koşulunu doğrulanmış saymayın. Diğer işlere devam edin.
- **P2 · İşleme bağlı zorunlu.** Örneğin gecikme için termin, maliyet toplamı için para birimi gerekir.
- **P3 · İsteğe bağlı.** Dil ve görünüm tercihlerini sonra değiştirebilirsiniz.

> Taslak modunda başla. Aşağıdaki tabloyu kullan. Sadece izin verilen kaynakları oku. Doğrulanmış bilgileri kaynaklarıyla bir kez göster. Mevcut P0-03 yanıtımı kullan. Gerekirse bir kez sor. İlgisiz başlıkları atla ve eksik kararları tek listede sor. Bir örnek ver ve bilgi eksik kalırsa neyin yapılamayacağını açıkla. Örnek değerleri kaydetme. “Bilmiyorum” için TBD yaz, “geç” dediğim soruyu beklemede tut, N/A için gerekçe al. Tekne, klasör veya yazma kapsamı eksikse dosyaya yazma. Bağımsız taslaklara devam et. Kilometre taşlarını ve ödeme etkilerini bir matriste göster. Her seviye sonunda yanıtları, kanıtları ve eksikleri özetle. Sonunda dosya bazında değişiklik taslağını göster. Yalnızca “kaydet” dediğimde izin verdiğim değişiklikleri uygula. Sadece taslak izni verdiysem kapsamı değiştirene kadar yazma.

Ajan kılavuzu okuyamıyorsa tabloyu da isteme ekleyin. 03 örneğini işin takip edildiği dosyayla değiştirin.

| Seviye | Karar satırı | Örnek yanıt | Hedef | Eksik kalırsa |
|---|---|---|---|---|
| P0 | Tekne numarası nedir? | NB-DEMO | 00 | Yanlış tekneye yazma |
| P0 | Çalışma klasörü hangisi? | NB-DEMO/nb-tracker | Session / Oturum | Ana şablonun değişmesi |
| P0 | Bu projede hangi tarafı temsil ediyorsunuz ve hangi işlerden sorumlusunuz? | Armatör adına makine ve boru işlerini takip ediyorum. Fiyatları gösterme. | Oturum | Genel yardım |
| P0 | Hangi dosyalarda değişiklik yapılabilir? | Draft only / Yalnız taslak | Session / Oturum | Yetkisiz değişiklik |
| P1 | Gemi tipi nedir? | ASD tug | 00 | Yanlış profil |
| P1 | Hangi sözleşme revizyonu geçerli? | C-01 Rev B §8 | 00 | Yükümlülük belirsiz |
| P1 | Hangi teknik şartname geçerli? | TS-01 Rev C | 00 | Kapsam belirsiz |
| P1 | Bayrak devleti hangisi? | Türkiye | 00 | Bayrak incelemesi eksik |
| P1 | Klas kuruluşu hangisi? | Türk Loydu | 00 | Klas incelemesi eksik |
| P1 | Onaylı teslim tarihi nedir? | 2027-12-15 | 00, 01 | Teslim sapması hesaplanamaz |
| P1 | Hangi iş programı onaylı? | PLN-01 Rev 2 | 00, 01 | Baz tarihler belirsiz |
| P1 | Kilometre taşını kim kabul eder? | Owner PM / Armatör PM | 00 | Kapanış bekler |
| P1 | Ödeme hangi olaya bağlı? | FAT, C-01 §8.2 | 01, 12 | Ödeme etkisi bilinmez |
| P2 | Bu işin sorumlusu kim? | Design / Tasarım | 03 | Takip sahibi eksik |
| P2 | Son tarih nedir? | 2027-06-10 | 03 | Gecikme bilinmez |
| P2 | Hangi belge kanıt sağlar? | CL-17 Rev A §4 | 03 | Doğrulama eksik |
| P2 | Hangi saat dilimini kullanalım? | Europe/Istanbul | 00 | Rapor kesimi belirsiz |
| P2 | Bütçe hangi para biriminde? | EUR | 00, 12 | Toplam alınamaz |
| P3 | Rapor dili ne olsun? | Turkish / Türkçe | Session / Oturum | Dil tercihi açık |
| P3 | Raporda hangi bölümler görünsün? | QA, Engineering | Session / Oturum | Filtre belirtilmedi |

**Örnek görüşme**

- Ajan — Ana makinenin gemiye alınması bir kilometre taşı mı?
- Kullanıcı — Hayır, üretim faaliyeti olarak kalsın.
- Ajan — Sözleşmede bu olaya bağlı bir ödeme var mı?
- Kullanıcı — Bilmiyorum.
- Ajan — Ödeme kontrolünü beklemede tutuyorum. Ödeme planının belge numarası nedir?

Takip için her soruyu ayrı satırda saklayın. Örneğin `P1 | Ödeme koşulu | TBD | Plan eksik | Ticari ekip | Beklemede`. Sonraki oturumda bu listeyi verip ilk eksikten devam etmesini isteyin.

## First record

> Log a class comment in 03 for NB-DEMO. CL-17 Rev A item 4 requests the revised main engine foundation drawing. Owner Design, due 2027-06-10. No acceptance yet.

Run `mb review as of 2027-06-11`. Expect one day overdue if still open. Use the assigned TQ ID to link the drawing. Preserve the reply and obtain acceptance evidence before closure.

## Kayıt örneği

> NB-DEMO için 03’e klas yorumu ekle. CL-17 Rev A madde 4, ana makine temel resminin revizyonunu istiyor. Sorumlu Tasarım, son tarih 2027-06-10. Kabul belgesi yok.

Boş tabloda ilk kayıt TQ-0001 olur. Dolu tabloda ajanın verdiği kimliği kullanın. Ardından şunu deneyin.

> 2027-06-11 itibarıyla açık klas yorumlarını, sorumluları ve gecikme günlerini göster. Dosyaları değiştirme.

Yorum hâlâ açıksa bir gün gecikmiştir. Yanıt gönderildiğinde cevabı kaydedin. Kapatmak için yetkili kabul kanıtını ekleyin. Aynı olayın çizim ve muayene kayıtlarını Related IDs ile bağlayın.

## Milestones

> Keep engine boarding as an activity. Track factory acceptance testing (FAT), arrival at the yard and first start as milestones. Check contract and payment conflicts before drafting. Do not edit yet.

| Event | Registers | Example evidence |
|---|---|---|
| Engine FAT | 01, 04 | Signed FAT report |
| Yard receipt | 01, 04 | Receipt note |
| Boarding | 06 | Placement record |
| First start | 01, 10 | Test protocol |

Preserve any payment obligation. Without the agreement the conflict check remains pending. After verification, ask “Add only the three selected milestones to 01, keep boarding in 06, avoid duplicates and show changes.” For manual edits use one row per event. Keep approved baseline, forecast and actual dates separate. Update History.

Store hull-specific choices in the optional Selection table of 01. If an older tracker lacks it, the first authorized save appends only this section. Selection rows do not count as work.

| Command | Request | Result |
|---|---|---|
| `mb milestones` | Show this hull’s milestones. | Binding and discretionary events, dates and supported variance |
| `mb milestones preview` | Preview tracking boarding as an activity. | Current and proposed treatment side by side |
| `mb milestones impact` | Which payments and successors depend on MS-0003? | Linked clauses, records and missing evidence |
| `mb milestones apply` | Save the three eligible choices in the preview. | Saves only the authorized subset after rechecking current evidence |
| `mb milestones history` | How was MS-0003 tracked previously? | Previous choices, reasons and sources |

Only `mb milestones apply` can write. Without access expect a copyable draft. “Show only FAT in this report” never changes project scope.

**Fictional check** — For an eligible boarding event a selection row could read `SYS-0007 | Engine boarding | Activity | N/A | Decision K-04, schedule R3`. Keep any existing MS-0003 instead of N/A. If payment clause 5 ties boarding to an instalment, block demotion. If the payment schedule is missing, keep the decision pending. To restore milestone tracking preview the same event and reuse its original ID.

## Kilometre taşları

> Bu projede ana makinenin gemiye alınmasını milestone olarak takip etme. Ana makine FAT, tersaneye teslim ve ilk çalıştırma tarihlerini kilometre taşı olarak takip et. Önce sözleşme ve ödeme planıyla çelişen noktaları göster. Henüz dosya değiştirme.

[01 kilometre taşları](../templates/nb-tracker/01-milestones.md) için aşağıdaki taslağı bekleyin. FAT, fabrika kabul testidir. Tarihleri onaylı programdan alın.

| Olay | Nerede takip edilir? | Örnek kanıt |
|---|---|---|
| Ana makine FAT | 01 ve 04 | İmzalı FAT raporu |
| Tersaneye teslim | 01 ve 04 | Mal kabul tutanağı |
| Gemiye alınma | 06 içinde faaliyet | Yerleştirme kaydı |
| İlk çalıştırma | 01 ve 10 | İmzalı test protokolü |

Sözleşmede gemiye alınma bir ödeme koşuluysa yükümlülüğü koruyun. Belge yoksa çelişki kontrolü tamamlanmamıştır. Var olan onaylı tarihi silmeyin. Yeni bir deneme projesinde kapsam doğrulandıktan sonra şu isteği kullanın.

> 01’e yalnızca üç seçili kilometre taşını ekle. 06’da gemiye alınma faaliyetini koru. Bilinmeyen tarihleri TBD bırak. Mükerrer kayıt açma. Değişen satırları göster.

**Elle düzenleme** için çalışma kopyasında 01’e olay başına bir satır girin. Baseline onaylı ilk tarih, Forecast güncel tahmin, Actual gerçekleşen tarihtir. Değişiklikleri History bölümüne yazın. Tekneye özel seçimler 01 içindeki isteğe bağlı **Proje seçimleri** tablosunda saklanır. Eski dosyanızda bu bölüm yoksa ilk yetkili kayıtta yalnızca bu tablo eklenir. Seçim satırları ayrıca iş olarak sayılmaz.

| Komut | Örnek istek | Sonuç |
|---|---|---|
| `mb milestones` | Bu teknenin kilometre taşlarını göster. | Bağlayıcı ve projeye özel olayları, tarihleri ve sapmaları gösterir. |
| `mb milestones preview` | Gemiye alınmayı faaliyet olarak izlemenin etkisini göster. | Mevcut ve önerilen takibi tek tabloda karşılaştırır. |
| `mb milestones impact` | MS-0003 hangi ödemeye ve sonraki işlere bağlı? | İlgili maddeleri, kayıtları ve eksik kanıtları listeler. |
| `mb milestones apply` | Önizlemedeki uygun üç seçimi kaydet. | Yetki ve güncel kaynaklar doğrulanırsa yalnızca belirtilen seçimleri işler. |
| `mb milestones history` | MS-0003 daha önce nasıl izleniyordu? | Önceki seçimleri, gerekçeyi ve kaynağı gösterir. |

Yalnızca `mb milestones apply` kayıt yapabilir. Dosya erişimi yoksa kopyalanabilir taslak alınır. “Bu raporda yalnızca FAT göster” isteği proje seçimini değiştirmez.

**Kurgusal kontrol** — SYS-0007 gemiye alınma kaydı olsun. Kontroller uygunsa seçim satırı `SYS-0007 | Ana makinenin gemiye alınması | Activity | N/A | Karar K-04, program R3` olabilir. Önceden MS-0003 varsa N/A yerine o numara korunur. Ödeme eki madde 5 bu olayı taksite bağlıyorsa faaliyet olarak tek başına izleme engellenir. Ödeme eki görülemiyorsa karar bekler. Tekrar kilometre taşı yapmak için aynı olayın önizlemesini isteyin. Eski kimlik yeniden kullanılır.

## Modules

> I represent the owner on site. Hide budget and procurement. Keep quality, engineering, production and commissioning. Show delivery risks without prices.

The assistant omits routine details from 04 and 12. A late pump that blocks trials stays visible without the price. To bring back deadlines, say “Show procurement dates again. Keep prices hidden.” Visibility does not change file permissions. The default scope is this chat and hull. Say “for this report only” for a temporary filter or “save as the project default” for a shared setting.

| Command | Example | Result |
|---|---|---|
| `mb modules` | What is hidden and why? | Effective filters, scope and source |
| `mb modules hide` | Save a project default hiding prices. | Hides amounts across reports with write access |
| `mb modules show` | Show procurement again. | Restores 04 while preserving separate price restrictions |
| `mb modules focus` | Track insulation separately. | Groups linked insulation work from 07 without copying rows |

## Modüller

> Armatörün saha temsilcisiyim. Bütçe ve satın almayı gizle. Kalite, mühendislik, üretim ve devreye alma işlerini göster. Teslim risklerini fiyat vermeden bildir.

04 ve 12’deki rutin ayrıntılar görünmez. Geciken pompa tecrübeyi engelliyorsa etkisi fiyat verilmeden gösterilir. “Satın alma terminlerini tekrar göster. Fiyatlar gizli kalsın” diyebilirsiniz. Görünüm dosya yetkilerini değiştirmez. Seçim bu sohbet ve tekne için geçerlidir. Geçici filtre için “yalnız bu raporda”, ortak ayar için “proje varsayılanı olarak kaydet” deyin.

| Komut | Örnek | Sonuç |
|---|---|---|
| `mb modules` | Neleri gizledik, neden? | Etkin filtreleri, kapsamı ve kaynağı gösterir |
| `mb modules hide` | Fiyatları gizlemeyi proje ayarı olarak kaydet. | Yetki varsa raporlardaki tutarları gizler |
| `mb modules show` | Satın almayı tekrar göster. | 04’ü gösterir, bağımsız fiyat kısıtını korur |
| `mb modules focus` | İzolasyonu ayrı takip et. | 07’deki ilgili işleri çoğaltmadan gruplar |

## Custom fields

> Show paint batch, relative humidity and dew point separately for coating inspections. Add a welder ID to welding records.

Register 07 already contains the coating values. Separate them in the view and link inspection 09 to the coating record. In 05, distinguish a welder ID such as `0042` from the qualification reference. Preserve leading zeros. Reuse the WPS reference if it already identifies the procedure.

| Command | Example | Result |
|---|---|---|
| `mb fields` | Which coating fields already exist? | Built-in columns and custom definitions |
| `mb fields add` | Save Customs status in 04 with choices Pending, Processing, Cleared. | One project definition, no duplicate column |
| `mb fields set` | Save Pending for PO-0025 line 2, source A-17. | One validated value linked to the order line |
| `mb fields check` | Check 04 without edits. | Flags unknown orders, duplicates and invalid choices |
| `mb fields archive` | Archive Customs status and save. | Retains existing values and stops new entries |
| `mb fields restore` | Restore Customs status and save. | Reuses the key and rechecks prior values |

Replace the fictional order and source. “Done” is outside the allowed choices. Entering 105% humidity fails the range check. A valid number alone cannot establish coating acceptance. For origin or Incoterms, include the agreed place and edition where applicable. Use one row per item. Without write access, copy the proposed definition into the private settings and the row into the target register. Markdown checks run on request or before assistant edits. Manual edits are not monitored.

## Özel alanlar

> Boya kontrollerinde parti numarasını, bağıl nemi ve çiğ noktasını ayrı göster. Kaynak takibine kaynakçı numarası ekle.

07’de boya değerleri zaten bulunur. Bunları görünümde ayırın ve 09’daki muayeneyi boya kaydına bağlayın. 05’te `0042` gibi bir kaynakçı numarasını yeterlilik belgesinden ayrı tutun. Baştaki sıfırları koruyun. WPS referansı prosedürü belirtiyorsa mevcut alanı kullanın.

| Komut | Örnek | Sonuç |
|---|---|---|
| `mb fields` | Hangi boya alanları zaten var? | Mevcut sütunları ve özel tanımları listeler |
| `mb fields add` | 04’e Gümrük durumu alanını Bekliyor, İşlemde, Tamamlandı seçenekleriyle kaydet. | Tek proje tanımı oluşturur, mükerrer sütun açmaz |
| `mb fields set` | PO-0025 kalem 2 için Bekliyor kaydet. Kaynak A-17. | Sipariş kalemine bağlı tek doğrulanmış değer |
| `mb fields check` | 04’ü değiştirmeden kontrol et. | Bilinmeyen siparişleri, tekrarları ve geçersiz seçenekleri bildirir |
| `mb fields archive` | Gümrük durumunu arşivle ve kaydet. | Değerleri korur, yeni girişi durdurur |
| `mb fields restore` | Gümrük durumunu geri aç ve kaydet. | Aynı anahtarla eski değerleri yeniden denetler |

Kurgusal sipariş ve kaynak yerine kendi bilgilerinizi kullanın. “Bitti” izinli seçeneklerin dışındadır. %105 bağıl nem aralık kontrolünden geçmez. Geçerli bir sayı tek başına boya kabulü sağlamaz. Menşe ve Incoterms alanlarında ilgili teslim yerini ve sürümü sözleşmeden alın. Her kalemi ayrı satırda tutun. Yazma erişimi yoksa önerilen tanımı özel proje ayarlarına, değer satırını ilgili kayıt dosyasına kopyalayın. Markdown kontrolleri istek üzerine veya asistan kaydetmeden önce çalışır. Elle yapılan değişiklikler arka planda izlenmez.

## Handover

Use `mb log` to update records and `mb review` to check them. Ask “mb weekly for 2027-06-05 through 2027-06-11. Show owners and due dates for the next 14 days.” Use `mb delivery` to review blockers. These reports are read-only. Run `mb checkpoint` after manual edits to save memory. In a new session use `mb resume` to verify the hull and next action. Closing the app does not save a handover. Compare with private backups before correcting records and retain history.

[FAQ](FAQ.md) · [Safety](../DISCLAIMER.md)

## Oturum devri

| İstem | Ne yapar? |
|---|---|
| `mb init` | Eksik şablonları kopyalar |
| `mb profile preview` / `mb profile apply` | Önizler / seçimi kaydeder |
| `mb log` | İstenen kaydı ekler veya günceller |
| `mb review` | Eksik kanıt ve gecikmeleri okur |
| `mb weekly` | Dönem raporu ve varsayılan olarak 14 günlük görünüm verir |
| `mb delivery` | Teslim engellerini ve eksik kanıtları listeler |
| `mb checkpoint` | Yalnızca proje hafızasına devir kaydı yazar |
| `mb resume` | Önceki durumu kayıtlarla karşılaştırarak özetler |

> 2027-06-05 ile 2027-06-11 arasındaki haftayı özetle. Önümüzdeki 14 günün işlerini kimlik, sorumlu ve terminle göster. Geçmiş yoksa dönem değişimini bilinmiyor olarak işaretle.

Elle düzenleme sonrasında `mb checkpoint` çalıştırın. Yeni oturumda aynı klasörde `mb resume` kullanın. Tekne numarasını ve sonraki işi doğrulayın. Uygulamayı kapatmak otomatik kayıt başlatmaz. Geri alma için önceden oluşturduğunuz özel yedekle karşılaştırın. Kayıt düzeltmelerini geçmişi koruyarak yapın.

[SSS ve sorun giderme](SSS.md) · [Emniyet ve sorumluluk](../DISCLAIMER.md)

## Weekly plan

Copy the [blank plan](../templates/weekly/HAFTALIK-PLAN.md) once to the hull's private `nb-tracker/` and set the hull header, or say “Create and save this hull's weekly plan.” Keep all weeks in one file. No daily file is needed. In read-only chat copy draft rows to your private plan and supply the latest copy next session.

### First week example

1. “Add 10 engine room pipe circuit pressure tests for the week of 2027-06-07. Piping team, due June 11. Save to the weekly plan.”
2. “June 9 site note for WP-0001 reports 6 circuits tested in total this week. Save to the plan only.”
3. “June 10 site note reports 2 more circuits tested. Update the plan and show the balance.”

| Week start | ID | Work and location | Owner | Due | Target | Actual | Status | Next step | Source |
|---|---|---|---|---|---|---|---|---|---|
| 2027-06-07 | WP-0001 | Engine room pressure tests | Piping team | 2027-06-11 | 10 circuits | 8 circuits | In progress | Test 2 circuits | June 9 and 10 site notes |

“Carry the balance into the week of June 14 and save.” The original row stays at 8. The new row keeps the ID and deadline, with target 2 and actual unknown. Testing alone does not establish acceptance.

For manual entry fill in the week start, ID and work. Use TBD for unknowns and record edits with sources in History. Upload the file and ask “Compare planned and actual work this week.” Check the hull and matching rows before import.

### Requests and examples

The first two requests can update the plan with explicit save instructions and access. The remaining views are read-only. You can separately request a handover save.

| Request | Example | Result |
|---|---|---|
| `mb weekly-plan` | Add two tank coating inspections this week and save. | Target, actual, balance and constraints |
| `mb daily-update` | Two more circuits tested today for WP-0001. | One proposed batch |
| `mb daily` | Good morning, I cover piping. | All critical alerts and up to three next actions |
| `mb today` | Which tests are scheduled today? | Today's work and separate overdue alerts |
| `mb tomorrow` | What do we need for tomorrow's first start? | Tomorrow's work and documented prerequisites |
| `mb overdue` | What is late? | Days late for active items |
| `mb waiting` | Who owes me a reply? | Party, deliverable, date and ID |
| `mb follow-up` | Draft a reminder to the yard for the schedule. | Chase date and unsent draft |
| `mb blockers` | What is holding up launch? | Documented constraints and linked work |
| `mb lookahead 14` | Show the next 14 days. | Today plus 13 days, undated items separate |
| `mb missing` | Which coating records are missing for final docking? | Evidence gaps and verified findings |
| `mb my-tasks` | What is assigned to me? | Assignments separate from role suggestions |
| `mb end-day` | Wrap up today. | Completions, new issues, carryovers and tomorrow's first priority |
| `mb weekly` | Prepare the weekly report. | Period report with plan versus actual |

Quick is the default. Standard adds pending replies and Detailed includes dependencies and sources. Try “Port ballast tank 2 failed coating inspection. Recheck tomorrow.” The failed attempt stays on record and the recheck is proposed separately. No automatic NCR is issued.

## Haftalık plan

[Boş planı](../templates/weekly/HAFTALIK-PLAN.md) teknenin özel `nb-tracker/` klasörüne **bir kez** kopyalayın ve üstteki tekne bilgisini doldurun. Alternatif olarak “Bu tekne için haftalık planı oluştur ve kaydet” deyin. Tek dosyada her hafta için yeni satırlar kullanılır. Günlük dosya açılmaz. Sohbette dosya yazma izni yoksa taslak satırları kendi kopyanıza ekleyin. Sonraki oturumda güncel dosyayı paylaşın.

### İlk hafta örneği

1. “2027-06-07 haftasına makine dairesinde 10 boru devresi basınç testi ekle. Sorumlu boru ekibi, termin 11 Haziran. Haftalık plana kaydet.”
2. “9 Haziran saha notuna göre WP-0001 için bu hafta toplam 6 devre test edildi. Yalnızca planı güncelle ve kaydet.”
3. “10 Haziran tarihli saha notunda 2 devre daha test edildi. Plana işle ve kalanı göster.”

| Hafta başı | İş no | İş ve mahal | Sorumlu | Termin | Plan | Gerçekleşen | Durum | Sonraki iş | Kaynak |
|---|---|---|---|---|---|---|---|---|---|
| 2027-06-07 | WP-0001 | Makine dairesi basınç testleri | Boru ekibi | 2027-06-11 | 10 devre | 8 devre | In progress | 2 devreyi test et | 9 ve 10 Haziran saha notları |

“Kalanı 14 Haziran haftasına devret ve kaydet” derseniz aynı numarayla yeni satır açılır. Önceki hafta 8 olarak kalır. Yeni hedef 2 devredir. Gerçekleşen henüz bilinmiyor. İlk termin korunur. Testin yapılması kabul edildiği anlamına gelmez.

Elle girişte hafta başlangıcı, iş numarası ve işi yazın. Bilinmeyenleri TBD bırakın. Değişiklikleri Geçmiş tablosunda kaynakla izleyin. Dosyayı yükleyip “Bu haftanın planıyla gerçekleşeni karşılaştır” deyin. Tekne ve kayıtlar eşleşmeden aktarım yapılmaz.

### Komutlar ve örnekler

İlk iki satırda açıkça kaydetme isteği ve yazma yetkisi varsa plan güncellenir. Diğer sorgular salt okunurdur. Gün sonu devrinin ayrıca kaydedilmesi istenebilir.

| Komut | Söylemeniz yeterli | Sonuç |
|---|---|---|
| `mb weekly-plan` | Bu haftaya iki tank boya kontrolü ekle ve kaydet. | Haftalık hedef, gerçekleşme, kalan iş ve engeller |
| `mb daily-update` | WP-0001 için bugün 2 devre daha test edildi. | İlgili satırları tek taslakta gösterir |
| `mb daily` | Günaydın, ben boru işlerine bakıyorum. | Kritik engeller ve en fazla üç öncelikli iş |
| `mb today` | Bugün hangi testler var? | Bugünkü işler ve ayrı gecikme uyarıları |
| `mb tomorrow` | Yarınki ilk çalıştırma için bugün ne lazım? | Yarınki işler ve belgelenmiş ön koşullar |
| `mb overdue` | Termini geçen işleri göster. | Açık işlerin kaç gün geciktiği |
| `mb waiting` | Kimden ne bekliyorum? | Muhatap, beklenen cevap, termin ve kayıt |
| `mb follow-up` | Tersaneye program için hatırlatma taslağı hazırla. | Takip tarihi ve gönderilmemiş taslak |
| `mb blockers` | Denize inişi ne engelliyor? | Belgeli engeller ve bağlı işler |
| `mb lookahead 14` | Bugünden itibaren 14 günü göster. | Bugün ve sonraki 13 gün, tarihsiz işler ayrı |
| `mb missing` | Son havuz boya kontrollerinde hangi belgeler eksik? | Kapsama göre eksik kanıtlar ve doğrulanmış bulgular |
| `mb my-tasks` | Bana atanmış işler hangileri? | Atamalar ve göreve uygun öneriler ayrı |
| `mb end-day` | Bugünü kapatalım. | Tamamlananlar, yeni sorunlar, devredenler ve yarının ilk işi |
| `mb weekly` | Haftalık raporu hazırla. | Plan ve gerçekleşme farklarıyla dönem raporu |

Kısa görünüm varsayılandır. “Standart” ile bekleyen cevapları, “ayrıntılı” ile kaynak ve bağımlılıkları da görün. Örneğin “İskele 2 balast tankının boya kontrolü olumsuz. Yarın tekrar bakacağız.” İlk muayene korunur, tekrar kontrol ayrı bir deneme olarak önerilir. Kendiliğinden NCR açılmaz.

## Settings

Start without a form. “I cover piping for the owner. We work half days on Saturdays. Use English for weekly reports.” To persist shared values say “Save Saturday half days and English weekly reports in project settings.” Other working days remain unknown.

| Command | Example | Result |
|---|---|---|
| `mb settings` | Show my settings and their sources. | Effective values and optional copyable export |
| `mb settings project` | Show this hull's shared settings. | Project view without personal choices |
| `mb settings personal` | What preferences apply in this chat? | Private choices and duration |
| `mb settings explain` | Why is the weekly report in English? | Winning source and any exception |
| `mb settings history` | Did the reporting day change this month? | Dates, sources and previous values |
| `mb settings update` | Save a 21-day lookahead for this project. | Updates future views with permission |
| `mb settings reset` | Reset the project's weekly language and save. | Removes that override and shows the inherited language |
| `mb settings undo` | Undo project change SET-0002 and save. | Restores previous overrides in a new entry if no conflict exists |

The first five are read-only. The last three require an explicit save request and write access for project edits. The first save creates private `nb-tracker/PROJECT-SETTINGS.md` from the [blank template](../templates/settings/PROJECT-SETTINGS.md). In read-only chat copy the draft to your working file and supply it next session.

### One report in Turkish

Suppose the company uses Turkish and this hull's weekly reports use English. “Use Turkish for this report only” leaves the next weekly report in English. “Keep answers brief for this chat” expires with the session.

Defaults apply in order from general to vessel type, company, project and personal view. One-off choices apply to the requested output only. Personal views preserve shared delivery obligations. Role and exclusions stay in chat. Request a private copyable summary if private storage is unavailable.

For example, `weekly_language` can be `en` and `lookahead_days` can be `21`. Starting June 1, the view includes June 21. An explicit `mb lookahead 14` ends June 14 for that request only. A report day never triggers automatic delivery.

## Ayarlar

Form doldurmadan başlayın. “Armatör adına boru işlerini izliyorum. Cumartesi yarım gün çalışıyoruz. Haftalık rapor İngilizce olsun.” Bu cümle görev odağını ve çalışma tercihini bildirir. Ortak ayarları kalıcı yapmak için “Cumartesiyi yarım gün ve haftalık rapor dilini İngilizce olarak proje ayarlarına kaydet” deyin. Diğer günler hakkında varsayım yapılmaz.

| Komut | Örnek | Beklenen sonuç |
|---|---|---|
| `mb settings` | Ayarlarımı kaynaklarıyla göster. | Geçerli değerleri gösterir. İsterseniz kopyalanabilir özet verir. |
| `mb settings project` | Teknenin ortak ayarları neler? | Kişisel tercihler hariç proje görünümünü verir. |
| `mb settings personal` | Bu sohbette hangi tercihlerim geçerli? | Size özel tercihleri ve sürelerini gösterir. |
| `mb settings explain` | Haftalık rapor neden İngilizce? | Geçerli dilin kaynağını açıklar. |
| `mb settings history` | Bu ay rapor günü değişti mi? | Tarih, kaynak ve önceki değerleri listeler. |
| `mb settings update` | İleriye dönük takibi bu proje için 21 gün olarak kaydet. | Yetki varsa sonraki raporlarda 21 günlük dönem kullanır. |
| `mb settings reset` | Projenin haftalık dil tercihini sıfırla ve kaydet. | Yalnız o tercihi kaldırır ve devralınan dili gösterir. |
| `mb settings undo` | Projedeki SET-0002 işlemini geri al ve kaydet. | Sonraki düzenlemelerle çakışmıyorsa eski ayarı yeni işlemle geri getirir. |

İlk beş komut kayıt yapmaz. Diğer üçünde proje dosyasına yazmak için açık kayıt isteği ve yetki gerekir. İlk kayıtta [boş şablondan](../templates/settings/PROJECT-SETTINGS.md) özel `nb-tracker/PROJECT-SETTINGS.md` oluşturulur. Dosya erişimi olmayan sohbette değişiklik taslağını kendi kopyanıza aktarın. Bir sonraki oturumda güncel kopyayı paylaşın.

### Bir raporu Türkçe hazırlamak

Şirketin genel dili Türkçe, teknenin haftalık rapor dili İngilizce olsun. “Yalnızca bu raporu Türkçe ver” dediğinizde o çıktı Türkçe olur. Bir sonraki haftalık rapor İngilizce hazırlanır. “Bu sohbet boyunca kısa yanıt ver” tercihi oturum bitince sona erer.

Öncelik sırası genelden özele doğru genel ayarlar, gemi tipi, şirket, proje ve kişisel görünümdür. Tek seferlik talepler yalnızca ilgili çıktıya uygulanır. Kişisel görünüm ortak teslim şartlarını değiştirmez. Rol ve kapsam dışı konular sohbette kalır. Özel depolama yoksa kişisel tercihlerinizi kopyalanabilir özet olarak isteyin.

Örnek proje kaydında `weekly_language` değeri `en` ve `lookahead_days` değeri `21` olabilir. 1 Haziran başlangıçlı görünüm 21 Haziran dahil sürer. `mb lookahead 14` yalnızca o sorguda 14 Haziran dahil gösterir. Rapor günü seçimi otomatik gönderim başlatmaz.

## Workflows and approvals

Ask “Can we start this job?” with an existing ID. The assistant compares the current evidence, missing records, affected work and next responsible party. Use the [20 examples](../skills/mb-shipbuilding-project-skill/references/approvals.md) as a starting point. No form is required. Only `mb workflow apply` can save a reviewed definition with permission. Other requests are read-only.

| Request | Example | Output |
|---|---|---|
| `mb workflow` | What follows FAT for this generator? | Applicable steps and dependencies |
| `mb workflow preview` | Add owner review alongside class for DWG-0003. Preview only. | Proposed changes and affected work |
| `mb workflow apply` | Save the reviewed sequence for this hull. | Verified matrix entries or an unsaved draft |
| `mb approval matrix` | Who can release ITP-0002? | Authority, source and gaps |
| `mb approvals` | Who owes us a decision? | Open requests by party with elapsed days |
| `mb approvals overdue` | Which class reviews are late? | Due dates and days late |
| `mb approvals mine` | What is assigned to me? | Verified personal assignments |
| `mb approval history` | Trace drawing Rev.03. | Submissions, decisions and revisions |
| `mb hold points` | Which tank test holds remain? | Open holds and release evidence needed |
| `mb inspection request` | Draft the forepeak coating invitation for tomorrow at 14:00. | Unsent invitation and notice check |
| `mb release check` | Can we start work on Rev.03? | Evidence, missing prerequisites and affected work |
| `mb closure check` | The weld repair is complete. Can we close NCR-0024? | Retest, verification and acceptance gaps |

**Fictional example.** Class approved Rev.03, two owner comments remain and the shop has Rev.02. Compare revisions, identify affected fabrication and check the IFC transmittal. A class reply alone does not establish production release. A request submitted June 2 and due June 10 has waited 12 days and is 4 days late on June 14, assuming calendar days.

To customize, copy the [optional matrix](../templates/approvals/APPROVAL-MATRIX.md) into your private tracker or ask the assistant to save a reviewed preview. Enter the hull and one row per step and party. For parallel reviews AP-0001 and AP-0002, list both as predecessors of AP-0003. Cite the approved document, revision and clause. Keep actual decisions in the linked registers. In read-only chat supply the current rows and retain the draft yourself.

<a id="onaylar-tr"></a>

## İş akışları ve onaylar

Mevcut kayıt numarasıyla “Bu işe başlayabilir miyiz?” diye sorun. Asistan mevcut kanıtı, eksikleri, etkilenen işi ve sıradaki sorumluyu karşılaştırır. [20 örnek akışı](../skills/mb-shipbuilding-project-skill/references/approvals.md) başlangıç için kullanın. Form zorunlu değildir. Yalnızca `mb workflow apply` yetkiyle incelenmiş tanımı kaydeder. Diğer istekler salt okunurdur.

| Komut | Örnek | Çıktı |
|---|---|---|
| `mb workflow` | Bu jeneratörün FAT sürecinden sonra ne var? | İlgili adımlar ve bağımlılıklar |
| `mb workflow preview` | DWG-0003 için klasla paralel armatör incelemesi ekle. Önce göster. | Önerilen değişiklik ve etkilenen işler |
| `mb workflow apply` | İncelediğimiz sırayı bu tekneye kaydet. | Doğrulanmış matris satırları veya kaydedilmemiş taslak |
| `mb approval matrix` | ITP-0002 için devam iznini kim verebilir? | Yetki, dayanak ve eksikler |
| `mb approvals` | Kimden karar bekliyoruz? | Tarafa göre açık talepler ve bekleme süresi |
| `mb approvals overdue` | Hangi klas incelemeleri gecikti? | Termin ve gecikme günleri |
| `mb approvals mine` | Benden ne bekleniyor? | Doğrulanmış kişisel atamalar |
| `mb approval history` | Rev.03 resminin geçmişini göster. | Sunumlar, kararlar ve revizyonlar |
| `mb hold points` | Tank testinde hangi bekleme noktaları açık? | Açık noktalar ve gereken izin kanıtı |
| `mb inspection request` | Yarın 14.00 için baş pik boya çağrısı hazırla. | Gönderilmemiş davet ve süre denetimi |
| `mb release check` | Rev.03 ile imalata başlayabilir miyiz? | Kanıt, eksik ön koşullar ve etkilenen işler |
| `mb closure check` | Kaynak tamiri bitti. NCR-0024 kapanabilir mi? | Tekrar test, doğrulama ve kabul eksikleri |

**Kurgusal örnek.** Klas Rev.03’ü onayladı, iki armatör yorumu açık ve sahada Rev.02 var. Revizyon farklarını, etkilenen imalatı ve IFC dağıtım kaydını kontrol edin. Klas yanıtı tek başına imalat izni sağlamaz. Takvim günü hesabıyla 2 Haziran’da gönderilen ve termini 10 Haziran olan talep, 14 Haziran’da 12 gündür bekliyor ve 4 gün gecikmiş durumdadır.

Özelleştirmek için [isteğe bağlı matrisi](../templates/approvals/APPROVAL-MATRIX.md) özel takip klasörünüze kopyalayın veya incelenen önizlemeyi asistana kaydettirin. Tekneyi ve her adım ile taraf için ayrı satır girin. AP-0001 ve AP-0002 paralel incelemelerse AP-0003 için ikisini de öncül gösterin. Onaylı belge, revizyon ve maddeyi belirtin. Gerçek kararları bağlı kayıtlarda tutun. Salt okunur sohbette güncel satırları paylaşın ve taslağı kendiniz saklayın.

<a id="document-review"></a>

## Project document review

Attach authorized excerpts or files. Ask “I handle piping. Compare the pump order with the specification.” No form is required. The [review rules](../skills/mb-shipbuilding-project-skill/references/document-review.md) cover source quality, responsibilities and all 14 registers.

| Command | Example | Result |
|---|---|---|
| `mb docs` | Which revisions have approval evidence? | Inventory, coverage and gaps |
| `mb docs review` | Extract FAT notices and owners from the contract. | Trigger, calendar, deadline and clause |
| `mb docs compare` | Compare Spec R3 and R4 for piping changes. | Cited changes and possible impacts |
| `mb docs apply` | Save only DOC-007 as a draft TQ in 03. | Selected row and ID if authorized, otherwise a draft |

**Fictional example, NB-DEMO** — Two excerpts reviewed. Spec R3 `7.4.2 p.148 requires P-01 at 250 m³/h at 25 m head. PO-024 R1 item 3 p.5 specifies 200 m³/h at the same head. DOC-007 · Major · Needs verification. The ordered flow is 50 m³/h lower, a 20% shortfall against the requirement. Check the pump curve and approved deviations. Preview one new TQ in 03. No writes. If the PO instead gives 30 m head, request a common duty point before reporting any shortfall.

For a scope review ask “Who supplies chocking and first oil?” If the maker excludes them and the yard scope is silent, seek clarification. For a revision check, ask “Show only changes affecting my tests.” To save a finding, review the cited preview first. If sources changed, review the updated difference. Repeating the same selection skips unchanged records.

**Delivery example, NB-DEMO** — Contract C1 Art. 7 p.18 specifies 2028-09-15. Approved schedule R2 MS-09 shows 2028-09-30. Forecast R5 MS-09 shows 2028-10-12. The forecast is 27 calendar days after contract and 12 after baseline. Check signed extensions before assessing exposure. Keep the three dates separate in the preview.

## Proje belgelerinin incelenmesi

Paylaşmaya yetkili olduğunuz dosyaları veya ilgili bölümleri ekleyin. “Boru işlerine bakıyorum. Pompa siparişini şartnameyle karşılaştır” yazmanız yeterli. Ek form gerekmez.

| Komut | Örnek | Sonuç |
|---|---|---|
| `mb docs` | Hangi revizyonların onay kanıtı var? | Belge listesi, incelenen kapsam ve eksikler |
| `mb docs review` | Sözleşmedeki FAT bildirimlerini ve sorumluları çıkar. | Başlangıç olayı, takvim, termin ve madde |
| `mb docs compare` | Şartnamenin R3 ve R4 sürümlerinde boru işlerini etkileyen farkları göster. | Dayanaklı farklar ve olası etkiler |
| `mb docs apply` | Yalnızca DOC-007 için 03’e taslak TQ kaydet. | Yetki varsa seçilen satır ve kimliği, yoksa taslak |

**Kurgusal örnek, NB-DEMO** — İki bölüm incelendi. Şartname R3 `7.4.2 s.148, P-01 için 25 mSS’de 250 m³/h istiyor. PO-024 R1 kalem 3 s.5 aynı basma yüksekliğinde 200 m³/h gösteriyor. DOC-007 · Önemli · Teyit gerekli. Sipariş değeri 50 m³/h düşük. Şartnameye göre fark %20. Pompa eğrisini ve onaylı sapmaları kontrol edin. 03 için bir yeni TQ önerildi. Kayıt yapılmadı. Siparişte 30 mSS yazsaydı fark hesaplanmadan önce aynı çalışma noktasındaki debi istenirdi.

Kapsam incelemesi için “Chocking ve ilk yağ dolumu kimin kapsamında?” diye sorun. Maker hariç tutmuş, tersane kapsamı belirtilmemişse konu teyit bekler. Revizyon incelemesi için “Yalnızca testlerimi etkileyen farkları göster” yazın. Kayıttan önce dayanaklı önizlemeyi inceleyin. Kaynak değişirse fark tekrar gösterilir. Aynı seçim tekrarlandığında değişmeyen kayıtlar atlanır.

**Teslim örneği, NB-DEMO** — Sözleşme C1 madde 7 s.18 teslimi 2028-09-15 olarak belirliyor. Onaylı program R2 MS-09 tarihi 2028-09-30. Güncel tahmin R5 MS-09 tarihi 2028-10-12. Tahmin sözleşmeden 27 takvim günü, onaylı programdan 12 takvim günü sonra. Gecikme riskini değerlendirirken imzalı süre uzatımlarını kontrol edin. Önizlemede üç tarihi ayrı tutun.

<a id="mdr"></a>

## Master Document Register / Ana belge takip tablosu

Copy the [workbook](../templates/project-structure/Master-Document-Register.xlsx) into the private hull root. Use Register for live records. Filter by document number to compare versions. Example is fictional. Version identifies the file issue, revision follows the document. Start with known fields. Use the first empty row and extend the Excel table after 100 entries. The workbook does not monitor folders.

[Çalışma kitabını](../templates/project-structure/Master-Document-Register.xlsx) teknenin özel ana klasörüne kopyalayın. Register sayfasında belge numarasını süzün. Example kurgusaldır. Sürüm dosyanın dağıtımını, revizyon belgenin üzerindeki kodu gösterir. İlk boş satırdan başlayın. 100 kayıttan sonra Excel tablosunu genişletin. Klasörler kendiliğinden taranmaz.

`mb docs` — “Find the released GA-001 and show its path.” / “GA-001’in imalata esas sürümünü ve dosya yolunu göster.”

`mb docs apply` — “Add only the reviewed R05 row and keep R04 in use.” / “Yalnızca incelediğim R05 satırını ekle. R04 geçerli kalsın.”

<a id="document-control"></a>

## Document control / Doküman yönetimi

Use the assistant for classification and reviewed moves. The local Python helpers only create folders, read metadata, check files or stage copies. They do not move originals, modify Excel or enforce access rights. Work in a backed-up, private, single-user folder. Never upload the working archive to the public repository.

Sınıflandırma ve seçilen taşımalar için yetkili asistanı kullanın. Yerel Python araçları klasör oluşturur, kayıtları okur, dosyaları denetler ve hazırlık kopyaları çıkarır. Asıl dosyaları taşımaz, Excel’e yazmaz ve erişim izni yönetmez. Yedekli ve özel tek kullanıcı klasöründe çalışın. Proje arşivini açık depoya yüklemeyin.

See the [folder catalogue](../templates/project-structure/FOLDER-STRUCTURE.md) and [yard mapping](../templates/project-structure/FOLDER-MAPPING.md). Use a private project root. Chat without file access returns a plan.

[Klasör kataloğunu](../templates/project-structure/FOLDER-STRUCTURE.md) ve [tersane eşleştirmesini](../templates/project-structure/FOLDER-MAPPING.md) özel proje klasörünüzde kullanın. Dosya erişimi yoksa sohbet plan sunar.

| Command / Komut | Example / Örnek | Result / Sonuç |
|---|---|---|
| `mb docs folders` | Plan only coating folders. / Yalnız boya klasörlerini öner. | Needed paths / Gereken yollar |
| `mb docs organize` | Sort the new FAT reports. / Yeni FAT raporlarını sınıflandır. | Filing preview / Taşıma önizlemesi |
| `mb docs find` | Locate GA-001. / GA-001’i bul. | Path and release evidence / Yol ve yayın kanıtı |
| `mb docs check` | Compare inbox and register. / Gelenleri tabloyla karşılaştır. | Exceptions / Farklar |
| `mb docs apply` (filing / taşıma) | Move only the reviewed GA file. / Yalnızca incelediğim GA dosyasını taşı. | Authorized changes or draft / Yetkili işlem veya taslak |

<a id="document-folders"></a>

### Project folders and classification / Proje klasörleri ve sınıflandırma

Preview `python3 tools/create_project.py /private/NB-025 90-Inbox 02-Engineering/General-Arrangement`. Append `--apply` to create those paths under an existing hull root. The helper only creates folders.

Mevcut tekne kökünde üstteki komutla yolları inceleyin. Sonuna `--apply` ekleyince yalnızca seçilen klasörler oluşturulur.

<a id="document-duplicates"></a>

### Register and duplicates / Belge takibi ve mükerrer dosyalar

Use Overview for totals and Register for records. File History tracks moves. Checks records exceptions. Run `python3 tools/document_control.py /private/NB-025/90-Inbox` for a read-only duplicate report. Keep results private.

Overview özeti, Register kayıtları, File History hareketleri, Checks bulguları gösterir. Üstteki yerel komut dosyaları değiştirmeden mükerrerleri raporlar. Çıktıyı özel tutun.

<a id="document-links"></a>

### Document links and requirements / Belge ilişkileri ve gereklilikler

Ask “Which emergency generator documents are missing?” Follow the tag across folders and compare against Requirements. Record one relationship per row.

“Acil durum jeneratörünün hangi belgeleri eksik?” diye sorun. Ekipman koduyla farklı klasörleri tarayın. Her bağı ayrı satırda izleyin.

<a id="drawing-revisions"></a>

### Revision impact and field drawings / Revizyon etkisi ve saha resimleri

`mb docs compare` — Compare the field R03 with released R04 and pending R05. Trace affected spools and purchase orders.

`mb docs compare` — Sahadaki R03, imalata yayımlanan R04 ve bekleyen R05’i karşılaştır. Etkilenen spool ve siparişleri göster.

<a id="transmittals"></a>

### Transmittals and owners / Gönderimler ve sorumlular

Ask “Show unanswered class submissions and my next two weeks of notices.” Review recipients and due dates in Transmittals.

“Yanıtsız klas gönderimlerini ve önümüzdeki iki haftalık bildirimlerimi göster.” Alıcı ve terminleri Transmittals sayfasında kontrol edin.

<a id="document-search"></a>

### Search and technical answers / Arama ve teknik yanıtlar

`mb docs find` — Find the steering gear hydraulic diagram. For offline metadata use `python3 tools/document_control.py /private/NB-025 --mdr /private/NB-025/Master-Document-Register.xlsx --hull NB-025 --query "steering gear"`. Options include `--tag ME-01`, `--number GA-001 --revision R03` and `--as-of 2027-04-02 --owner QA`. Use only your private single-hull template with unchanged columns. Excel 1900 and 1904 dates are supported. Keep the original workbook calendar. Technical answers need a readable source.

`mb docs find` — Dümen makinesi hidrolik şemasını bul. Üstteki yerel araç tek tekneye ait özgün sütun düzeninde kayıt alanlarını arar. Excel 1900 ve 1904 tarih sistemleri desteklenir. Dosyanın tarih sistemini koruyun. Excel 1900 ve 1904 tarih sistemleri desteklenir. Dosyanın tarih sistemini koruyun. Excel 1900 ve 1904 tarih sistemleri desteklenir. Dosyanın tarih sistemini koruyun. Excel 1900 ve 1904 tarih sistemleri desteklenir. Dosyanın tarih sistemini koruyun. Teknik yanıtlar için asistanın kaynak metni okuyabilmesi gerekir.

<a id="field-media"></a>

### Field photos and video / Saha fotoğraf ve videoları

Ask “Pair before and after evidence for NCR-0045.” Use `--tag NCR-0045` on the local register to list linked MDR IDs.

“NCR-0045 için tamirat öncesi ve sonrası fotoğrafları eşleştir.” Yerel tabloda `--tag NCR-0045` ile bağlı MDR numaralarını listeleyin.

<a id="delivery-evidence"></a>

### Delivery evidence and controlled copies / Teslim kanıtları ve kontrollü kopyalar

Use `mb delivery` for gaps. In a quiet private workspace preview `python3 tools/delivery_package.py /private/NB-025 NB-025 MDR-012=03-Equipment-Manuals`. Save stdout as a new private plan.json. Review its exclusions, recipients and release evidence. Repeat with `--reviewed plan.json --apply /private/Delivery-Package` for a new staging folder. As-Built drawings require As-Built status. Only literal, accepted, active rows with Complete requirements and approval evidence qualify. Review 00-Document-Index/Index.json before any distribution.

Eksikleri `mb delivery` ile görün. Yukarıdaki çıktıyı yeni bir özel plan.json dosyasına kaydedin. Kapsamı, alıcıyı ve onayları doğruladıktan sonra ek seçeneklerle yeni bir hazırlık klasörü oluşturun. As-Built resimler için As-Built durumu gerekir. Yalnızca geçerli, kabul kanıtlı ve Complete gerekliliğine bağlı kayıtlar alınır. Dağıtımdan önce dizini inceleyin.

<a id="archive-integrity"></a>

### Access and archive integrity / Erişim ve arşiv bütünlüğü

Run `python3 tools/document_control.py /private/NB-025 --mdr /private/NB-025/Master-Document-Register.xlsx --hull NB-025 --audit`. Compare private paths to Register. Record a verified digest in File History H with Verified in J. ZIP integrity checks cover ZIP and modern Office containers up to 128 MiB expanded. Other formats require separate reading. A checksum alone cannot establish approval.

Üstteki komutla özel tekne klasörünü Register ile karşılaştırın. Doğrulanmış dosya özetini File History H sütununa, Verified değerini J sütununa yazın. ZIP ve modern Office kapsayıcıları açılmış boyut 128 MiB sınırına kadar denetlenir. Diğer biçimlerin okunabilirliğini ayrıca doğrulayın.

<a id="choices"></a>

## Interactive choices / Etkileşimli seçimler

Download the [offline form](../templates/selection/MB-Choices.html) and open it in a browser with JavaScript. Select Partly, then tick Main engine and BWTS together. Add a note or skip any item. Copy the summary into chat or download JSON and attach it. Load the file at the bottom to resume. To try a custom inspection list, load [these example questions](../templates/selection/Example-Questions.json). The sister ship section collects choices only. No files are transferred and no projects are created.

[Çevrimdışı formu](../templates/selection/MB-Choices.html) indirin. JavaScript açık bir tarayıcıda açın. Kısmen değişecek seçeneğinden sonra Ana makine ve BWTS kutularını birlikte işaretleyin. Not ekleyebilir veya kararları erteleyebilirsiniz. Özeti sohbete kopyalayın veya JSON indirip sohbete ekleyin. Devam etmek için alttaki dosya seçiciyi kullanın. [Örnek soruları](../templates/selection/Example-Questions.json) yükleyerek özel muayene listesini deneyin. Kardeş gemi bölümü yalnızca seçim toplar. Proje oluşturmaz ve dosya taşımaz.

“Only the main engine and BWTS change” skips the form. For text-only chat, answer the displayed codes together, e.g. `1C, 2A+C`. Never assume text checkboxes are clickable.

“Yalnızca ana makine ve BWTS değişiyor” yazarsanız form açılmaz. Metin tabanlı sohbette gösterilen kodları `1C, 2A+C` gibi tek mesajda yanıtlayın. Her grupta Diğer / Kullanıcı notu alanı vardır.

<a id="universal-choices"></a>

### Universal interactive selections / Evrensel etkileşimli seçimler

Use native multiple choice where supported. Keep existing choices when adding an item.

Desteklenen ortamlarda gerçek çoklu seçim kullanın. Yeni bir seçenek eklerken önceki seçimleri koruyun.

`mb templates` — “Which company standards are available?” List accessible revisions and scope. / “Hangi şirket standartları var?” Erişilebilir sürümleri ve kapsamı listeler.

<a id="company-templates"></a>

## Company templates / Şirket şablonları

### `mb templates save` · Save reusable definitions / Tekrar kullanılacak tanımları kaydet

“Keep our yard layout and reporting format.” — Extract only selected definitions into a private COMPANY-TEMPLATE draft. Include folder rules, codes, activities, fields, roles, workflow steps, formats and calendar rules as applicable. Preview exclusions. Save only after review, never carrying live records, access or commercial terms.

“Tersane klasörlerini ve rapor biçimini sakla.” — Yalnızca seçilen tanımları özel COMPANY-TEMPLATE taslağına çıkar. Klasör, kod, faaliyet, alan, görev, iş akışı, biçim ve takvim kurallarını kapsama göre seç. Hariç tutulanları göster. İnceleme sonrası izinle kaydet. Gerçekleşme, erişim ve ticari koşulları taşıma.

<a id="personal-templates"></a>

### `mb templates personal` · Personal preferences / Kişisel tercihler

“Keep my Turkish reporting style.” — Store only explicitly requested presentation preferences in a private PERSONAL-TEMPLATE. Reuse them subject to the current request and project settings. Never assume the same employer, role, discipline, exclusions or rights on another hull.

“Türkçe raporlama tercihimi koru.” — Yalnız istenen sunum tercihlerini özel PERSONAL-TEMPLATE içinde sakla. Güncel talep ve proje ayarlarını gözet. Yeni teknede önceki kurum, görev, disiplin, kapsam dışı alan veya yetkiyi varsayma.

<a id="template-history"></a>

### `mb templates history` · Template history / Şablon geçmişi

“Show changes from 1.1 to 1.2.” — Pin the adopted template revision for each hull. Record a new immutable revision with predecessor, authorizing evidence and definition diff. Compare old, proposed and local overrides. Keep conflicts pending. Never update active projects automatically.

“1.1 ile 1.2 arasındaki farkları göster.” — Teknenin kullandığı şablon sürümünü sabitle. Yeni sürümü öncül, yetki dayanağı ve tanım farkıyla geçmişe ekle. Eski, önerilen ve yerel değişiklikleri karşılaştır. Çakışmaları beklet. Etkin projeyi otomatik değiştirme.

<a id="sister-ships"></a>

## Sister ship setup / Kardeş gemi kurulumu

### `mb sister` · Prepare a new hull / Yeni tekneyi hazırla

“Prepare NB-026 from NB-025 without maker data.” — Verify both hulls independently and keep the source read-only. Use blank 00–13, weekly and memory masters. Preview selected definitions and pending checks. Reconfirm technical particulars, equipment, class, flag, milestones and requirements. Do not copy personal history, permissions, prices, actuals, certificates, NCRs or signatures. Read Reuse.json only as draft input.

“NB-025 üzerinden NB-026 için maker verisi olmadan taslak hazırla.” — İki tekneyi ayrı doğrula ve kaynağı salt okunur tut. Boş 00–13, haftalık plan ve hafıza kullan. Tanım ve teyit listesini göster. Teknik özellik, ekipman, klas, bayrak, kilometre taşı ve gereklilikleri doğrula. Kişisel geçmiş, yetki, fiyat, gerçekleşme, sertifika, NCR veya imza taşıma. Reuse.json yalnızca taslak girdidir.

### Optional local setup / İsteğe bağlı yerel kurulum

Use a trusted, clean release and a private series directory. Prepare an approved list of simple identifiers like [Example.json](../templates/project-reuse/Example.json). The helper creates blank registers and selected top-level folders. Reuse.json stores definitions for assistant review. It does not read source hull files or populate approved dates.

Temiz sürüm ve özel seri klasörü kullanın. Örnekteki gibi yalnızca incelenmiş basit kodlar girin. Araç boş kayıtları ve seçilen ana klasörleri kurar. Reuse.json tanımları asistanın incelemesine saklar. Kaynak tekneyi okumaz veya onaylı tarih girmez.

```sh
python3 tools/create_sister_ship.py templates/project-reuse/Example.json NB-025 NB-026 folders milestones reports > /private/review.json
# After reviewing the new file / Yeni dosyayı inceledikten sonra
python3 tools/create_sister_ship.py templates/project-reuse/Example.json NB-025 NB-026 folders milestones reports --reviewed /private/review.json --apply /private/Series
```

<a id="sister-compare"></a>

### `mb sister compare` · Design differences / Tasarım farkları

“Only the main engine and BWTS change.” — Accept both changes without reopening the form. Compare sourced revision pairs and mark missing evidence unknown. Trace the engine through foundation, alignment, utilities, exhaust and load balance. Check BWTS capacity, connections, approvals and tests. Return target, discipline, impact, evidence and follow-up.

“Yalnızca ana makine ve BWTS değişiyor.” — İki değişikliği form açmadan al. Kaynaklı revizyonları karşılaştır. Ana makinede foundation, alignment, yardımcı devre, egzoz ve yük dengesini, BWTS için kapasite, bağlantı, onay ve testleri kontrol et. Hedef, disiplin, etki, kanıt ve aksiyonu göster.

<a id="sister-schedule"></a>

### `mb sister schedule` · Historical durations / Geçmiş süreler

“Estimate block assembly from the previous hull.” — Show planned versus actual working days for comparable work. State calendar, shifts and stoppages. Estimate hours divided by verified daily crew capacity, rounding up, or use an explicit range when uncertain. Keep predecessor links and target dates provisional. Never import actual dates as new progress.

“Önceki tekneye göre blok montaj süresini tahmin et.” — Eşdeğer işlerin planlanan ve gerçekleşen iş günlerini göster. Takvim, vardiya ve duruşları açıkla. Adam-saati günlük doğrulanmış kapasiteye bölüp yukarı yuvarla. Belirsizlikte aralık ver. Öncül ve terminleri taslak tut. Eski tarihleri ilerleme sayma.

<a id="lessons"></a>

### `mb lessons` · Lessons and prevention / Dersler ve önleyici kontroller

“What should we check before engine seating?” — Filter authorized LESSONS_LEARNED by phase, cause and relevant equipment. Convert approved anonymized lessons into preventive checks with stage, owner role and required evidence. For a late maker drawing check release before cutting. Never reopen or copy a previous NCR.

“Ana makine oturtma öncesi nelere dikkat edelim?” — Yetkili LESSONS_LEARNED kaydını aşama, neden ve ekipmana göre süz. Paylaşıma uygun anonim dersleri aşama, sorumlu görev ve kanıtla önleyici kontrole dönüştür. Geciken maker resminde kesim öncesi yayını doğrula. Eski NCR kaydını açma veya kopyalama.

<a id="sister-documents"></a>

### `mb sister documents` · Shared documents / Ortak belgeler

“Which hulls need a review after GA R05?” — Link a controlled master to each authorized hull by document ID and pinned revision. Use 00-Common-Documents only with separate permission. Record the reference in Relationships with hull-specific release evidence. Leave Register paths inside each hull. Report affected hulls without switching active revisions.

“GA R05 sonrası hangi tekneler incelenmeli?” — Ortak belgeyi yetkili teknelere belge kodu ve sabit revizyonla bağla. 00-Common-Documents için ayrı izin ara. Relationships içinde tekneye özel yayın dayanağını tut. Register yollarını tekne içinde bırak. Etkilenen tekneleri göster, geçerli revizyonu değiştirme.

<a id="wbs"></a>

## Work breakdown structure / İş kırılım yapısı

### `mb wbs` · Work breakdown structure / İş kırılım yapısı

“Show the work breakdown for NB-026.” — Build a hull-specific tree using stable text codes and explicit parents. Start with available yard records. Reject duplicate codes, cycles, missing parents and mixed hulls. Count leaf work once and keep contractual milestones separate.

“NB-026 iş kırılımını göster.” — Sabit metin kodları ve açık üst kodlarla tekneye özgü ağaç kur. Tersane verilerini kullan. Mükerrer kod, döngü, eksik üst kod ve farklı tekneye ait satırları reddet. Alt işi bir kez say ve sözleşme kilometre taşlarını ayrı tut.

<a id="wbs-area"></a>

### `mb wbs area` · Blocks, zones and spaces / Blok, bölge ve mahal

“Show open B12 engine room work.” — Filter block, zone and space independently. Combine multiple choices within a field by union, then intersect fields. Cross-reference production records and show unlocated work separately. Do not guess a space from a block code.

“B12 makine dairesindeki açık işleri göster.” — Blok, bölge ve mahali ayrı süz. Aynı alanda seçilenleri birleştir, alanların kesişimini al. Üretim kayıtlarına bağla ve konumu eksik işleri ayır. Bloktan mahal çıkarma.

<a id="wbs-system"></a>

### `mb wbs system` · Systems and subsystems / Sistem ve alt sistem

“Which blocks carry cooling lines?” — Link subsystem to its parent system across all locations. Cross-check P&IDs and test boundaries. Group packages by system without duplicating shared activities.

“Soğutma hatları hangi bloklardan geçiyor?” — Alt sistemi tüm mahallerde ana sisteme bağla. P&ID ve test sınırlarını doğrula. Ortak işleri çoğaltmadan sistem bazında göster.

<a id="wbs-tag"></a>

### `mb wbs tag` · Equipment tags / Ekipman kodları

“Where is P-001 used?” — Use hull and equipment tag together as the asset key. Permit several work steps for one tag. Flag conflicting primary systems, link MDR and PO references and preserve vendor aliases.

“P-001 hangi işlerde kullanılıyor?” — Varlık anahtarı olarak tekne ile ekipman kodunu birlikte kullan. Tek ekipmana birden fazla adım bağla. Çakışan ana sistemleri işaretle. MDR ve sipariş bağlantılarını, üretici kodlarını koru.

<a id="wbs-packages"></a>

### `mb wbs packages` · Work packages / İş paketleri

“Show B12 piping packages by owner.” — Use a unique package ID per executable work item. Keep discipline, owner, due date, status, evidence and cost code separate. Link to weekly, inspection and VO IDs. Require evidence for closure and never infer cost from a code.

“B12 boru iş paketlerini sorumluya göre göster.” — Her uygulanabilir iş için benzersiz paket kodu kullan. Disiplin, sorumlu, termin, durum, kanıt ve maliyet kodunu ayrı tut. Haftalık iş, muayene ve VO kayıtlarına bağla. Kanıtsız kapatma. Koddan maliyet çıkarma.

<a id="wbs-interfaces"></a>

### `mb wbs interfaces` · Discipline interfaces / Disiplinler arası bağımlılıklar

“What blocks first start?” — Trace direct and upstream predecessor packages across disciplines. Show open tasks, missing evidence, inspections and holds separately. Check utilities and maker attendance even if the dependency list is empty. Never authorize start-up.

“İlk çalıştırmayı ne engelliyor?” — Disiplinler arası doğrudan ve dolaylı öncülleri izle. Açık iş, eksik kanıt, muayene ve bekleme noktalarını ayrı göster. Liste boşken de yardımcı sistemleri ve maker katılımını kontrol et. Çalıştırma izni verme.

<a id="wbs-map"></a>

### `mb wbs map` · Yard code mapping / Tersane kod eşleştirmesi

“Keep yard code 001-A.” — Keep the original local code and its revision in private mapping records. Resolve collisions before adopting a canonical code. Only use licensed SFI mappings provided by the authorized user. Do not publish or reconstruct those lists.

“Tersane kodu 001-A olarak kalsın.” — Özgün tersane kodunu ve sürümünü özel eşleştirmede koru. Ortak koddan önce çakışmaları çöz. Sadece kullanıcının yetkili olduğu SFI eşleştirmesini yerelde kullan. Listeyi yayımlama veya yeniden üretme.

[Excel WBS / Excel iş kırılımı](../templates/wbs/MB-WBS.xlsx) · [Markdown](../templates/wbs/WBS.md)

Use Python 3.9+ from the repository root. Fill only WBS, starting on row 6. Use text codes, ISO dates and comma-separated package predecessors. Fill at least Hull, Code and Title. Use Open or Closed with evidence. Preview first. Save a new full snapshot with `--save-new /private/NB-026/nb-tracker/WBS.json` on the unfiltered command. Existing files are protected. Keep a single working source.

Depo kökünden Python 3.9+ kullanın. Yalnız WBS sayfasını 6. satırdan itibaren doldurun. Kodları metin, tarihleri ISO, öncül paketleri virgülle girin. Tekne, kod ve iş tanımı gereklidir. Kapanışa kanıt ekleyin. Önce önizleyin. Filtresiz komuta `--save-new /private/NB-026/nb-tracker/WBS.json` ekleyerek yeni tam kopya kaydedin. Mevcut dosyalar korunur. Tek çalışma kaynağı seçin.

```sh
python3 tools/wbs.py /private/MB-WBS.xlsx NB-026
python3 tools/wbs.py /private/MB-WBS.xlsx NB-026 --block B12 --discipline Piping --blocked-by WP-30
```

<a id="wbs-import"></a>

### `mb wbs import` · Excel import / Excel aktarımı

“Check my WBS spreadsheet.” — Read only the WBS sheet and compare validated rows with existing project codes. Show added, changed, conflicting and unchanged items. Never overwrite a baseline. Require scoped approval before saving. The local helper exports a new full JSON snapshot only.

“İş kırılımı tablomu kontrol et.” — Yalnızca WBS sayfasını oku ve doğrulanan satırları proje kodlarıyla karşılaştır. Yeni, değişen, çelişkili ve aynı kayıtları göster. Onaylı planı ezme. Yazma için kapsamlı izin ara. Yerel araç yeni tam JSON kopyası çıkarır.

<a id="risks"></a>

## Risk register / Risk kaydı

### `mb risks` · Risk register / Risk kaydı

“What risks affect NB-026?” — Use the existing 00 risk register as the sole decision log for risks. Link a cause, uncertain event and consequence to a stable RSK ID, source, work package, owner and response. Distinguish an observed issue from a future threat or opportunity. Preview new candidates and deduplicate against open risks before authorized logging.

“NB-026 için hangi riskler var?” — Riskler için mevcut 00 tablosunu tek ana kayıt olarak kullan. Neden, belirsiz olay ve sonucu kalıcı RSK kodu, kaynak, iş paketi, sorumlu ve önlemle bağla. Gerçekleşmiş sorun, olası tehdit ve fırsatı ayır. Yeni adayları açık risklerle karşılaştırıp yetkili kayıt öncesi göster.

<a id="risks-score"></a>

### `mb risks score` · Likelihood and impact / Olasılık ve etki

“How significant is late shaft delivery?” — Use the approved hull scale first. Optional five levels run from rare to almost certain and negligible to severe. Confirm probability and worst credible impact across schedule, cost, quality and safety with evidence. Multiply P by I only on the agreed scale. Missing inputs stay unscored.

“Şaft teslim gecikmesinin önemi nedir?” — Önce teknenin onaylı ölçeğini kullan. İsteğe bağlı beş düzey nadirden neredeyse kesine, ihmal edilebilir etkiden çok ağır etkiye gider. Olasılığı ve süre, maliyet, kalite, emniyet içindeki en ağır makul etkiyi kanıtla teyit et. Yalnız kararlaştırılmış ölçekte çarp. Eksik veriyi puanlama.

**Optional 5 × 5 screening matrix / İsteğe bağlı 5 × 5 ön değerlendirme matrisi**

L Low / Düşük · M Moderate / Orta · H High / Yüksek · C Critical / Kritik

| Probability / Olasılık | Impact 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 5 | 5 M | 10 H | 15 H | 20 C | 25 C |
| 4 | 4 L | 8 M | 12 H | 16 H | 20 C |
| 3 | 3 L | 6 M | 9 M | 12 H | 15 H |
| 2 | 2 L | 4 L | 6 M | 8 M | 10 H |
| 1 | 1 L | 2 L | 3 L | 4 L | 5 M |

<a id="risks-matrix"></a>

### `mb risks matrix` · Risk matrix / Risk matrisi

“Show open risk IDs by priority.” — Group open IDs by likelihood row and impact column. Optional bands are 1–4 low, 5–9 moderate, 10–19 high, 20–25 critical. List unrated items separately. Escalate safety, class and release holds regardless of score.

“Açık riskleri önceliklerine göre göster.” — Açık kodları olasılık satırı ve etki sütununda grupla. Örnek aralıklar 1–4 düşük, 5–9 orta, 10–19 yüksek, 20–25 kritiktir. Puansızları ayrı göster. Emniyet, klas ve yayın engellerini puandan bağımsız ilet.

<a id="risks-schedule"></a>

### `mb risks schedule` · Schedule exposure / Termin riski

“How late is the forecast?” — Compare baseline, forecast and actual separately against the cutoff. State calendar and dependencies. Show delay exposure in calendar days per item without adding overlapping delays or claiming critical path, damages or contractual entitlement.

“Tahmin ne kadar gecikiyor?” — Onaylı plan, tahmin ve gerçekleşmeyi rapor tarihiyle ayrı karşılaştır. Takvim ve bağımlılıkları belirt. Kalem bazında takvim günü farkı ver. Çakışan gecikmeleri toplama, kritik yol veya ceza sonucu çıkarma.

<a id="risks-supply"></a>

### `mb risks supply` · Supply exposure / Tedarik riski

“Will the generator arrive on time?” — Compare promised arrival with required-on-site date and actual receipt. Check vendor drawings, maker approval, FAT notice, transport, certificates, spares and service slot. Flag zero buffer and link the affected package. An order alone cannot prove readiness.

“Jeneratör zamanında gelecek mi?” — Vaat edilen tarihi sahada ihtiyaç tarihi ve gerçek teslimle karşılaştır. Maker resmi, onay, FAT bildirimi, lojistik, sertifika, yedek ve servis tarihini kontrol et. Sıfır tamponu işaretle ve pakete bağla. Sipariş tek başına hazır olunduğunu göstermez.

<a id="risks-technical"></a>

### `mb risks technical` · Technical and class risks / Teknik riskler ve klas

“Which holds may prevent testing?” — Cross-check drawing release, open class comments, hold points, inspection results and NCR verification by linked ID. Escalate missing releases even when marked closed. Distinguish routine review from a confirmed blocker. Never release work.

“Hangi bekleme noktaları testi engelleyebilir?” — İlgili kimliklerle resim yayını, açık klas yorumları, bekleme noktası, muayene ve NCR doğrulamasını kontrol et. Kapalı görünse de eksik izni sorumluya ilet. Rutin inceleme ile doğrulanmış engeli ayır. İş izni verme.

<a id="risks-actions"></a>

### `mb risks actions` · Mitigation actions / Önleyici aksiyonlar

“Which mitigations are overdue?” — Link each intervention to an owner, due date, trigger, fallback and evidence in 00. Record the residual assessment separately after verifying the control. Preserve the initial rating and change history. Use existing weekly action IDs and require authorized disposition for closure.

“Hangi risk azaltma işleri gecikti?” — Her önlemi sorumlu, termin, tetikleyici, yedek plan ve dayanakla 00 kaydına bağla. Önlemi doğruladıktan sonra kalan riski ayrı değerlendir. İlk puanı ve geçmişi koru. Haftalık aksiyon kodlarını kullan. Kapanış için yetkili karar ara.

### Read-only weekly check / Salt okunur haftalık kontrol

Use the exact Hull ID and yard value from 00. The Python helper expects the supplied English column names, English status values and single-line Markdown rows. For the optional five-level matrix enter integers 1–5 in Probability and Impact. Keep descriptive consequences in Threat or opportunity. Omit the flag for other project scales. Missing registers are shown under unavailable. The report reflects the current snapshot, not a historical reconstruction.

00 içindeki Hull ID and yard değerini aynen kullanın. Python aracı şablondaki İngilizce sütun ve durum adlarını, tek satırlı Markdown kayıtlarını bekler. İsteğe bağlı beşli matris için Probability ve Impact alanlarına 1–5 arası tam sayı girin. Sonucu Threat or opportunity metninde açıklayın. Başka bir ölçekte son seçeneği kaldırın. Eksik kaynaklar unavailable altında gösterilir. Rapor güncel kayıtlara dayanır.

```sh
python3 tools/risks.py /private/Series/NB-026/nb-tracker NB-026 2027-01-04 --five-level
```

**Fictional example / Kurgusal örnek**

A pump due on 5 January is promised for 8 January. The three-day gap points to WP-20 and RSK-0001. If confirmed at P4 × I5, this risk scores 20. Check the shop sequence and approved mitigation before updating the weekly plan. A hold without release evidence appears separately.

5 Ocak’ta gereken pompa için 8 Ocak taahhüdü var. Üç günlük fark WP-20 ve RSK-0001’e bağlı. Olasılık 4 ve etki 5 olarak teyit edilirse puan 20 olur. Haftalık planı değiştirmeden önce montaj sırası ve onaylı önlemi kontrol edin. İzni belgelenmemiş bekleme noktası ayrıca görünür.

<a id="risks-weekly"></a>

### `mb risks weekly` · Weekly early warning / Haftalık erken uyarı

“What needs attention this week?” — Show urgent holds before ranked risks and the next seven days of actions. Reuse existing IDs and flag unavailable sources. Do not add duplicate daily or weekly files.

“Bu hafta hangi işlere öncelik vermeliyim?” — Önce acil engelleri, ardından öncelikli riskleri ve yedi günlük aksiyonları göster. Mevcut kodları kullan ve okunamayan kaynakları belirt. Yeni günlük veya haftalık dosya açma.

<a id="progress"></a>

## Physical progress and earned value / Fiziksel ilerleme ve kazanılmış değer

### Block production / Blok imalatı

“Show steel progress and late blocks.” Use `mb progress`. For first setup, copy the [blank master](../templates/production/BLOCK-PROGRESS.md) to the private tracker alongside 00. Keep the same filename. Enter the exact hull ID from 00, report date, plan revisions and weight basis. Define stages totaling 100%, then enter each block’s tonnes once. Add one cumulative row for every block and stage. Keep the headings. Use YYYY-MM-DD. Log edits in History.

“Çelik ilerlemesini ve geciken blokları göster.” `mb progress` kullanın. İlk kurulumda [boş şablonu](../templates/production/BLOCK-PROGRESS.md) aynı adla özel takip klasörüne, 00 kaydının yanına kopyalayın. 00’daki tekne numarasını aynen girin. Rapor tarihini, plan revizyonlarını ve ağırlık dayanağını yazın. Toplamı %100 olan kademeleri tanımlayın. Her bloğun tonajını yalnız blok listesine girin. Her blok ve kademe için tek bir birikimli satır tutun. Başlıkları koruyun. Tarihlerde YYYY-MM-DD kullanın. Değişiklikleri geçmişe yazın.

```bash
python3 tools/block_progress.py NB-DEMO/nb-tracker
```

**Fictional NB-DEMO · 2027-01-06.** With 100 t at 100% cutting and 300 t at 40%, cutting is 55%. A task running January 1–11 is planned at 6/11 or 54.55% by day end. This assumes linear calendar progress including both dates. Positive acceptance requires evidence. Leave unknowns blank. Zero means measured zero.

**Kurgusal NB-DEMO · 2027-01-06.** Kesimde 100 t için %100 ve 300 t için %40 bildirildiyse kademe %55’tir. 1–11 Ocak işinde gün sonu planı 6/11, yani %54,55’tir. İki tarih dahil takvim günlerine doğrusal dağılım varsayılır. Pozitif kabul için kanıt gerekir. Bilinmeyeni boş bırakın. Sıfır ölçülmüş sıfırdır.

Ask for several stages in one message, e.g. “Cutting and erection, with my note on B01.” No extra question if clear. See [coverage and late work](../skills/mb-shipbuilding-project-skill/references/progress.md). Use `--json` for structured output.

Birden çok kademeyi tek mesajda isteyin. Örneğin “Kesim ve erection, B01 notumu da ekle.” İstek açıksa ek soru sorulmaz. [Kapsam ve geciken işler](../skills/mb-shipbuilding-project-skill/references/progress.md) kurallarına bakın. Yapılandırılmış çıktı için `--json` kullanın.

**Tonnes.** Enter 1200 for twelve hundred tonnes. Both 1.200 and 1,200 mean 1.2 t and trigger a warning. Check the block count and total tonnes first. Enter 50 for 50%.

**Jobs with unknown delay status.** Check the revised plan if any revised date is entered. Otherwise check the baseline. An invalid start, a missing or invalid finish, or reversed dates prevent the check for unfinished work. A blank start with a valid finish is sufficient for the check. Pairs without dates are omitted. If a finish has passed and reported progress is blank, verify the report before deciding whether the job is late. For older reports, check the warning about later records.

**Tonaj.** Bin iki yüz ton için 1200 girin. 1.200 ve 1,200 yazımları 1,2 t okunur ve uyarı verir. Önce blok sayısını ve toplam tonajı kontrol edin. %50 için 50 girin.

**Gecikmesi değerlendirilemeyen işler.** Revize tarih girilmişse revize planı, aksi halde baz planı kontrol edin. Tamamlandığı bildirilmemiş bir işte hatalı başlangıç, eksik veya geçersiz bitiş ya da ters tarihler gecikme kontrolünü engeller. Başlangıç boşsa geçerli bitiş tek başına yeterlidir. Tarihsiz çiftler listelenmez. Bitiş geçmiş ve bildirilen ilerleme boşsa gecikme kararı vermeden önce saha bildirimini doğrulayın. Geçmiş tarihli raporlarda daha yeni kayıtlar için üstteki uyarıya bakın.

**NB-DEMO · B02/ST-01** — If this stage does not apply, enter `Not applicable` or `Uygulanmaz` in `Reported %` and “No panel, plan note P-01” in `Evidence`. Leave `Accepted %` blank or repeat the marker. Leave actual dates blank. A blank row or N/A means unknown. Record the change in History. Removing work from scope can change the hull percentage without new production.

**NB-DEMO · B02/ST-01** — Bu kademe uygulanmıyorsa `Reported %` hücresine `Uygulanmaz` veya `Not applicable`, `Evidence` hücresine “Panel yok, plan notu P-01” yazın. `Accepted %` boş kalsın veya aynı ifadeyi tekrarlayın. Gerçek tarihleri boş bırakın. Boş satır veya N/A, bilinmeyen veridir. Değişikliği History / Geçmiş bölümüne kaydedin. Kapsamdan çıkarma, yeni iş yapılmadan tekne yüzdesini değiştirebilir.

The excluded pair accounts for 7.50% of the original weight in the two-block example. Reported progress becomes 10.81% and accepted progress 9.19%.

İki bloklu örnekte bu çift ilk iş ağırlığının %7,50’sidir. Bildirilen ilerleme %10,81, kabul edilen ilerleme %9,19 olur.

### Work packages / İş paketleri

`mb progress` — “Compare B12 with the approved plan at 8 January.” Use cumulative accepted quantities. `mb evm` — “Compare cost efficiency and plan performance.” Only for authorized cost data.

`mb progress` — “8 Ocak itibarıyla B12’yi onaylı planla karşılaştır.” Birikimli kabul miktarlarını kullanın. `mb evm` — “Maliyet ve program performansını karşılaştır.” Maliyet verileri için yetki gerekir.

| Fictional package / Kurgusal paket | Weight / Pay | Total / Toplam | Plan | Accepted / Kabul | Budget / Bütçe EUR |
|---|---:|---:|---:|---:|---:|
| WP-10 Steel / Çelik | 60% | 100 t | 80 t | 70 t | 50,000 |
| WP-20 Piping / Boru | 40% | 50 spool | 25 | 15 | 50,000 |

The approved physical mix gives 68% planned and 54% accepted, 14 percentage points behind. With EUR 62,500 incurred, PV is EUR 65,000 and EV is EUR 50,000. SPI is 0.7692 and CPI is 0.80. If cost efficiency persists, the conditional forecast is EUR 125,000.

Fiziksel plan %68, kabul edilen ilerleme %54, fark −14 yüzde puan. Gerçekleşen maliyet 62.500 EUR. Bütçe bazında PV 65.000, EV 50.000 EUR. SPI 0,7692 ve CPI 0,80. Aynı maliyet verimi sürerse tahmini toplam maliyet 125.000 EUR olur.

[Optional input example / İsteğe bağlı girdi örneği](../templates/planning/Progress-Example.json) · [Rules / Kurallar](../skills/mb-shipbuilding-project-skill/references/progress.md)

```sh
python3 tools/progress.py templates/planning/Progress-Example.json
python3 tools/progress.py templates/planning/Progress-Example.json --costs
```

Use a private copy with a single cutoff, baseline and weight basis. Each row has a unique leaf ID, unit, scope quantity, cumulative plan, cumulative accepted quantity and evidence. Optional `--wbs PATH` verifies the complete leaf set against the JSON export. The assistant can prepare this input from existing records. No new weekly form is required.

Özel kopyada tek kesim tarihi, baz plan ve ağırlık dayanağı kullanın. Her satırda tekil alt iş kodu, birim, kapsam miktarı, birikimli plan, kabul ve kanıt bulunur. İsteğe bağlı `--wbs DOSYA` ile tüm alt işler JSON aktarımıyla karşılaştırılır. Asistan bu girdiyi mevcut kayıtlardan hazırlayabilir. Yeni haftalık form gerekmez.

<a id="schedule"></a>

## Critical path and schedule / Kritik yol ve iş programı

`mb cpm` — “Which activities drive delivery?” Check zero-float branches against the remaining network. `mb cpm delay` — “Extend WP-20 by four working days.” Compare both results without saving changes.

`mb cpm` — “Teslimi hangi işler belirliyor?” Kalan ağın sıfır bolluklu kollarını inceleyin. `mb cpm delay` — “WP-20 süresini dört iş günü uzatırsak ne olur?” İki senaryoyu kaydetmeden karşılaştırın.

[Network example / Ağ örneği](../templates/planning/Schedule-Example.json) · [Scheduling rules / Hesap kuralları](../skills/mb-shipbuilding-project-skill/references/schedule.md)

```sh
python3 tools/cpm.py templates/planning/Schedule-Example.json
python3 tools/cpm.py templates/planning/Schedule-Example.json --extend WP-20=4
```

The fictional plan starts Monday 11 January 2027. Wednesday 13 January is closed. Engine seating takes five working days, cooling piping three. Both precede two days of commissioning and one day of trials. Durations are remaining full working days. Use explicit ISO weekdays (Monday 1 to Sunday 7), holiday dates, and predecessor arrays. An empty array means no predecessor. The default link is FS with no lag. Example SS link with two working days of lag: `{"id":"WP-10","type":"SS","lag":2}`. Optional `--wbs PATH` checks all leaf IDs and predecessors against a matching WBS export. Use the complete endpoint scope. Multiple calendars, fractional shifts and resource levelling are outside this helper.

Kurgusal plan 11 Ocak 2027 Pazartesi başlar. 13 Ocak çalışılmaz. Ana makine yerleşimi beş, soğutma borusu üç iş günü sürer. İki kol da tamamlandıktan sonra iki gün devreye alma ve bir gün tecrübe yapılır. Süreleri kalan tam iş günü olarak girin. Çalışma günlerini pazartesi 1, pazar 7 olacak şekilde seçin. Tatilleri ve öncülleri yazın. Boş liste öncül olmadığını gösterir. Varsayılan bağ beklemesiz FS’dir. İsteğe bağlı `--wbs DOSYA` aynı kapsamın alt iş ve öncüllerini doğrular. Araç çoklu takvim, kesirli vardiya ve kaynak dengelemesi yapmaz.

| WP-20 extra workdays / Ek iş günü | Finish / Bitiş | Effect in workdays / Etki (iş günü) | Driving branch / Kritik kol |
|---|---|---|---|
| 0 | 2027-01-21 | 0 | WP-10 |
| 2 | 2027-01-21 | 0 | WP-10 + WP-20 |
| 4 | 2027-01-25 | 2 | WP-20 |

ES, EF, LS and LF are workday boundaries from zero. Calendar dates show inclusive occupied days. Deadline variance is positive when late. No forecast is a release or a contractual determination.

ES, EF, LS ve LF sıfırdan başlayan iş günü sınırlarıdır. Tarihler çalışılan ilk ve son günü gösterir. Pozitif termin farkı gecikme anlamına gelir. Tahminler iş izni veya sözleşmesel karar oluşturmaz.

<a id="dashboard"></a>

## Management dashboard / Yönetim raporu

`mb dashboard` — “Show only critical work and give me Excel and PDF.” Reuse the approved schedule, optional progress and role. Lead with finish and variance for managers, critical links for planners or assigned IDs for field staff. Keep project dates based on the full network. Never infer assignments or permissions. If the network is missing, show a text summary from available records and label gaps. Never invent a file.

`mb dashboard` — “Kritik işleri göster, Excel ve PDF ver.” Onaylı programı, varsa ilerleme kayıtlarını ve görev profilini kullan. Yöneticiye bitiş ve sapmayı, planlamacıya kritik bağlantıları, sahaya atanmış işleri önce göster. Proje bitişini tüm ağdan hesapla. Görev ve yetki varsayma. Ağ eksikse mevcut kayıtlardan metin özeti ver, eksikleri belirt. Üretilmeyen dosyayı hazır gösterme.

```bash
python3 tools/dashboard.py templates/planning/Schedule-Example.json Review.html --progress templates/planning/Progress-Example.json
python3 tools/dashboard.py templates/planning/Schedule-Example.json Critical.xlsx --critical
```

Open HTML locally and print to PDF in landscape. Excel requires `python3 -m pip install XlsxWriter`. Use a new output name. D1 is the first working day. For long schedules each Excel column starts at the indicated working day and ends before the next. ES and EF are working-day offsets. Only combine matching hull, cutoff and baseline. Keep progress scope visible. The files show the full network or all critical rows, so check access before sharing.

HTML dosyasını yerel açıp yatay PDF olarak yazdırın. Excel için XlsxWriter kurun. Yeni dosya adı kullanın. D1 ilk iş günüdür. Uzun programlarda Excel sütunu belirtilen iş gününden sonraki sütunun başlangıcına kadar uzanır. ES ve EF başlangıçtan itibaren iş günü sayılarıdır. Tekne, kesim tarihi ve baz plan eşleşmelidir. İlerleme kapsamını belirtin. Dosyalar tüm ağı veya tüm kritik işleri içerir. Paylaşmadan önce erişimi kontrol edin.

Apply choices.md across this package. Skip resolved questions. For unresolved choices use single or multiple selection as appropriate, Other / Your note and a text fallback (A Excel, B PDF, X note, e.g. A+B). Never change records from a selection alone.

Paket boyunca choices.md kurallarını uygula. Açık yanıtı tekrar sorma. Eksik kararlarda tekli veya çoklu seçim, Diğer / Notunuz ve metin alternatifi sun (A Excel, B PDF, X not, örneğin A+B). Seçim tek başına kayıt değiştirmez.

<a id="rules"></a>

## Class and flag applicability / Klas ve bayrak uygulanabilirliği

`mb rules` — “Review flag requirements for the keel date.” Use register 03. Show one row per authority and clause with source edition, section, entry into force, event, threshold, evidence, written scope, owner, due date and next action. Verify vessel type, tonnage, service, flag, class notation, amendments and exceptions against current primary sources. Separate flag and class decisions. Never infer compliance, exemption or closure. Keep ordinary TQs without rule fields separate from the regulatory matrix.

`mb rules` — “Omurga tarihine göre bayrak gereklerini tara.” 03 kaydında her makam ve madde için kaynak baskısı, madde, yürürlük, olay, eşik, kanıt, yazılı kapsam kararı, sorumlu, termin ve sonraki işi göster. Gemi tipi, tonaj, sefer, bayrak, klas notasyonu, değişiklikler ve istisnaları güncel birincil kaynaklarla doğrula. Klas ve bayrak kararlarını ayrı tut. Uygunluk, muafiyet veya kapanış varsayma. Mevzuat alanı olmayan sıradan teknik soruları ayrı göster.

`python3 tools/review.py rules path/to/nb-tracker "NB-DEMO" 2027-01-08`

Use the exact charter hull and yard value. The helper reads one local tracker and skips cancelled rows. It only compares a single inclusive lower bound for contract, keel or delivery. Other triggers, multiple conditions and uncertain dates need manual review. No live regulatory feed. For older tables, map optional fields by name, keep unknowns as TBD. Use shared choices for missing decisions.

00 dosyasındaki tekne ve tersane değerini aynen kullanın. Araç tek proje klasörünü okur, iptal edilen kayıtları atlar. Yalnız contract, keel veya delivery için dahil alt sınırı karşılaştırır. Diğer koşullar, birleşik hükümler ve belirsiz tarihler elle incelenir. Canlı mevzuat bağlantısı yoktur. Eski tablolarda isteğe bağlı alanları adlarıyla eşleyin, bilinmeyenleri TBD bırakın. Eksik kararlarda ortak seçim kurallarını kullanın.

<a id="supply"></a>

## Maker and logistics tracking / Üretici ve sevkiyat takibi

`mb supply` — “Which long-lead packages threaten installation?” Use 04, one ID per shipment lot linked to its PO line and installation activity. Lead with overdue and uncertain releases, negative margins, long-lead items, owner and next action. Keep maker approval, vendor documents, build, FAT, shipment, receipt, certificates and release separate. Never infer acceptance from dates. Respect disabled modules and read permissions. Apply shared choices for unresolved lots, multiple selections and notes.

`mb supply` — “Hangi uzun terminli ekipmanlar montajı riske atıyor?” 04 kaydında her sevkiyat partisine ayrı kimlik verin, sipariş satırı ve montaj işiyle ilişkilendirin. Geciken ve teyitsiz serbest bırakmaları, eksi süre paylarını, uzun terminli kalemleri, sorumluyu ve sonraki işi öne alın. Maker onayı, üretici dokümanları, imalat, FAT, sevk, mal kabul, sertifika ve kullanım iznini ayrı izleyin. Tarihten kabul sonucu çıkarmayın. Kapalı modüllere ve erişim izinlerine uyun. Belirsiz partiler için ortak çoklu seçim ve not kurallarını uygulayın.

`python3 tools/review.py supply path/to/nb-tracker "NB-DEMO" 2027-01-08`

Use the exact charter hull and yard value. For this calculation Required on site means the installation need date. If your register uses a goods receipt deadline instead, reconcile it before calculating. Use actual release first. Otherwise estimate readiness from receipt, then ETA, then promised arrival in that order plus inspection calendar days. Unknown days stay unknown. Positive margin is spare time. Verify stale forecasts before relying on them. Mark nonrequired evidence N/A only with a documented basis. No automatic supplier updates.

00 dosyasındaki tekne ve tersane değerini aynen kullanın. Bu hesapta Required on site montaj ihtiyaç tarihidir. Alan mal kabul terminini gösteriyorsa önce tarih anlamını netleştirin. Fiilî kullanım izni varsa onu esas alın. Yoksa sırasıyla fiilî varış, ETA veya taahhüt tarihinden ilk mevcut olana muayene süresini takvim günü olarak ekleyin. Bilinmeyen süreyi sıfır saymayın. Pozitif pay kalan süredir. Eski tahminleri teyit edin. Gerekmeyen belgeler için yalnız dayanak varsa N/A kullanın. Tedarikçiden otomatik veri çekilmez.

<a id="claims"></a>

## Contracts and claims / Sözleşme ve talepler

`mb claims` — “Which notices and guarantees need action this week?” Reuse authorized registers 12 and 13. Link a claim to a correspondence ID using Notice ID. Report each obligation once, earliest disputed dates first, with owner, clause, evidence, action and remaining calendar days. Separate requested and decision-backed extensions from schedule impact. Keep commercial amounts restricted. Do not send letters, alter delivery, declare rights lost or renew guarantees.

`mb claims` — “Bu hafta hangi ihbar ve teminatlara işlem gerekiyor?” Yetki kapsamındaki 12 ve 13 kayıtlarını kullan. Talebi Notice ID ile yazışmaya bağla. Aynı yükümlülüğü bir kez göster. Çelişkili tarihlerde erken olanı öne al. Sorumlu, madde, kanıt, işlem ve kalan takvim gününü belirt. Talep edilen ve karara bağlanan süreleri program etkisinden ayrı tut. Ticari tutarları koru. İhbar gönderme, teslimi değiştirme, hak kaybı ilan etme veya teminat yenileme.

`python3 tools/claims.py path/to/nb-tracker "NB-DEMO" 2028-03-01`

Use the exact charter hull and yard. For calendar days enter Clause, Trigger date, Notice days and Counting. Include counts the trigger as day one. Exclude starts the next day. For business days, time zones or special service rules use a reviewed Notice deadline and leave Counting blank. Confirm recipient, method and time against the contract. Service date needs Service proof. Granted EOT requires Decision ref. Renew by and Guarantee expiry are independent of Warranty end. Check status, including historical closed rows. This is a review aid only.

00 kaydındaki tekne ve tersane değerini aynen kullanın. Takvim günü hesabında maddeyi, başlangıcı, süreyi ve sayım yöntemini girin. Include başlangıcı ilk gün sayar. Exclude ertesi gün başlar. İş günü, saat dilimi veya özel tebliğ koşullarında doğrulanmış Notice deadline girip Counting alanını boş bırakın. Muhatap, yöntem ve saati sözleşmeden doğrulayın. Tebliğ için kanıt, verilen süre için karar referansı gerekir. Teminat yenileme ve bitişini garanti sonundan ayrı tutun. Kapalı geçmiş kayıtların durumunu kontrol edin. Çıktı yalnızca inceleme desteğidir.

Apply choices.md to both workflows. Reuse clear answers. For unresolved items offer single choice for counting, multiple IDs for scope, Other / Your note and text fallback such as A+C with a note. Never use defaults for evidence or approval.

İki iş akışında choices.md geçerlidir. Açık yanıtı tekrar sorma. Belirsizlikte sayım için tekli, kapsam için çoklu seçim, Diğer / Notunuz ve A+C ile not gibi metin alternatifi sun. Kanıt ve onay varsayma.

<a id="weight"></a>

## Weight and stability / Ağırlık ve stabilite

`mb weight` — “Show the CG shift after moving the pump.” Reuse the approved weight report, drawing revisions in 02 and stability calculation, approval and inclining test references in 10. Prepare a temporary scenario from authorized records. Apply choices.md to unresolved changes only. Keep proposals separate from executed changes. Show missing evidence instead of silently dropping rows. Do not edit the approved baseline.

`mb weight` — “Pompa taşındıktan sonra ağırlık merkezi ne kadar değişti?” Onaylı ağırlık raporunu, 02 resim revizyonlarını ve 10 stabilite hesabı, onay ve meyil deneyi referanslarını kullan. Yetkili kayıtlardan geçici senaryo hazırla. Yalnız açık kalan değişiklikler için choices.md uygula. Önerileri fiilî değişikliklerden ayrı tut. Eksik kanıtı göster, satır atlama. Onaylı baz raporu değiştirme.

`python3 tools/weight.py templates/planning/Weight-Example.json`

For real work replace the fictional file with a private copy. Add `--tracker path/to/nb-tracker` to compare the exact charter hull, drawing IDs and revisions, and trial ID. These checks cannot authenticate approvals. Use one condition and signed datum, metric tonnes and metres in LCG, TCG, VCG order. Enter positive masses only, add with to, remove with from, move with both. For a replacement remove the old item and add the new one. Use unique IDs after the baseline date through cutoff, in execution order within each day. Record each revision and evidence reference. An empty change list is valid only for a verified unchanged scope.

Gerçek kullanımda kurgusal dosya yerine özel proje kopyasını kullanın. Tekne ve tersane değeri, resim kimlikleri, revizyonları ve deney kimliği kontrolü için `--tracker path/to/nb-tracker` ekleyin. Bu karşılaştırma onayın geçerliliğini doğrulamaz. Tek yükleme durumu ve ortak eksen başlangıcı ile işaret yönlerini kullanın. Ton ve metre girin. Sıra boyuna, enine, düşey ağırlık merkezidir. Pozitif ağırlık girin. Eklemede add ve to, sökümde remove ve from, taşımada move ve her iki konumu kullanın. Değişimde eskiyi söküp yeniyi ekleyin. Baz tarihinden sonraki değişiklikleri kesim günü dahil benzersiz kimliklerle, aynı gün içinde uygulama sırasıyla verin. Revizyon ve kanıtı belirtin. Boş liste yalnız değişiklik olmadığı doğrulanırsa kullanılabilir.

Final CG equals baseline moments plus signed moment changes divided together by final mass. This is a mass balance only. Refer stability limits, free surface, GM, GZ, intact and damage cases to the responsible engineer and applicable approval authority.

Her eksende başlangıç momenti ile işaretli moment değişimlerinin toplamını son ağırlığa bölün. Bu yalnızca ağırlık ve moment dengesidir. Stabilite sınırları, serbest yüzey, GM, GZ, hasarsız ve yaralı durum değerlendirmelerini sorumlu mühendise ve ilgili onay makamına iletin.

<a id="spaces"></a>

## Tanks, blocks and spaces / Tank, blok ve mahal

`mb spaces` — “What prevents closing TK-01 and B12?” Reuse the authorized hull registers. Lead with open NCRs, holds, missing releases, unresolved IDs and owners. Compare the location with the applicable drawings, ITP, production scope and approval matrix. Check weld/NDT records, penetration and leak tests, coating repairs, outfitting, cleanliness and final inspection where required. Treat a reopened boundary as a fresh review. Keep former permits in history.

`mb spaces` — “TK-01 ve B12’nin kapatılmasını ne engelliyor?” Teknenin izinli kayıtlarını kullan. Açık NCR, bekleme noktası, eksik izin, çözülemeyen bağlantı ve sorumluları öne al. Mahali geçerli resim, ITP, üretim kapsamı ve onay matrisiyle karşılaştır. Gerekli kaynak ve NDT kayıtlarını, geçişleri, sızdırmazlık deneylerini, boya tamirini, teçhizatı, temizliği ve son muayeneyi incele. Yeniden açılan mahali tekrar değerlendir. Önceki izinleri geçmişte koru.

`python3 tools/completion.py spaces path/to/nb-tracker "NB-DEMO" 2028-03-02 TK-01 B12`

Use the exact charter hull and yard. In 09 mark one final inspection per location with Space ID, Space type, Closure permit and Permit state. Example values are TK-01, Tank, CP-07 and Issued. Related IDs might contain `WLD-0001, COT-0001, ITP-0002`. Use exact IDs separated by commas or semicolons. The helper reads 05–09 and 11. It includes direct links and NCRs matching Location or referring back to selected IDs. A count of closed rows with populated fields measures record coverage only. Check free text, permits, dates, exclusions and unlinked work manually. The helper cannot issue permits or authorize entry or closure.

00 kaydındaki tekne ve tersane değerini aynen kullanın. 09’da mahal başına bir son muayene satırına mahal kodu, türü, kapatma izin referansı ve durumunu girin. Örnek değerler TK-01, Tank, CP-07 ve Issued. Related IDs alanına `WLD-0001, COT-0001, ITP-0002` gibi tam kimlikleri virgülle veya noktalı virgülle ayırarak yazın. Araç 05–09 ve 11’i okur. Doğrudan bağlantıları, mahal koduyla eşleşen veya seçili kayıtlara atıf yapan NCR’ları gösterir. Alanları dolu kapalı satır sayısı yalnız kayıt kapsamını gösterir. Serbest metni, izinleri, tarihleri, istisnaları ve bağlantısız işleri ayrıca inceleyin. Araç izin vermez, giriş veya kapatma yetkisi oluşturmaz.

Apply choices.md throughout Package 3. Skip questions for clear requests. Offer unresolved scopes together with multiple selection, Other / Your note and a text fallback like A+C. For older records, show an evidence draft with gaps. Never require a new form. A selection cannot grant approval.

Paket 3 boyunca choices.md kurallarını uygula. Açık isteği tekrar sorma. Belirsiz kapsamları tek seferde çoklu seçim, Diğer / Notunuz ve A+C gibi metin seçeneğiyle sun. Eski kayıtlarda eksikleri gösteren kanıt taslağı hazırla. Yeni form zorunluluğu getirme. Seçim onay sağlamaz.

<a id="system-handover"></a>

## System handover / Sistem teslimi

`mb handover` — “What is missing from the SW-01 seawater system turnover package?” Review system transfer, separate from shift notes and session checkpoints. Build a draft evidence index from authorized records. Start with the package boundary and revision. List MC, COM and HO, signed protocols, open punch items by assigned severity, owners, dates and next actions. Cross-check the approval matrix. Escalate missing releases or disputed applicability. Never infer start-up permission, energization, acceptance or custody from this index.

`mb handover` — “SW-01 deniz suyu sistemi devir paketinde ne eksik?” Sistem devrini vardiya ve oturum devrinden ayrı incele. İzinli kayıtlardan taslak kanıt dizini oluştur. Önce paket sınırını ve revizyonu göster. MC, COM ve HO aşamalarını, imzalı protokolleri, önem derecesine göre açık punch maddelerini, sorumluları, tarihleri ve sonraki işleri listele. Onay matrisiyle karşılaştır. Eksik izin veya tartışmalı kapsamı yetkiliye ilet. Dizinden start-up, enerjilendirme, kabul veya sorumluluk devri sonucu çıkarma.

`python3 tools/completion.py handover path/to/nb-tracker "NB-DEMO" 2028-03-02 SW-01 FW-02`

Use the exact charter hull and yard. Tag existing rows in 10 with Package ID, Stage, Stage date and Signed ref. In Related IDs link 06 installation, test pack and reinstatement, 09 ITP releases and 11 exceptions. Keep prerequisites and retests in their own ID fields. For example, MC row TR-0001 links SYS-0001 and ITP-0001. COM row TR-0002 cites TR-0001, target, measured values and verdict. HO row TR-0003 cites TR-0002, receiving party and signed dossier reference. Preserve failed attempts. Verify the retest, redlines, manuals, spares and any signed carryover agreement independently.

00’daki tekne ve tersane değerini aynen kullanın. 10’daki mevcut satırlara paket kodu, aşama, tarih ve imzalı belge referansını ekleyin. Related IDs üzerinden 06 montaj, test paketi ve eski duruma getirme kayıtlarını, 09 ITP izinlerini ve 11 eksiklerini bağlayın. Ön koşul ve tekrar deneylerini kendi kimlik alanlarında tutun. Örneğin MC satırı TR-0001, SYS-0001 ve ITP-0001’e bağlanır. COM satırı TR-0002’de TR-0001 ön koşulu, hedef, ölçüm ve sonuç bulunur. HO satırı TR-0003’te TR-0002, teslim alan taraf ve imzalı dosya referansı yer alır. Başarısız denemeleri koruyun. Tekrar testini, saha revizyonlarını, kılavuzları, yedekleri ve imzalı devreden iş mutabakatlarını ayrıca inceleyin.

The helper reads 06, 09–11 and follows direct links plus reverse NCR references. It checks populated fields and dates, not document authenticity. Adapt the three-stage checklist to the approved scope. Review missing or nonapplicable items and unlinked work manually. Use choices.md for unresolved package selections, multiple IDs and custom notes.

Araç 06 ve 09–11 kayıtlarını, doğrudan bağlantıları ve ters NCR atıflarını tarar. Alanları ve tarihleri kontrol eder. Belge doğruluğunu yetkili kişi teyit eder. Üç aşamalı listeyi onaylı kapsama uyarlayın. Eksik, uygulanmayan veya bağlantısız işleri ayrıca inceleyin. Belirsiz paket seçimi, çoklu kimlik ve notlar için choices.md kullanın.

<a id="demo"></a>

## Open source quality / Açık kaynak kalitesi

`mb demo` — “Show me an example of a blocked tank and an incomplete handover.” Use fictional NB-DEMO only. Keep real project memory separate. Run `python3 tools/demo.py` locally for a temporary 14-register example. To retain it use `python3 tools/demo.py --save ../NB-DEMO` with a new directory. Review TK-01 for pending coating, inspection and NCR records. SW-01 lacks a handover signature. Without tools describe the example in chat. Never write it to a real tracker.

`mb demo` — “Kapatılamayan bir tank ve eksik sistem devri örneği göster.” Yalnız kurgusal NB-DEMO kullan. Gerçek proje hafızasından ayrı tut. Geçici 14 kayıtlı örnek için `python3 tools/demo.py` çalıştır. Saklamak için yeni bir klasörde `python3 tools/demo.py --save ../NB-DEMO` kullan. TK-01’de boya, muayene ve NCR açıktır. SW-01’de devir imzası eksiktir. Araç yoksa sohbette anlat. Gerçek proje kayıtlarına yazma.

<a id="commercial"></a>

## Commercial scope / Ticari kapsam

`mb commercial` — “Can I sell training and a private ERP connector?” Read COMMERCIAL.md and LICENSING.md. Assess each deliverable separately. Reuse clear facts. For unresolved scope offer multiple choices for training, support, library and ERP, Other / Your note and text fallback under choices.md. Show deliverable, source rights, distribution, remote access, missing evidence and next action. Keep business details private. Never issue legal approval or grant rights.

`mb commercial` — “Eğitim ve özel ERP bağlantısı satabilir miyim?” COMMERCIAL.md ve LICENSING.md üzerinden her kalemi ayrı incele. Açık bilgiyi tekrar sorma. Belirsiz kapsam için choices.md uyarınca eğitim, destek, kütüphane ve ERP çoklu seçimi, Diğer / Notunuz ve metin alternatifi sun. Teslim kalemini, kaynak haklarını, dağıtımı, ağ erişimini, eksik kanıtı ve sonraki işi göster. Ticari ayrıntıları gizli tut. Hukuki onay veya lisans verme.

<a id="qa28"></a>

## Closure evidence / Kapatma kanıtları

For `mb handover` and `mb spaces` check every flagged ID. H, HP, Hold and Hold Point all require release evidence. Record a clear final verdict such as “QC • Pass”. Inspect every attempt and reconcile record counts before any release.

`mb handover` ve `mb spaces` için işaretlenen kimlikleri kontrol edin. H, HP, Hold ve Hold Point aynı izin kontrolünden geçer. “KK • Başarılı” gibi açık sonuç yazın. İzin öncesi her denemeyi ve kayıt sayısını doğrulayın.

<a id="qa29"></a>

## Consistent reports / Tutarlı raporlar

`mb risks weekly` and `mb supply` compare readiness with installation need. A 12 March need and 11 March ETA plus three inspection days gives −2 calendar days. Review arrivals before planned manufacture. `mb handover` flags circular prerequisites within the package. Reconcile baseline units before `mb weight`.

`mb risks weekly` ve `mb supply` montaj ihtiyacıyla hazır olma tarihini karşılaştırır. 12 Mart ihtiyacı, 11 Mart ETA ve üç gün muayene için pay −2 takvim günüdür. İmalat hedefinden erken varışı teyit edin. `mb handover` paket içindeki ön koşul döngülerini gösterir. `mb weight` öncesi baz birimlerini uzlaştırın.

<a id="qa30"></a>

## Choices and navigation / Seçimler ve gezinme

Select “Decide later” to pause a group, then “Resume” to restore picks and notes. Save JSON privately before closing. Only the copied summary omits draft details. [Find a command](#task-index).

“Daha sonra” grubu erteler. “Devam et” seçim ve notları geri getirir. Kapatmadan önce JSON dosyasını özel ortamda saklayın. Kopyalanan özet taslak ayrıntılarını içermez. [Komut bul](#task-index).

<a id="qa31"></a>

## Context and session continuity / Bağlam ve oturum sürekliliği

Use [MB-Quick.txt](../MB-Quick.txt) for a short, read-only session. Ask “Draft a handover without saving”. In a new session supply that snapshot and the relevant current rows, then use `mb resume`. For changes use the full guide and verify the hull and permissions again.

Kısa ve salt okunur oturumda [MB-Quick.txt](../MB-Quick.txt) kullanın. “Kaydetmeden devir özeti hazırla” deyin. Yeni oturumda özeti ve ilgili güncel kayıtları verip `mb resume` yazın. Değişiklikler için tam rehberle tekneyi ve yetkiyi tekrar doğrulayın.

<a id="qa32"></a>

## Regression and portability / Regresyon ve taşınabilirlik

[Run the validation cases](VALIDATION.md) before relying on a new host. Compare expected IDs with actual results. File checks cannot guarantee a model’s answers.

Yeni ortamı kullanmadan önce [doğrulama senaryolarını](VALIDATION.md) çalıştırın. Beklenen ve gerçek kimlikleri karşılaştırın. Dosya kontrolleri model yanıtlarını garanti etmez.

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

## Report checks / Rapor kontrolleri

Compare block IDs and tonnes per block in both progress and owner reports. A swap can change progress even when total tonnes stay constant. If an older JSON lacks `block_tonnes`, state that block tonnage changes could not be checked.

İlerleme ve armatör raporlarında blok kodlarını ve her bloğun tonajını karşılaştırın. Toplam tonaj aynı kalsa da tonajların yer değiştirmesi ilerlemeyi değiştirebilir. Eski JSON dosyasında `block_tonnes` yoksa blok tonajı değişiminin denetlenemediğini belirtin.

Within one source, merge matching IDs across sheets (block and stage for progress). Reject duplicates on one sheet. Leave conflicting fields blank and show both values with sheet names. NB-DEMO can use Steel for progress and Plan for dates.

Aynı kaynakta farklı sayfalardaki aynı kimlikleri birleştirin. İlerlemede blok ve kademeyi birlikte kullanın. Tek sayfada tekrarı reddedin. Çelişen alanı boş bırakın, iki değeri sayfa adlarıyla gösterin. NB-DEMO için ilerleme Steel, tarihler Plan sayfasında olabilir.

Match header text first. A column letter also works under a blank header. Flag empty columns. Show mapped cell errors and missing results by address first. Group saved formula results by sheet and column. Only numeric Excel cells accept exponents and round to 12 significant digits. Compare numeric fields by value, so 50 and 50.0 agree. Keep text safeguards for 1E3 and 1.200.

Önce başlık metnini eşleyin. Başlık boşsa sütun harfiyle okuyun. Boş sütunları belirtin. Önce eşlenen hücre hatalarını ve eksik sonuçları adresleriyle verin. Kayıtlı formül sonuçlarını sayfa ve sütuna göre gruplayın. Yalnız sayısal Excel hücrelerinde üslü gösterimi kabul edin ve en çok 12 anlamlı basamak kullanın. Sayısal alanlarda 50 ve 50,0 eşittir. Metin olarak girilen 1E3 reddedilir, 1.200 için ayırıcı uyarısı verilir.

Recognize full IACS society names and Türk Loydu in register 03. Keep unknown authorities for review. Count open entries in 13 without a decision prefix. Hide their IDs and contents.

03 kaydında IACS üyesi klas kuruluşlarının tam adlarını ve Türk Loydu’nu tanıyın. Bilinmeyen kuruluşları kontrolde tutun. 13 kaydında karar öneki olmayan açık satırların yalnız sayısını verin. Kimlik ve içerik göstermeyin.

If lead time, inspection days or order date is invalid, keep the order status unknown. Name the invalid field and flag a valid recorded latest order date that has passed. Do not infer days late.

Tedarik süresi, muayene günü veya sipariş tarihi hatalıysa durumu belirsiz tutun. Hatalı alanı belirtin. Geçerli kayıtlı son sipariş tarihi geçmişse gösterin. Gecikme günü hesaplamayın.

## Partial reports / Eksik verili raporlar

**How much changed this week?** Compare reported and accepted work separately. Use hull totals when both exist. Otherwise match block and stage codes with valid values in both reports. Weight the differences with current tonnes × current stage weight. Divide by the matched weight. Show its share of current applicable work. With missing tonnes, label the result “known-tonnage blocks only” and withhold the coverage percentage. If old pair data or overlap is missing, state that no change can be calculated.

**Bu hafta ne kadar ilerledik?** Bildirilen işi ve kabulü ayrı karşılaştırın. Her iki tekne toplamı varsa bunları kullanın. Aksi halde iki raporda da geçerli değeri olan blok ve kademe kodlarını eşleyin. Farkları güncel tonaj × güncel kademe ağırlığıyla çarpıp toplamı ortak ağırlığa bölün. Güncel uygulanabilir işteki ortak payı gösterin. Tonaj eksikse “yalnız tonajı bilinen bloklar” yazın ve kapsam yüzdesi vermeyin. Eski çift verisi veya ortak iş yoksa farkın hesaplanamadığını belirtin.

**NB-DEMO** · With B02/ST-03 unreported, the measurable result is 16.77 at 77.50% coverage. B01/ST-02 moving from 40 to 50 adds 1.94 percentage points on common scope. Label these figures in the owner draft. Count unfinished rows without any plan date by stage as unassessed. Exclude valid non-applicable rows. Group missing actual dates by stage and reason. Keep row details in JSON.

**NB-DEMO** · B02/ST-03 bildirilmemişse hesaplanabilen sonuç 16,77 ve kapsam %77,50 olur. B01/ST-02’nin 40’tan 50’ye çıkması ortak kapsamda +1,94 yüzde puan getirir. Armatör taslağında bu değerlerin kapsamını belirtin. Plan tarihi bulunmayan bitmemiş işleri kademeye göre sayın, gecikmenin değerlendirilemediğini yazın. Geçerli uygulanmaz işleri saymayın. Eksik gerçek tarihleri kademe ve nedene göre gruplayın. Satır ayrıntılarını JSON’da tutun.

**Excel** · Skip subtotal IDs such as “7 blok”, “1 block” and “8 blocks”. Reject duplicate real IDs on one sheet. Write numeric tonnes such as 32.178 as 32.1780. Keep separator warnings for text such as 1.200. Treat numeric zero in a date mapping as blank and count it by column. Group empty IDs and unmapped columns by sheet. Ignore unused empty columns without headers. Show errors, invalid dates and conflicts first with their addresses.

**Excel** · “7 blok”, “1 block” ve “8 blocks” gibi ara toplamları atlayın. Aynı sayfada yinelenen gerçek kodları reddedin. Sayısal 32.178 tonajını 32.1780 yazın. Metin 1.200 için ayırıcı uyarısını koruyun. Tarih dönüşümündeki sayısal sıfırı boş bırakıp sütuna göre sayın. Boş kimlikleri ve eşlenmemiş sütunları sayfaya göre gruplayın. Kullanılmayan başlıksız ve boş sütunları atlayın. Hataları, geçersiz tarihleri ve çelişkileri adresleriyle önce gösterin.

**Trend** · Accept ↑ Rising, → Stable and ↓ Falling. Warn if the arrow contradicts the word or the word is unknown. Preserve the entry.

**Eğilim** · ↑ Artıyor, → Sabit ve ↓ Azalıyor geçerlidir. Ok ve sözcük çelişiyorsa veya sözcük bilinmiyorsa uyarın. Kaydı koruyun.
