<a id="top"></a>

# ![MB Shipbuilding Project Skill](docs/assets/shipyard.svg)

[![v1.47.1](https://img.shields.io/badge/version-v1.47.1-0c435c)](CHANGELOG.md)
[![AGPL-3.0-only](https://img.shields.io/badge/license-AGPL--3.0--only-126959)](LICENSE)
[![Checks / Testler](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/actions/workflows/checks.yml/badge.svg)](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/actions)
[![Registers / Kayıtlar](https://img.shields.io/badge/registers-14-187b87)](templates/nb-tracker)

<a id="english"></a>

**From contract to warranty.** Ask ChatGPT, Gemini, Claude or another AI assistant what is holding up delivery. Trace each answer to a drawing, inspection or project record.

<a id="türkçe"></a>

**Sözleşmeden garanti sonuna.** ChatGPT, Gemini, Claude veya başka bir yapay zekâ asistanına teslimi neyin geciktirdiğini sorun. Yanıttan ilgili çizime, muayeneye veya proje kaydına ulaşın.

[Start / Başla](#start)　·　[Demo / Örnek](#demo)　·　[Commands / Komutlar](#commands)　·　[Handbook / Rehber](#handbook)　·　[FAQ / SSS](docs/FAQ.md)

<a id="start"></a>

## Start here / Buradan başlayın

<p align="center">
  <a href="https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/blob/main/MB-Universal.txt?raw=true"><img src="docs/assets/chat.svg" width="236" alt="Chat / Sohbet — MB-Universal.txt"></a>
  <a href="https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/archive/refs/heads/main.zip"><img src="docs/assets/project.svg" width="236" alt="Full project / Tam proje — ZIP"></a>
  <a href="https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/blob/main/skills/mb-shipbuilding-project-skill/SKILL.md"><img src="docs/assets/editor.svg" width="236" alt="AI editor / AI editörü — SKILL.md"></a>
</p>

**First time?** Attach `MB-Universal.txt` to a chat and paste the example below. Share only records you are authorized to use.

**İlk kez mi kullanıyorsunuz?** `MB-Universal.txt` dosyasını sohbete ekleyip aşağıdaki örneği yapıştırın. Yalnızca paylaşma yetkiniz olan kayıtları kullanın.

<details>
<summary><strong>Which file do I need? / Hangi dosyayı seçmeliyim?</strong></summary>

**[01　Chat / Sohbet　↓ MB-Universal.txt](MB-Universal.txt?raw=true)**

Attach this single guide in a chat. It combines the core instructions, references and blank Markdown templates. Add only records you are authorized to share.

Bu tek dosyayı sohbete yükleyin. Ana talimatları, referansları ve boş Markdown şablonlarını içerir. Yalnızca paylaşma yetkiniz olan proje kayıtlarını ekleyin.

**[02　Full project / Tam proje　↓ ZIP](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/archive/refs/heads/main.zip)**

Download the skill folder, Excel forms, offline selection screen and Python tools together. For a specific version, use [Releases](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/releases).

Skill dosyasını, bağlı klasörleri, Excel formlarını, çevrimdışı seçim ekranını ve Python araçlarını birlikte indirin. Belirli bir sürüm için [Sürümler](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/releases) sayfasını kullanın.

**[03　AI editor / AI editörü　→ SKILL.md](skills/mb-shipbuilding-project-skill/SKILL.md)**

Open the repository in your editor. Point the agent to this entry file and keep the linked folders together. [Setup by platform](docs/UNIVERSAL.md)

Depoyu editörünüzde açın. Ajana bu ana talimat dosyasını gösterin ve bağlı klasörleri birlikte tutun. [Platforma göre kurulum](docs/UNIVERSAL.md)

[Short chat with one topic / Tek konulu kısa sohbet](docs/UNIVERSAL.md#one-topic)

[Short read-only guide / Kısa salt okunur rehber](MB-Quick.txt?raw=true) · [Blank Excel form / Boş Excel formu](templates/intake/MB-Form.xlsx) · [Selection form / Seçim ekranı](templates/selection/MB-Choices.html?raw=true)

</details>

<a id="demo"></a>

## On the slipway / Kızakta

**NB-DEMO**　·　Fictional inspection / Kurgusal muayene

> Which inspections are overdue on 11 August 2026? QA’s ITP-017 was due on 10 August. The hold point is open. What should QA check before work resumes?
>
> Hangi muayeneler gecikti? Rapor tarihi 11 Ağustos 2026. Kalite ekibinin ITP-017 kaydında termin 10 Ağustos. Bekleme noktası açık. İşe devam etmeden önce ekip neyi doğrulamalı?

![ITP-017 · Open hold point, 1 day overdue / Bekleme noktası açık, 1 gün gecikmiş](docs/assets/hold-point.svg)

**Next action**　QA must verify the signed release for ITP-017 before work resumes.<br>
**Sonraki iş**　Kalite ekibi, işe devam edilmeden önce ITP-017 için imzalı izni doğrulamalı.

<details>
<summary><strong>Weekly reporting / Haftalık raporlama</strong> · 4</summary>

## Weekly reporting / Haftalık raporlama

| Request / İstek | What you get / Sonuç |
|---|---|
| `mb progress` | Compare the previous block report and flag scope changes.<br>Önceki blok raporuyla karşılaştırın, kapsam değişimini görün. |
| `mb supply` · `mb risks weekly` | Review order deadlines and project risk bands.<br>En geç sipariş tarihlerini ve proje risk eşiklerini inceleyin. |
| `mb intake preview` | Preview mapped Excel reports with [DATA-SOURCES.md](templates/intake/DATA-SOURCES.md).<br>Kaynak eşlemeleriyle Excel tablolarını kaydetmeden önizleyin. |
| `mb weekly` · “owner report” / “armatör raporu” | Prepare a [private draft](templates/weekly/OWNER-REPORT.md) with dates and counts.<br>Veri tarihlerini ve adetleri gösteren armatör taslağını göndermeden hazırlayın. |

</details>

<a id="commands"></a>

## Command guide / Komut rehberi

![119 commands and subcommands · 10 groups / 119 komut ve alt komut · 10 grup](docs/assets/command-radar.svg)

Expand a group and copy a command into chat. Add a hull, date or equipment tag as needed. Changes require authorization.

Grubu açıp komutu sohbete kopyalayın. Gerektiğinde tekne, tarih veya ekipman kodu ekleyin. Kayıt değişikliği için yetki gerekir.

| Try it / Deneyin | What you get / Sonuç |
|---|---|
| **`mb resume`** | Pick up where you left off.<br>Kaldığınız yerden devam edin. |
| **`mb lookahead 14`** | See what is due in the next 14 days.<br>Önümüzdeki 14 günün işlerini görün. |
| **`mb delivery`** | Identify delivery blockers.<br>Teslimi engelleyen işleri görün. |
| **`mb help delivery`** | Get help with delivery checks.<br>Teslim kontrolleri için yardım alın. |

[Worked examples / Uygulamalı örnekler](docs/USER-GUIDE.md#task-index)　·　[User guide / Kullanım kılavuzu](docs/USER-GUIDE.md)

<details>
<summary><strong>01　Getting started / Başlangıç</strong> · 12</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb help` | Find commands by task<br>İşe göre komut bulur |
| `mb demo` | Try a fictional hull<br>Kurgusal tekneyle örnek gösterir |
| `mb init` | Create missing working registers<br>Eksik takip dosyalarını oluşturur |
| `mb role` | Set your duties for this chat<br>Oturumdaki görevlerinizi tanımlar |
| `mb role reset` | Clear the session role<br>Oturumdaki görev tercihini temizler |
| `mb intake preview` | Compare the form with existing records<br>Formu mevcut kayıtlarla karşılaştırır |
| `mb intake apply` | Save authorized form changes<br>Onaylanan form değişikliklerini kaydeder |
| `mb intake resume` | Continue an incomplete intake<br>Yarım kalan bilgi girişine döner |
| `mb profile` | List vessel profiles<br>Gemi profillerini listeler |
| `mb profile preview` | Preview vessel-specific checks<br>Gemi tipine özgü kontrolleri gösterir |
| `mb profile apply` | Save the chosen profiles<br>Seçilen profilleri tekneye kaydeder |
| `mb profile custom` | Create a private profile template<br>Özel gemi profili şablonu oluşturur |

</details>

<details>
<summary><strong>02　Daily work and handover / Günlük işler ve devir</strong> · 14</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb today` | Prioritize today’s work<br>Bugünün işlerini önceliklendirir |
| `mb daily` | Brief the team on the day ahead<br>Günlük saha özetini hazırlar |
| `mb tomorrow` | Check tomorrow’s preparations<br>Yarının hazırlıklarını kontrol eder |
| `mb my-tasks` | Filter by your responsibilities<br>Sorumlu olduğunuz işleri süzer |
| `mb overdue` | Show overdue work and owners<br>Geciken işleri ve sorumluları gösterir |
| `mb waiting` | List pending replies and approvals<br>Beklenen yanıt ve onayları listeler |
| `mb follow-up` | Identify who to contact next<br>Takip edilecek kişileri ve işleri belirler |
| `mb blockers` | Find what prevents work<br>İşe engel olan konuları bulur |
| `mb missing` | List missing inputs and evidence<br>Eksik bilgi ve belgeleri listeler |
| `mb log` | Record a requested change<br>İstenen değişikliği ilgili kayda işler |
| `mb daily-update` | Process field notes in existing records<br>Saha notlarını mevcut kayıtlara işler |
| `mb end-day` | Prepare a shift handover<br>Vardiya devir özetini hazırlar |
| `mb checkpoint` | Save a project snapshot in memory<br>Güncel durumu proje hafızasına kaydeder |
| `mb resume` | Recall decisions and next actions<br>Kararları ve sıradaki işleri hatırlatır |

</details>

<details>
<summary><strong>03　Planning and performance / Planlama ve performans</strong> · 15</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb review` | Check records for gaps and conflicts<br>Kayıt eksiklerini ve çelişkileri tarar |
| `mb review activities` | Find the next applicable activity<br>Sıradaki uygun inşa faaliyetini bulur |
| `mb weekly-plan` | Plan and track weekly commitments<br>Haftalık işleri planlar ve takip eder |
| `mb weekly` | Summarize progress and exceptions<br>Haftalık ilerlemeyi ve sapmaları özetler |
| `mb lookahead` | Preview work over a chosen period<br>Seçilen dönemin yaklaşan işlerini gösterir |
| `mb milestones` | List project milestones<br>Proje kilometre taşlarını listeler |
| `mb milestones preview` | Preview milestone changes<br>Kilometre taşı değişikliklerini gösterir |
| `mb milestones impact` | Check schedule and payment effects<br>Termin ve ödeme etkilerini inceler |
| `mb milestones apply` | Save approved selections<br>Onaylı kilometre taşı seçimlerini kaydeder |
| `mb milestones history` | Trace previous selections<br>Önceki seçimleri ve dayanakları gösterir |
| `mb cpm` | Calculate critical path and float<br>Kritik yolu ve bollukları hesaplar |
| `mb cpm delay` | Test a delay scenario<br>Gecikmenin bitişe etkisini sınar |
| `mb progress` | Compare block production or work packages with plan<br>Blok imalatını veya iş paketlerini planla karşılaştırır |
| `mb evm` | Calculate earned value indicators<br>Kazanılmış değer göstergelerini hesaplar |
| `mb dashboard` | Combine schedule and progress<br>Programı ve ilerlemeyi tek raporda toplar |

</details>

<details>
<summary><strong>04　Work breakdown / İş kırılımı</strong> · 8</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb wbs` | Show the work breakdown<br>İş kırılım yapısını gösterir |
| `mb wbs area` | Find work by block or space<br>Blok veya mahal bazında iş bulur |
| `mb wbs system` | Browse systems and subsystems<br>Sistem ve alt sistemleri gösterir |
| `mb wbs tag` | Locate an equipment tag<br>Ekipman kodunun bağlı olduğu işi bulur |
| `mb wbs packages` | List work packages<br>İş paketlerini listeler |
| `mb wbs interfaces` | Check handoffs between trades<br>Disiplinler arası bağımlılıkları inceler |
| `mb wbs map` | Match yard codes to the WBS<br>Tersane kodlarını WBS ile eşleştirir |
| `mb wbs import` | Check and import an Excel breakdown<br>Excel iş kırılımını kontrol edip aktarır |

</details>

<details>
<summary><strong>05　Drawings and documents / Çizimler ve belgeler</strong> · 8</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb docs` | Open document control options<br>Belge yönetimi seçeneklerini gösterir |
| `mb docs folders` | Preview the project folder structure<br>Proje klasör yapısını gösterir |
| `mb docs organize` | Propose filing locations<br>Belgeler için kayıt konumu önerir |
| `mb docs find` | Locate a file and its revision<br>Dosya yolunu ve revizyonunu bulur |
| `mb docs check` | Check missing or changed files<br>Eksik ve değişen dosyaları tarar |
| `mb docs review` | Extract obligations and references<br>Belgedeki yükümlülük ve dayanakları çıkarır |
| `mb docs compare` | Compare document revisions<br>Belge revizyonlarını karşılaştırır |
| `mb docs apply` | Apply authorized document changes<br>Onaylı belge işlemlerini uygular |

</details>

<details>
<summary><strong>06　Class, inspections and approvals / Klas, muayene ve onay</strong> · 13</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb rules` | Review class and flag applicability<br>Klas ve bayrak kurallarının kapsamını inceler |
| `mb workflow` | Show the approval sequence<br>Onay sırasını gösterir |
| `mb workflow preview` | Preview a workflow change<br>İş akışı değişikliğini önizler |
| `mb workflow apply` | Save an approved workflow<br>Onaylanan iş akışını kaydeder |
| `mb approval matrix` | Show decision responsibilities<br>Onay yetkilerini ve sorumluları gösterir |
| `mb approvals` | List outstanding decisions<br>Beklenen kararları listeler |
| `mb approvals mine` | Filter approvals by your role<br>Görevinizle ilgili onayları süzer |
| `mb approvals overdue` | Find late approvals<br>Geciken onayları bulur |
| `mb approval history` | Trace decisions by revision<br>Revizyona göre karar geçmişini gösterir |
| `mb hold points` | List stops requiring release<br>Devam izni gereken bekleme noktalarını listeler |
| `mb inspection request` | Draft a survey invitation<br>Muayene daveti taslağı hazırlar |
| `mb release check` | Check evidence for proceeding<br>İşe devam izninin dayanağını kontrol eder |
| `mb closure check` | Check evidence for closeout<br>Kapanış kanıtlarını inceler |

</details>

<details>
<summary><strong>07　Risk, equipment and contracts / Risk, ekipman ve sözleşme</strong> · 11</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb risks` | Review the risk register<br>Risk kayıtlarını inceler |
| `mb risks score` | Score likelihood and impact<br>Olasılık ve etkiyi puanlar |
| `mb risks matrix` | Map risks to the approved scale<br>Riskleri onaylı matriste gösterir |
| `mb risks schedule` | Identify schedule exposure<br>Termin risklerini belirler |
| `mb risks supply` | Check procurement exposure<br>Tedarik risklerini inceler |
| `mb risks technical` | Review technical and class issues<br>Teknik riskleri ve klas konularını tarar |
| `mb risks actions` | Track mitigation owners and dates<br>Önlem sorumlularını ve terminleri izler |
| `mb risks weekly` | Prepare weekly early warnings<br>Haftalık erken uyarıları hazırlar |
| `mb supply` | Check arrival and installation margin<br>Ekipman varışını ve montaj payını kontrol eder |
| `mb claims` | Review notices, time claims and guarantees<br>İhbar, süre uzatımı ve teminat tarihlerini inceler |
| `mb weight` | Review mass and centre of gravity<br>Ağırlık ve ağırlık merkezi değişimini inceler |

</details>

<details>
<summary><strong>08　Trials, docking and delivery / Tecrübeler, havuz ve teslim</strong> · 10</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb spaces` | Review tank and space closure<br>Tank ve mahal kapatma koşullarını inceler |
| `mb handover` | Check system test and handover records<br>Sistem test ve devir kayıtlarını kontrol eder |
| `mb delivery` | Identify delivery blockers<br>Teslim engellerini gösterir |
| `mb pre-delivery` | Run the delivery readiness review<br>Teslim öncesi hazırlığı inceler |
| `mb final-docking` | Review final docking scope<br>Son havuzlama kapsamını inceler |
| `mb docking-checklist` | List outstanding dock work<br>Açık havuz işlerini listeler |
| `mb underwater-inspection` | Check underwater inspection records<br>Su altı muayene kayıtlarını inceler |
| `mb final-painting` | Check coating results and repairs<br>Son boya ölçümlerini ve rötuşları inceler |
| `mb undocking-review` | Check holds before undocking<br>Havuzdan çıkış öncesi engelleri tarar |
| `mb cosmetic-review` | Review visible finish defects<br>Görünür yüzey ve işçilik kusurlarını tarar |

</details>

<details>
<summary><strong>09　Sister ships and templates / Kardeş gemiler ve şablonlar</strong> · 9</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb sister` | Prepare a sister-ship setup<br>Kardeş gemi kurulumunu hazırlar |
| `mb sister compare` | Compare scope and design differences<br>Kapsam ve tasarım farklarını çıkarır |
| `mb sister schedule` | Compare historical durations<br>Geçmiş iş sürelerini karşılaştırır |
| `mb sister documents` | Identify shared documents<br>Ortak belgeleri ve etkilediği gemileri bulur |
| `mb lessons` | Suggest checks from approved lessons<br>Onaylı derslerden kontrol önerir |
| `mb templates` | List available company standards<br>Şirket standartlarını listeler |
| `mb templates save` | Save approved reusable definitions<br>Onaylı tanımları şablona kaydeder |
| `mb templates personal` | Review personal template preferences<br>Kişisel şablon tercihlerini gösterir |
| `mb templates history` | Show template revisions<br>Şablon revizyonlarını gösterir |

</details>

<details>
<summary><strong>10　Personalization and licensing / Kişiselleştirme ve lisans</strong> · 19</summary>

| Command / Komut | Purpose / İşlev |
|---|---|
| `mb modules` | Show active and hidden modules<br>Açık ve gizli modülleri gösterir |
| `mb modules hide` | Hide routine details<br>Rutin ayrıntıları gizler |
| `mb modules show` | Restore a module to reports<br>Modülü yeniden rapora ekler |
| `mb modules focus` | Prioritize selected disciplines<br>Seçilen disiplinleri öne alır |
| `mb fields` | List custom fields<br>Özel alanları listeler |
| `mb fields add` | Define a new field<br>Yeni alan tanımlar |
| `mb fields set` | Enter a field value<br>Alan değerini girer |
| `mb fields check` | Validate custom values<br>Özel alan değerlerini doğrular |
| `mb fields archive` | Retire a field with its history<br>Alanı geçmişiyle arşivler |
| `mb fields restore` | Restore an archived field<br>Arşivlenen alanı geri getirir |
| `mb settings` | Show effective preferences<br>Geçerli tercihleri gösterir |
| `mb settings project` | View shared project settings<br>Projenin ortak ayarlarını gösterir |
| `mb settings personal` | View personal settings<br>Kişisel ayarları gösterir |
| `mb settings explain` | Explain a setting’s source<br>Ayarın kaynağını açıklar |
| `mb settings history` | Trace preference changes<br>Ayar değişikliklerini listeler |
| `mb settings update` | Apply a requested preference<br>İstenen tercihi uygular |
| `mb settings reset` | Reset selected preferences<br>Seçilen tercihleri sıfırlar |
| `mb settings undo` | Revert a settings change<br>Ayar değişikliğini geri alır |
| `mb commercial` | Explain software licensing options<br>Yazılımın ticari lisans seçeneklerini açıklar |

</details>

<a id="handbook"></a>

## Shipyard handbook / Tersane rehberi

![81 activities · 18 vessel profiles · 14 registers / 81 faaliyet · 18 gemi profili · 14 kayıt](docs/assets/deck-plan.svg)

[Activity list / Faaliyet listesi](skills/mb-shipbuilding-project-skill/references/activities.md) · [Vessel profiles / Gemi profilleri](skills/mb-shipbuilding-project-skill/vessel-profiles/README.md) · [Registers / Takip dosyaları](templates/nb-tracker)

<details>
<summary><strong>Workflows and tools / İş akışları ve araçlar</strong></summary>

[Company templates / Şirket şablonları](docs/USER-GUIDE.md#company-templates) · `mb templates save`

[Sister ship setup / Kardeş gemi kurulumu](docs/USER-GUIDE.md#sister-ships) · `mb sister`

[Work breakdown structure / İş kırılım yapısı](docs/USER-GUIDE.md#wbs) · `mb wbs`

[Risk register / Risk kaydı](docs/USER-GUIDE.md#risks) · `mb risks`

[Block progress template / Blok ilerleme şablonu](templates/production/BLOCK-PROGRESS.md) · [Physical progress and earned value / Fiziksel ilerleme ve kazanılmış değer](docs/USER-GUIDE.md#progress) · `mb progress`

[Critical path and schedule / Kritik yol ve iş programı](docs/USER-GUIDE.md#schedule) · `mb cpm`

[Management dashboard / Yönetim raporu](docs/USER-GUIDE.md#dashboard) · `mb dashboard`

[Class and flag applicability / Klas ve bayrak uygulanabilirliği](docs/USER-GUIDE.md#rules) · `mb rules`

[Maker and logistics tracking / Üretici ve sevkiyat takibi](docs/USER-GUIDE.md#supply) · `mb supply`

[Contracts and claims / Sözleşme ve talepler](docs/USER-GUIDE.md#claims) · `mb claims`

[Weight and stability / Ağırlık ve stabilite](docs/USER-GUIDE.md#weight) · `mb weight`

[Tanks, blocks and spaces / Tank, blok ve mahal](docs/USER-GUIDE.md#spaces) · `mb spaces`

[System handover / Sistem teslimi](docs/USER-GUIDE.md#system-handover) · `mb handover`

[Pilot and validation / Pilot ve doğrulama](docs/VALIDATION.md) · `mb demo`

[Security / Güvenlik](SECURITY.md) · [Contributing / Katkı](CONTRIBUTING.md)

[Commercial scope / Ticari kapsam](docs/USER-GUIDE.md#commercial) · `mb commercial`

[Commercial review and worksheet / Ticari değerlendirme ve çalışma tablosu](COMMERCIAL.md)

`mb help` · [Command guide / Komut kılavuzu](docs/USER-GUIDE.md#commands)

[Offline selection form / Çevrimdışı seçim formu](templates/selection/MB-Choices.html) · Download and open in a browser. / İndirip tarayıcıda açın.

[Document control / Doküman yönetimi](docs/USER-GUIDE.md#document-control) · `mb docs organize` · `mb docs check`

[Master Document Register / Ana belge takip tablosu](templates/project-structure/Master-Document-Register.xlsx)

[Document review / Belge inceleme](docs/USER-GUIDE.md#document-review) · `mb docs compare` · “What changed in the specification?” / “Şartnamede ne değişti?”

</details>

<details>
<summary><strong>Project setup / Projeyi başlatma</strong></summary>

## Project setup / Projeyi başlatma

[Guided intake / Adım adım bilgi girişi](docs/USER-GUIDE.md#guided-intake) · [Turkish prompts / Türkçe istemler](docs/KULLANIM-KILAVUZU.md#adım-adım-bilgi-girişi)

[Blank Excel form / Boş Excel formu](templates/intake/MB-Form.xlsx) · [Worked example / Doldurulmuş örnek](templates/intake/MB-Ornek.xlsx)

[Master Newbuilding Activity List / Ana faaliyet listesi](skills/mb-shipbuilding-project-skill/references/activities.md) · `mb review activities` · “What comes next?” / “Sırada ne var?”

**“What blocks delivery?” / “Teslimi ne engelliyor?”** — `mb delivery` · [Pre-delivery review / Teslim öncesi inceleme](skills/mb-shipbuilding-project-skill/references/pre-delivery.md)

[Shipyard terminology / Tersane terminolojisi](skills/mb-shipbuilding-project-skill/references/terminology.md)

[Import and resume / Aktarım ve devam](docs/USER-GUIDE.md#import-and-resume) — “Compare my workbook and show only changes.” / “Excel dosyamı karşılaştır, yalnızca değişiklikleri göster.”

</details>

<details>
<summary><strong>Examples and roles / Örnekler ve görevler</strong></summary>

## Examples / Örnekler

- [Approvals / Onaylar](docs/USER-GUIDE.md#workflows-and-approvals) — “Who needs to sign off before tomorrow’s tank test?” / “Yarınki tank testinden önce kimin onayı gerekiyor?”
- [Optional approval matrix / İsteğe bağlı onay matrisi](templates/approvals/APPROVAL-MATRIX.md) · [20 workflows / 20 iş akışı](skills/mb-shipbuilding-project-skill/references/approvals.md)
- [Modules / Modüller](docs/USER-GUIDE.md#modules) — “Hide prices but flag delivery risks.” / “Fiyatları gizle, teslim risklerini bildir.”
- [Custom fields / Özel alanlar](docs/USER-GUIDE.md#custom-fields) — “Add a welder ID and preserve leading zeros.” / “Kaynakçı numarası ekle, baştaki sıfırları koru.”
- [Weekly plan / Haftalık plan](templates/weekly/HAFTALIK-PLAN.md) — “Six of ten circuits have been tested. What remains?” / “On devreden altısı test edildi. Ne kaldı?”
- [Milestones / Kilometre taşları](docs/USER-GUIDE.md#milestones) — “Check whether engine boarding triggers a payment.” / “Ana makinenin gemiye alınması bir ödeme koşulu mu?”
- [Settings / Ayarlar](docs/USER-GUIDE.md#settings) — “Use English for this report only.” / “Yalnızca bu raporu İngilizce hazırla.”

## P0-03 · Role / Görev

“I cover machinery and piping for the owner. Omit prices.” Say it in chat or enter it in Form!C7. Leave blank for general help.

“Armatör adına makine ve boru işlerini takip ediyorum. Fiyatları gösterme.” Bu cümleyi sohbete veya Form!C7 hücresine yazın. Profil boşsa genel yardım devam eder.

Your project duties guide the answer. A naval architect working as a class surveyor gets a survey-focused report.

Meslek tek başına görev belirlemez. “Gemi inşa mühendisiyim, bu projede klas sörveyörüyüm” dediğinizde rapor sörvey kapsamına odaklanır.

“I work on piping. What should I follow up on today?” / “Ben borucuyum. Bugün neyi takip edeyim?”

[Role examples / Görev örnekleri](skills/mb-shipbuilding-project-skill/references/roles.md) · Optional, no extra form / İsteğe bağlı, ek form yok.

</details>

<details>
<summary><strong>Installation and examples / Kurulum ve örnekler</strong></summary>

## Setup / Kurulum

Use the single attachment above in a chat. For an editor or CLI, open the extracted project and point it to the shared core. Copy templates/nb-tracker to your private workspace only if you want working files. [Platform instructions](docs/UNIVERSAL.md).

Sohbet için tek dosya yeterli. Editör veya terminalde proje kökünü açıp ortak talimatları gösterin. [Platform rehberi](docs/UNIVERSAL.md) farklı araçlara geçişi açıklar.

<a id="install-in-claude-code"></a>

### Claude Code shortcut / Claude Code kısayolu

Optional setup for the slash shortcut. Download the ZIP and extract it. On macOS, Linux or Git Bash run the block below once from the extracted root. It installs a personal skill and creates a separate example workspace. Change NB-001 to your hull ID. The two plain mkdir steps stop on existing directories to protect local files. For subsequent hulls copy only the template folder into a fresh project as nb-tracker/.

ZIP dosyasını açın. Aşağıdaki kurulum bloğunda NB-001 yerine tekne numaranızı yazın ve komutları depo kökünde macOS, Linux veya Git Bash ile bir kez çalıştırın. Mevcut beceri veya takip diziniyle karşılaşınca kopyalama durur. Sonraki gemiler için yalnızca şablon klasörünü yeni proje köküne nb-tracker adıyla kopyalayın.

```bash
# From the extracted repository root / Açılan depo kökünde
(
  set -eu
  dest="$HOME/.claude/skills/mb-shipbuilding-project-skill"
  mkdir -p "$HOME/.claude/skills"
  mkdir "$dest"
  cp -R skills/mb-shipbuilding-project-skill/. "$dest/"
  project="$HOME/ship-projects/NB-001"
  mkdir -p "$project"
  mkdir "$project/nb-tracker"
  cp templates/nb-tracker/*.md "$project/nb-tracker/"
)
```

After a successful copy, open Claude Code in `$HOME/ship-projects/NB-001`. Start a fresh session and look for the skill in the slash menu. For project-only installation, copy the skill directory into the target project's `.claude/skills/` instead of the personal location. On Windows you can copy both directories manually. For another AI editor, provide the full skill folder and use SKILL.md as project instructions and provide the working tracker. Use natural language if slash commands are unavailable.

Windows’ta elle kurulum için `skills/mb-shipbuilding-project-skill` klasörünü kullanıcı dizininizdeki `.claude/skills/` altına, `templates/nb-tracker` klasörünü gemi projesi köküne kopyalayın. Yalnızca projede kullanmak için beceriyi proje içindeki `.claude/skills/` altına koyun. Gemi projesinde yeni bir Claude Code oturumu açın ve eğik çizgi menüsünü kontrol edin. Diğer AI editörlerinde beceri klasörünün tamamını paylaşın, SKILL.md dosyasını proje talimatı olarak tanıtın ve çalışma kopyasına erişim verin.

### Commands / Komutlar ve örnek iş akışı

These are prompts for a single skill. The dates and IDs below are fictional. Replace them before use.

Aşağıdaki örnekler aynı beceriye verilen istemlerdir. Örnek tarihleri ve belge numaralarını kendi verilerinizle değiştirin. Yeni projede elle kopyalama yerine init kullanacaksanız şablonların tam yolunu belirtin.

```text
mb init from /absolute/path/to/templates/nb-tracker for hull NB-002
mb log TQ-0001 asks for DWG-0003 revision B. Source CL-17 item 4. Owner Design. Due 2026-08-10.
mb review as of 2026-08-11
mb weekly 2026-08-05 through 2026-08-11
mb delivery as of 2026-08-11
```

```text
mb init /tam/yol/templates/nb-tracker kaynağından NB-002 için takip dosyalarını oluştur.
mb log CL-17 madde 4 uyarınca DWG-0003 revizyon B için klas yorumunu aç. Sorumlu Tasarım. Termin 2026-08-10.
mb review 2026-08-11 itibarıyla gecikmeleri ve eksik kanıtları kontrol et.
mb weekly 2026-08-05 ile 2026-08-11 arası Türkçe rapor hazırla.
mb delivery 2026-08-11 itibarıyla teslim engellerini listele.
```

Use `mb init` in a new project as an alternative to copying the templates manually. Fill in 00 with the contract basis and authorized approvers. Enter approved milestone dates in 01. Log updates from dated evidence, then review the diff. In the example an open TQ on August 11 is one day overdue. A response alone cannot establish class acceptance.

Önce 00 dosyasına sözleşme dayanaklarını ve onay yetkilerini, 01 dosyasına onaylı tarihleri girin. [Kayıt tablosundan](#architecture--mimari) ilgili dosyayı seçin. Örnekte klas yorumu 11 Ağustos’ta hâlâ açıksa bir gün gecikmiştir. Yanıt gönderildiğinde klasın kabul belgesini bekleyin.

</details>

<details>
<summary><strong>14 registers / 14 takip dosyası</strong></summary>

### Architecture / Mimari

`skills/…/SKILL.md` → agent workflow / ajan iş akışı
`templates/nb-tracker/` → blank masters / boş şablonlar
`<project>/nb-tracker/` → one working copy per hull / her gemi için ayrı çalışma kopyası

| File · ID / Dosya · Kimlik | Register | Kayıt |
|---|---|---|
| [00 · RSK](templates/nb-tracker/00-project-charter.md) | Project charter and risks | Proje tanımı ve riskler |
| [01 · MS](templates/nb-tracker/01-milestones.md) | Milestones | Kilometre taşları |
| [02 · DWG](templates/nb-tracker/02-engineering-drawings-revisions.md) | Engineering and drawings | Mühendislik ve resimler |
| [03 · TQ](templates/nb-tracker/03-class-flag-comments-tq.md) | Class, flag and technical queries | Klas, bayrak ve teknik sorular |
| [04 · PO](templates/nb-tracker/04-procurement-makers.md) | Procurement and makers | Satın alma ve üreticiler |
| [05 · WLD](templates/nb-tracker/05-hull-welding-ndt.md) | Hull, welding and NDT | Tekne, kaynak ve tahribatsız muayene |
| [06 · SYS](templates/nb-tracker/06-piping-machinery-outfitting.md) | Piping, machinery and outfitting | Boru, makine ve donatım |
| [07 · COT](templates/nb-tracker/07-painting-corrosion-insulation.md) | Coating, corrosion and insulation | Boya, korozyon ve izolasyon |
| [08 · EL](templates/nb-tracker/08-electrical-nav-safety-accom.md) | Electrical, navigation, safety and accommodation | Elektrik, seyir, emniyet ve yaşam mahalleri |
| [09 · ITP](templates/nb-tracker/09-inspections-itp-log.md) | Inspection and test plan | Muayene ve test planı |
| [10 · TR](templates/nb-tracker/10-commissioning-trials-delivery.md) | Commissioning, trials and delivery | Devreye alma, tecrübeler ve teslim |
| [11 · NCR](templates/nb-tracker/11-ncr-punchlist.md) | Nonconformities and punch list | Uygunsuzluklar ve eksikler |
| [12 · VO](templates/nb-tracker/12-budget-vo.md) | Budget and variations | Bütçe ve değişiklikler |
| [13 · COR](templates/nb-tracker/13-correspondence-mom-warranty.md) | Correspondence, minutes and warranty | Yazışma, toplantı tutanakları ve garanti |

</details>

<details>
<summary><strong>Vessel profiles / Gemi profilleri</strong></summary>

## Vessel profiles / Gemi profilleri

[Vessel profiles / Gemi profilleri](skills/mb-shipbuilding-project-skill/vessel-profiles/README.md) · [Custom template / Özel şablon](skills/mb-shipbuilding-project-skill/vessel-profiles/18-custom.md)

Upgrade by replacing the installed skill folder with the complete new folder. Preserve your tracker. Confirm the hull in 00. Preview one or more profiles, then apply the full selection to save screening rows in 00 and update memory. Review the scope before logging actual work. All prompts start unverified.

Kurulu beceri klasörünü yeni klasörün tamamıyla güncelleyin. Mevcut takip dosyalarını koruyun. 00 içinde tekneyi doğrulayın. İlk profil ana tiptir. Önizleme dosya yazmaz. Uygulama seçimin tamamını 00 dosyasına kaydeder ve hafızayı günceller. Her aday TBD ile başlar. İlgili dayanak doğrulanmadan zorunluluk veya kabul sonucu çıkarmayın.

```text
mb profile preview 10 11
mb profile apply 10 11
mb profile custom X-research-barge
mb profile preview 15 X-research-barge
```

Edit the six checks in the private tracker’s profiles/X-research-barge.md before applying. Keep the table structure. Exact duplicates share a row. Verify equipment boundaries before linking evidence.

Özel profilin altı kontrolünü uygulamadan önce çalışma klasörünüzdeki profiles/X-research-barge.md içinde düzenleyin. Tablo yapısını koruyun. Aynı satırlar birleşir. Ortak kanıt kullanmadan önce ekipman ve test kapsamını kontrol edin.

Optional offline preview from the repository root / Depo kökünden isteğe bağlı çevrimdışı önizleme (Python 3.9+)

```sh
python3 skills/mb-shipbuilding-project-skill/preview.py 10 11
```

</details>

<a id="memory"></a>

<details>
<summary><strong>Project memory / Proje hafızası</strong></summary>

## Memory / Proje hafızası

[Templates / Şablonlar](skills/mb-shipbuilding-project-skill/templates/memory)

| File / Dosya | Purpose | İşlev |
|---|---|---|
| PROJECT_CONTEXT.md | Charter facts and references | Proje esasları ve kaynaklar |
| DECISION_LOG.md | Decisions and superseded approvals | Kararlar ve değişen onaylar |
| PROJECT_STATUS.md | Current priorities, owners and due dates | Öncelikler, sorumlular ve terminler |
| LESSONS_LEARNED.md | Outcomes and suggested improvements | Sonuçlar ve alınan dersler |
| SESSION_LOG.md | Changes and next steps | Değişiklikler ve sonraki adımlar |

**Upgrade from v1.0.0.** Back up your installed skill and replace it with the complete new skill folder, including templates. Keep your working registers. Confirm the hull in 00, then run checkpoint once. Start a new session in the same project and run resume. Check cited IDs against the registers. A missing memory folder should produce a read-only summary. A different hull header should stop the handover.

**v1.0.0 sürümünden geçiş.** Kurulu beceriyi yedekleyip şablonları içeren yeni beceri klasörüyle değiştirin. Çalışma kayıtlarınızı koruyun. 00 dosyasında tekne numarasını doğrulayıp checkpoint çalıştırın. Aynı projede yeni bir oturum açıp resume ile kayıt kimliklerini kontrol edin. Hafıza yoksa ajan kayıtları salt okunur özetler. Tekne numaraları uyuşmazsa devir durur.

```text
mb checkpoint
mb resume
mb resume Where did we leave off with main engine delivery and open class comments?
mb resume Ana makine teslimatı ve açık klas yorumlarında nerede kaldık?
```

With a confirmed hull, init and log save a handover after successful writes. Use checkpoint after manual edits. Closing the app does not trigger a save. Keep nb-tracker/memory/ private. In a separate project repository add /nb-tracker/memory/ to its own .gitignore before staging files.

Tekne doğrulandıktan sonra init ve log başarılı yazma işlemlerinin sonunda devir kaydı oluşturur. Elle düzenleme sonrası checkpoint kullanın. Uygulamayı kapatmak kaydı tetiklemez. Ayrı bir proje deposunda dosyaları Git’e eklemeden önce o deponun .gitignore dosyasına /nb-tracker/memory/ satırını ekleyin.

</details>

<details>
<summary><strong>Record controls and safety / Kayıt ve güvenlik</strong></summary>

### Controls / Kayıt ve güvenlik

Use YYYY-MM-DD, stable IDs and evidence references. Open, In progress, Blocked and Pending review are active. Closed and Cancelled retain history. Review, weekly and delivery are read-only. Human reviewers remain responsible for contractual, class, flag and safety decisions. Validate outputs against current approved documents. Keep live yard records outside this public repository. Ignore rules apply only within their Git scope and cannot protect already tracked files.

Tarihleri YYYY-MM-DD biçiminde girin. Kimlikleri koruyun. Bilinmeyen alanlarda TBD, uygulanmayan alanlarda N/A kullanın. Open açık, In progress devam ediyor, Blocked engellendi, Pending review inceleme bekliyor anlamındadır. Closed ve Cancelled kayıtlarının geçmişini saklayın. review, weekly ve delivery yalnızca okuma yapar.

Her güncellemeden sonra değişiklikleri inceleyin. Klas, bayrak, emniyet ve sözleşme kararlarını yetkili kişiler doğrulamalıdır. Gerçek proje kayıtlarını açık depodan ayrı tutun. .gitignore yalnızca bulunduğu Git kapsamını etkiler ve daha önce izlenen dosyaları gizlemez.

</details>

> [!IMPORTANT]
> Keep yard records private. Authorized reviewers must verify class, flag, safety and contractual decisions.<br>
> Tersane kayıtlarını gizli tutun. Klas, bayrak, emniyet ve sözleşme kararlarını yetkili kişiler doğrulamalıdır.

## Community Edition / Topluluk sürümü

**License change in v1.1.1** — AGPL-3.0-only for the combined release. Earlier MIT rights remain available. Commercial use is permitted. Review the terms before upgrading or distributing. For redistribution include the applicable notices and licenses.

**v1.1.1 lisans değişikliği** — Sürümün bütünü AGPL-3.0-only kapsamındadır. Önceki MIT hakları korunur. Ticari kullanım serbesttir. Güncellemeden veya dağıtımdan önce koşulları inceleyin. Dağıtımda ilgili bildirim ve lisansları ekleyin.

[Licensing and commercial inquiries / Lisans ve ticari talepler](LICENSING.md) · [Safety / Emniyet](DISCLAIMER.md) · [Contributions / Katkı](CONTRIBUTING.md) · [Brand / Marka](TRADEMARK.md)

[Release history / Sürüm geçmişi](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/releases) · [Roadmap / Yol haritası](ROADMAP.md)

## Contributing / Katkı

[Report a problem or idea / Sorun veya öneri bildir](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/issues/new/choose) · [Code of conduct / Davranış kuralları](CODE_OF_CONDUCT.md) · [Accessibility / Erişilebilirlik](ACCESSIBILITY.md) · [Private reporting / Özel bildirim](SECURITY.md)

Open a pull request with synthetic examples, keep all 14 templates blank and check the ID map against SKILL.md. Test in a disposable project with one overdue item and one missing reference.

Katkı talebinde kurgusal örnekler kullanın. 14 şablonu boş tutun ve kimlikleri SKILL.md ile karşılaştırın. Geçici bir projede gecikmiş bir kayıt ve eksik bir belge referansıyla kontrol yapın.

[GNU AGPL v3](LICENSE) · [MIT legacy notice / Önceki MIT bildirimi](notices/MIT-v1.1.0.txt)


---

[↑ Back to top / Başa dön](#top)　·　[Guide / Kılavuz](docs/USER-GUIDE.md)　·　[FAQ / SSS](docs/FAQ.md)　·　[Roadmap / Yol haritası](ROADMAP.md)
