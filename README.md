# MB Shipbuilding Project Skill

[![License MIT](https://img.shields.io/badge/license-MIT-126959)](LICENSE)
![Markdown](https://img.shields.io/badge/format-Markdown-164568)
![Registers](https://img.shields.io/badge/registers-14-126959)

[English](#english) · [Türkçe](#türkçe) · [SKILL.md](skills/mb-shipbuilding-project-skill/SKILL.md) · [Templates / Şablonlar](templates/nb-tracker)

## English

Track a new vessel from contract review through warranty. A project manager can trace a late drawing to a purchase order, an inspection hold and the affected milestone. The project runs as Markdown instructions and registers with no package dependencies or background service.

### Install in Claude Code

Download the ZIP and extract it. On macOS, Linux or Git Bash run the block below once from the extracted root. It installs a personal skill and creates a separate example workspace. Change NB-001 to your hull ID. The two plain mkdir steps stop on existing directories to protect local files. For subsequent hulls copy only the template folder into a fresh project as nb-tracker/.

```bash
# From the extracted repository root / Açılan depo kökünde
(
  set -eu
  dest="$HOME/.claude/skills/mb-shipbuilding-project-skill"
  mkdir -p "$HOME/.claude/skills"
  mkdir "$dest"
  cp skills/mb-shipbuilding-project-skill/SKILL.md "$dest/"
  project="$HOME/ship-projects/NB-001"
  mkdir -p "$project"
  mkdir "$project/nb-tracker"
  cp templates/nb-tracker/*.md "$project/nb-tracker/"
)
```

After a successful copy, open Claude Code in `$HOME/ship-projects/NB-001`. Start a fresh session and look for the skill in the slash menu. For project-only installation, copy the skill directory into the target project's `.claude/skills/` instead of the personal location. On Windows you can copy both directories manually. For another AI editor, attach SKILL.md as project instructions and provide the working tracker. Use natural language if slash commands are unavailable.

### Commands

These are prompts for a single skill. The dates and IDs below are fictional. Replace them before use.

```text
/mb-shipbuilding-project-skill init from /absolute/path/to/templates/nb-tracker for hull NB-002
/mb-shipbuilding-project-skill log TQ-0001 asks for DWG-0003 revision B. Source CL-17 item 4. Owner Design. Due 2026-08-10.
/mb-shipbuilding-project-skill review as of 2026-08-11
/mb-shipbuilding-project-skill weekly 2026-08-05 through 2026-08-11
/mb-shipbuilding-project-skill delivery as of 2026-08-11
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

ZIP dosyasını açın. [Kurulum bloğunda](#install-in-claude-code) NB-001 yerine tekne numaranızı yazın ve komutları depo kökünde macOS, Linux veya Git Bash ile bir kez çalıştırın. Mevcut beceri veya takip diziniyle karşılaşınca kopyalama durur. Sonraki gemiler için yalnızca şablon klasörünü yeni proje köküne nb-tracker adıyla kopyalayın.

Windows’ta elle kurulum için `skills/mb-shipbuilding-project-skill` klasörünü kullanıcı dizininizdeki `.claude/skills/` altına, `templates/nb-tracker` klasörünü gemi projesi köküne kopyalayın. Yalnızca projede kullanmak için beceriyi proje içindeki `.claude/skills/` altına koyun. Gemi projesinde yeni bir Claude Code oturumu açın ve eğik çizgi menüsünü kontrol edin. Diğer AI editörlerinde SKILL.md dosyasını proje talimatı olarak tanıtın ve çalışma kopyasına erişim verin.

### Komutlar ve örnek iş akışı

Aşağıdaki örnekler aynı beceriye verilen istemlerdir. Örnek tarihleri ve belge numaralarını kendi verilerinizle değiştirin. Yeni projede elle kopyalama yerine init kullanacaksanız şablonların tam yolunu belirtin.

```text
/mb-shipbuilding-project-skill init /tam/yol/templates/nb-tracker kaynağından NB-002 için takip dosyalarını oluştur.
/mb-shipbuilding-project-skill log CL-17 madde 4 uyarınca DWG-0003 revizyon B için klas yorumunu aç. Sorumlu Tasarım. Termin 2026-08-10.
/mb-shipbuilding-project-skill review 2026-08-11 itibarıyla gecikmeleri ve eksik kanıtları kontrol et.
/mb-shipbuilding-project-skill weekly 2026-08-05 ile 2026-08-11 arası Türkçe rapor hazırla.
/mb-shipbuilding-project-skill delivery 2026-08-11 itibarıyla teslim engellerini listele.
```

Önce 00 dosyasına sözleşme dayanaklarını ve onay yetkilerini, 01 dosyasına onaylı tarihleri girin. [Kayıt tablosundan](#architecture--mimari) ilgili dosyayı seçin. Örnekte klas yorumu 11 Ağustos’ta hâlâ açıksa bir gün gecikmiştir. Yanıt gönderildiğinde klasın kabul belgesini bekleyin.

### Kayıt ve güvenlik

Tarihleri YYYY-MM-DD biçiminde girin. Kimlikleri koruyun. Bilinmeyen alanlarda TBD, uygulanmayan alanlarda N/A kullanın. Open açık, In progress devam ediyor, Blocked engellendi, Pending review inceleme bekliyor anlamındadır. Closed ve Cancelled kayıtlarının geçmişini saklayın. review, weekly ve delivery yalnızca okuma yapar.

Her güncellemeden sonra değişiklikleri inceleyin. Klas, bayrak, emniyet ve sözleşme kararlarını yetkili kişiler doğrulamalıdır. Gerçek proje kayıtlarını açık depodan ayrı tutun. .gitignore yalnızca bulunduğu Git kapsamını etkiler ve daha önce izlenen dosyaları gizlemez.

## Contributing / Katkı

Open a pull request with synthetic examples, keep all 14 templates blank and check the ID map against SKILL.md. Test in a disposable project with one overdue item and one missing reference.

Katkı talebinde kurgusal örnekler kullanın. 14 şablonu boş tutun ve kimlikleri SKILL.md ile karşılaştırın. Geçici bir projede gecikmiş bir kayıt ve eksik bir belge referansıyla kontrol yapın.

[MIT License / MIT Lisansı](LICENSE)
