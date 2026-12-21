# MB Shipbuilding Project Skill

[![v1.9.0](https://img.shields.io/badge/v1.9.0-REV--09-blue)](CHANGELOG.md)
[![AGPL-3.0-only](https://img.shields.io/badge/license-AGPL--3.0--only-126959)](LICENSE)
![Markdown](https://img.shields.io/badge/format-Markdown-164568)
![Registers](https://img.shields.io/badge/registers-14-126959)

[English](#english) · [Türkçe](#türkçe) · [SKILL.md](skills/mb-shipbuilding-project-skill/SKILL.md) · [Templates / Şablonlar](templates/nb-tracker)

[Ana faaliyet listesi / Master Newbuilding Activity List](skills/mb-shipbuilding-project-skill/references/activities.md) · `review activities` · “Sırada ne var?” / “What comes next?”

**“Teslimi ne engelliyor?” / “What blocks delivery?”** — `delivery` · [Teslim öncesi inceleme / Pre-delivery review](skills/mb-shipbuilding-project-skill/references/pre-delivery.md)

**[Revizyon planı / Roadmap](REV-PLAN.md)** · [Türkçe rapor dili ve örnek ekran](skills/mb-shipbuilding-project-skill/references/terminology.md)

## REV-09 · Projeye özel kilometre taşları / Project milestones

“Ana makinenin gemiye alınmasını faaliyet olarak izle. FAT, tersaneye teslim ve ilk çalıştırmayı kilometre taşı yap. Önce etkisini göster.”

“Keep engine boarding as an activity. Preview FAT, yard receipt and first start as milestones.” Use `milestones preview` before saving. Contract, payment and approved schedule links remain protected.

[01 · Şablon / Template](templates/nb-tracker/01-milestones.md) · [Türkçe örnekler](docs/KULLANIM-KILAVUZU.md#kilometre-taşları) · [English examples](docs/USER-GUIDE.md#milestones)

## REV-08 · Proje ayarları / Project settings

“Haftalık rapor neden İngilizce? Yalnızca bu raporu Türkçe hazırla.” `settings explain` ile kaynağı görün. Ortak proje ayarı değişmez.

“Why is the weekly report in English? Use Turkish for this report only.” Inspect the source without changing shared defaults.

[İsteğe bağlı şablon / Optional template](templates/settings/PROJECT-SETTINGS.md) · [Türkçe örnekler](docs/KULLANIM-KILAVUZU.md#ayarlar) · [English examples](docs/USER-GUIDE.md#settings)

## REV-07 · Haftalık plan / Weekly plan

[Boş planı indir / Blank weekly plan](templates/weekly/HAFTALIK-PLAN.md) · [Türkçe örnekler](docs/KULLANIM-KILAVUZU.md#haftalık-plan) · [English examples](docs/USER-GUIDE.md#weekly-plan)

“Bu hafta 10 boru devresinin basınç testini planla. Bugüne kadar 6 devre test edildi. Kalanı göster.” Günlük dosya açılmaz. Aynı haftalık plana elle veya sohbetten veri girilebilir. Kaydetme yetkisi yoksa taslak alınır.

“Plan 10 pipe circuit pressure tests this week. Six tested so far. Show the balance.” Edit one weekly plan directly or by chat. Without write access you get a draft. Daily summaries need no separate files.

## Universal · ChatGPT, Gemini, Claude and other AI assistants

**Türkçe** — [Tek dosyayı indir](https://raw.githubusercontent.com/mbaykus/mb-shipbuilding-project-skill/v1.9.0/MB-Universal.txt), sohbete ekle ve “Ekli MB rehberini kullan. Paylaştığım kayıtlara göre sırada ne var?” yaz. Yalnızca izinli proje bilgilerini paylaş.

**English** — Attach [MB-Universal.txt](MB-Universal.txt) and ask “Use the attached MB guide. Based on the records I provided, what comes next?” Share only authorized data.

[Platformlar ve sohbetler arası devir / Platform setup and handover](docs/UNIVERSAL.md) · [Ortak talimatlar / Shared core](skills/mb-shipbuilding-project-skill/SKILL.md)

## P0-03 · Role / Görev

“Armatör adına makine ve boru işlerini takip ediyorum. Fiyatları gösterme.” Bu cümleyi sohbete veya Form!C7 hücresine yazın. Profil boşsa genel yardım devam eder.

“I cover machinery and piping for the owner. Omit prices.” Say it in chat or enter it in Form!C7. Leave blank for general help.

Meslek tek başına görev belirlemez. “Gemi inşa mühendisiyim, bu projede klas sörveyörüyüm” dediğinizde rapor sörvey kapsamına odaklanır.

Your project duties guide the answer. A naval architect working as a class surveyor gets a survey-focused report.

“Ben borucuyum. Bugün neyi takip edeyim?” · “I'm a planner. What could affect the next milestone?”

[Role examples / Görev örnekleri](skills/mb-shipbuilding-project-skill/references/roles.md) · Optional, no extra form / İsteğe bağlı, ek form yok.

## Getting started / İlk adımlar

[Kullanım kılavuzu](docs/KULLANIM-KILAVUZU.md) · [P0–P3 adım adım giriş](docs/KULLANIM-KILAVUZU.md#adım-adım-bilgi-girişi) · [SSS](docs/SSS.md)

[User guide](docs/USER-GUIDE.md) · [P0–P3 guided intake](docs/USER-GUIDE.md#guided-intake) · [FAQ](docs/FAQ.md)

[Boş Excel formu / Blank form](templates/intake/MB-Form.xlsx) · [Doldurulmuş örnek / Worked example](templates/intake/MB-Ornek.xlsx)

## Community Edition

**License change in v1.1.1** — AGPL-3.0-only for the combined release. Earlier MIT rights remain available. Commercial use is permitted. Review the terms before upgrading or distributing. For redistribution include the applicable notices and licenses.

**v1.1.1 lisans değişikliği** — Sürümün bütünü AGPL-3.0-only kapsamındadır. Önceki MIT hakları korunur. Ticari kullanım serbesttir. Güncellemeden veya dağıtımdan önce koşulları inceleyin. Dağıtımda ilgili bildirim ve lisansları ekleyin.

[Licensing and commercial inquiries / Lisans ve ticari talepler](LICENSING.md) · [Safety / Emniyet](DISCLAIMER.md) · [Contributions / Katkı](CONTRIBUTING.md) · [Brand / Marka](TRADEMARK.md)

## Vessel profiles / Gemi profilleri

[18 profiles / 18 profil](skills/mb-shipbuilding-project-skill/vessel-profiles/README.md) · [Custom template / Özel şablon](skills/mb-shipbuilding-project-skill/vessel-profiles/18-custom.md)

Upgrade by replacing the installed skill folder with the complete new folder. Preserve your tracker. Confirm the hull in 00. Preview one or more profiles, then apply the full selection to save screening rows in 00 and update memory. Review the scope before logging actual work. All prompts start unverified.

Kurulu beceri klasörünü yeni klasörün tamamıyla güncelleyin. Mevcut takip dosyalarını koruyun. 00 içinde tekneyi doğrulayın. İlk profil ana tiptir. Önizleme dosya yazmaz. Uygulama seçimin tamamını 00 dosyasına kaydeder ve hafızayı günceller. Her aday TBD ile başlar. İlgili dayanak doğrulanmadan zorunluluk veya kabul sonucu çıkarmayın.

```text
profile preview 10 11
profile apply 10 11
profile custom X-research-barge
profile preview 15 X-research-barge
```

Edit the six checks in the private tracker’s profiles/X-research-barge.md before applying. Keep the table structure. Exact duplicates share a row. Verify equipment boundaries before linking evidence.

Özel profilin altı kontrolünü uygulamadan önce çalışma klasörünüzdeki profiles/X-research-barge.md içinde düzenleyin. Tablo yapısını koruyun. Aynı satırlar birleşir. Ortak kanıt kullanmadan önce ekipman ve test kapsamını kontrol edin.

Optional offline preview from the repository root / Depo kökünden isteğe bağlı çevrimdışı önizleme (Python 3.9+)

```sh
python3 skills/mb-shipbuilding-project-skill/preview.py 10 11
```

## Memory

**REV-09 · v1.9.0** · [Changes / Değişiklikler](CHANGELOG.md) · [Templates / Şablonlar](skills/mb-shipbuilding-project-skill/templates/memory)

| File | Purpose | İşlev |
|---|---|---|
| PROJECT_CONTEXT.md | Charter facts and references | Proje esasları ve kaynaklar |
| DECISION_LOG.md | Decisions and superseded approvals | Kararlar ve değişen onaylar |
| PROJECT_STATUS.md | Current priorities, owners and due dates | Öncelikler, sorumlular ve terminler |
| LESSONS_LEARNED.md | Outcomes and suggested improvements | Sonuçlar ve alınan dersler |
| SESSION_LOG.md | Changes and next steps | Değişiklikler ve sonraki adımlar |

**Upgrade from REV-00.** Back up your installed skill and replace it with the complete new skill folder, including templates. Keep your working registers. Confirm the hull in 00, then run checkpoint once. Start a new session in the same project and run resume. Check cited IDs against the registers. A missing memory folder should produce a read-only summary. A different hull header should stop the handover.

**REV-00’dan geçiş.** Kurulu beceriyi yedekleyip şablonları içeren yeni beceri klasörüyle değiştirin. Çalışma kayıtlarınızı koruyun. 00 dosyasında tekne numarasını doğrulayıp checkpoint çalıştırın. Aynı projede yeni bir oturum açıp resume ile kayıt kimliklerini kontrol edin. Hafıza yoksa ajan kayıtları salt okunur özetler. Tekne numaraları uyuşmazsa devir durur.

```text
checkpoint
resume
resume Ana makine teslimatı ve açık klas yorumlarında nerede kaldık?
```

With a confirmed hull, init and log save a handover after successful writes. Use checkpoint after manual edits. Closing the app does not trigger a save. Keep nb-tracker/memory/ private. In a separate project repository add /nb-tracker/memory/ to its own .gitignore before staging files.

Tekne doğrulandıktan sonra init ve log başarılı yazma işlemlerinin sonunda devir kaydı oluşturur. Elle düzenleme sonrası checkpoint kullanın. Uygulamayı kapatmak kaydı tetiklemez. Ayrı bir proje deposunda dosyaları Git’e eklemeden önce o deponun .gitignore dosyasına /nb-tracker/memory/ satırını ekleyin.

## English

Track a new vessel from contract review through warranty. A project manager can trace a late drawing to a purchase order, an inspection hold and the affected milestone. The project runs as Markdown instructions and registers with no required packages or background service.

### Start in any assistant

Use the single attachment above in a chat. For an editor or CLI, open the extracted project and point it to the shared core. Copy templates/nb-tracker to your private workspace only if you want working files. [Platform instructions](docs/UNIVERSAL.md).

### Install in Claude Code

Optional vendor-specific setup for the slash shortcut.

Download the ZIP and extract it. On macOS, Linux or Git Bash run the block below once from the extracted root. It installs a personal skill and creates a separate example workspace. Change NB-001 to your hull ID. The two plain mkdir steps stop on existing directories to protect local files. For subsequent hulls copy only the template folder into a fresh project as nb-tracker/.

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

### Commands

These are prompts for a single skill. The dates and IDs below are fictional. Replace them before use.

```text
init from /absolute/path/to/templates/nb-tracker for hull NB-002
log TQ-0001 asks for DWG-0003 revision B. Source CL-17 item 4. Owner Design. Due 2026-08-10.
review as of 2026-08-11
weekly 2026-08-05 through 2026-08-11
delivery as of 2026-08-11
```

Use init in a new project as an alternative to copying the templates manually. Fill in 00 with the contract basis and authorized approvers. Enter approved milestone dates in 01. Log updates from dated evidence, then review the diff. In the example an open TQ on August 11 is one day overdue. A response alone cannot establish class acceptance.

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

### Controls

Use YYYY-MM-DD, stable IDs and evidence references. Open, In progress, Blocked and Pending review are active. Closed and Cancelled retain history. Review, weekly and delivery are read-only. Human reviewers remain responsible for contractual, class, flag and safety decisions. Validate outputs against current approved documents. Keep live yard records outside this public repository. Ignore rules apply only within their Git scope and cannot protect already tracked files.

## Türkçe

Yeni inşa projesini sözleşmeden garanti sonuna kadar izleyin. Örneğin bir klas yorumunu ilgili resim revizyonuna, satın alma kalemine ve teslim tarihine bağlayabilirsiniz. Ajan, Markdown dosyalarını okur ve istenen kayıtları günceller. Ek paket veya arka plan servisi gerekmez.

### Kurulum

Sohbet için tek dosya yeterli. Editör veya terminalde proje kökünü açıp ortak talimatları gösterin. [Platform rehberi](docs/UNIVERSAL.md) farklı araçlara geçişi açıklar.

**İsteğe bağlı Claude Code kısayolu**

ZIP dosyasını açın. [Kurulum bloğunda](#install-in-claude-code) NB-001 yerine tekne numaranızı yazın ve komutları depo kökünde macOS, Linux veya Git Bash ile bir kez çalıştırın. Mevcut beceri veya takip diziniyle karşılaşınca kopyalama durur. Sonraki gemiler için yalnızca şablon klasörünü yeni proje köküne nb-tracker adıyla kopyalayın.

Windows’ta elle kurulum için `skills/mb-shipbuilding-project-skill` klasörünü kullanıcı dizininizdeki `.claude/skills/` altına, `templates/nb-tracker` klasörünü gemi projesi köküne kopyalayın. Yalnızca projede kullanmak için beceriyi proje içindeki `.claude/skills/` altına koyun. Gemi projesinde yeni bir Claude Code oturumu açın ve eğik çizgi menüsünü kontrol edin. Diğer AI editörlerinde beceri klasörünün tamamını paylaşın, SKILL.md dosyasını proje talimatı olarak tanıtın ve çalışma kopyasına erişim verin.

### Komutlar ve örnek iş akışı

Aşağıdaki örnekler aynı beceriye verilen istemlerdir. Örnek tarihleri ve belge numaralarını kendi verilerinizle değiştirin. Yeni projede elle kopyalama yerine init kullanacaksanız şablonların tam yolunu belirtin.

```text
init /tam/yol/templates/nb-tracker kaynağından NB-002 için takip dosyalarını oluştur.
log CL-17 madde 4 uyarınca DWG-0003 revizyon B için klas yorumunu aç. Sorumlu Tasarım. Termin 2026-08-10.
review 2026-08-11 itibarıyla gecikmeleri ve eksik kanıtları kontrol et.
weekly 2026-08-05 ile 2026-08-11 arası Türkçe rapor hazırla.
delivery 2026-08-11 itibarıyla teslim engellerini listele.
```

Önce 00 dosyasına sözleşme dayanaklarını ve onay yetkilerini, 01 dosyasına onaylı tarihleri girin. [Kayıt tablosundan](#architecture--mimari) ilgili dosyayı seçin. Örnekte klas yorumu 11 Ağustos’ta hâlâ açıksa bir gün gecikmiştir. Yanıt gönderildiğinde klasın kabul belgesini bekleyin.

### Kayıt ve güvenlik

Tarihleri YYYY-MM-DD biçiminde girin. Kimlikleri koruyun. Bilinmeyen alanlarda TBD, uygulanmayan alanlarda N/A kullanın. Open açık, In progress devam ediyor, Blocked engellendi, Pending review inceleme bekliyor anlamındadır. Closed ve Cancelled kayıtlarının geçmişini saklayın. review, weekly ve delivery yalnızca okuma yapar.

Her güncellemeden sonra değişiklikleri inceleyin. Klas, bayrak, emniyet ve sözleşme kararlarını yetkili kişiler doğrulamalıdır. Gerçek proje kayıtlarını açık depodan ayrı tutun. .gitignore yalnızca bulunduğu Git kapsamını etkiler ve daha önce izlenen dosyaları gizlemez.

## Contributing / Katkı

Open a pull request with synthetic examples, keep all 14 templates blank and check the ID map against SKILL.md. Test in a disposable project with one overdue item and one missing reference.

Katkı talebinde kurgusal örnekler kullanın. 14 şablonu boş tutun ve kimlikleri SKILL.md ile karşılaştırın. Geçici bir projede gecikmiş bir kayıt ve eksik bir belge referansıyla kontrol yapın.

[GNU AGPL v3](LICENSE) · [MIT legacy notice / Önceki MIT bildirimi](notices/MIT-v1.1.0.txt)
