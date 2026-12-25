# MB Shipbuilding Project Skill · Roadmap / Yol haritası

**Current release** — v1.47.1

**Güncel sürüm** — v1.47.1

**Next proposal** — None scheduled

**Sıradaki öneri** — Planlanmış sürüm yok

**Decision** — Check GitHub Releases for publication status. Get approval before publishing.

**Karar** — Yayın durumunu GitHub Releases üzerinden doğrulayın. Yayımdan önce onay alın.

[GitHub releases / GitHub sürümleri](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/releases) · [Changelog / Değişiklik günlüğü](CHANGELOG.md) · [Report language / Rapor dili](skills/mb-shipbuilding-project-skill/references/terminology.md)

This roadmap covers software development. For a vessel schedule, see the master activity list. Summarize the current release, next proposal and pending decision first. Expand on request.

Bu plan yazılımın geliştirme sırasını gösterir. Bir teknenin iş programı için [ana faaliyet listesine](skills/mb-shipbuilding-project-skill/references/activities.md) bakın. “Yol haritasını göster” dendiğinde önce güncel sürümü, sıradaki işi ve bekleyen kararı özetleyin. Ayrıntıları istenirse açın.

## Versioning / Sürüm numaraları

Use [Semantic Versioning](https://semver.org/) for software. VERSION stores MAJOR.MINOR.PATCH. Display the full number with a leading `v` in tags, release titles and guides. Increment PATCH for compatible fixes, MINOR for compatible features and MAJOR for breaking changes. Keep shipyard drawing and schedule revisions exactly as recorded.

Yazılımda [anlamsal sürümleme](https://semver.org/) kullanın. VERSION dosyasında üç sayıyı noktayla ayırın. Etiket, yayın başlığı ve kılavuzlarda tam numaranın başına `v` ekleyin. Uyumlu düzeltmelerde son sayıyı, uyumlu yeni özelliklerde orta sayıyı, geriye dönük uyumluluğu bozan değişikliklerde ilk sayıyı artırın. Tersane çizimleri ve iş programlarındaki revizyonları kayıtlı haliyle koruyun.

## Release history / Sürüm geçmişi

| Version / Sürüm | Delivered scope / Teslim edilen kapsam |
|---|---|
| v1.0.0 | Initial release / 14 takip dosyası ve ortak talimatlar |
| v1.1.0 | Project memory and context / Proje hafızası ve oturum devri |
| v1.1.1 | Community Edition licensing / Lisanslama, katkı ve emniyet belgeleri |
| v1.2.0 | Vessel profiles / 17 gemi tipi ve özel profil |
| v1.2.1 | User guides and FAQs / İki dilde kullanım kılavuzu, SSS ve P0–P3 görüşmesi |
| v1.2.2 | Excel project intake / Excel başlangıç formu ve örnek tekne |
| v1.3.0 | Master Newbuilding Activity List / 81 faaliyet ve aşama incelemesi |
| v1.4.0 | Pre-delivery management / Son havuz ve teslim öncesi inceleme |
| v1.5.0 | Universal AI support / Tek dosyalık evrensel sürüm ve ajan girişleri |
| v1.6.0 | Role-aware assistance / Göreve göre yardım |
| v1.6.1 | Project responsibilities and professional background / Meslek, organizasyon, görev ve disiplin ayrımı |
| v1.6.2 | P0-03 personal context / P0-03 profil önceliği ve kapsam tercihleri |
| v1.6.3 | Software roadmap and shipbuilding terminology / Kalıcı yol haritası, Türkçe rapor dili ve profil önizlemesi |
| v1.7.0 | Weekly work plan and daily project assistant / [Haftalık plan](templates/weekly/HAFTALIK-PLAN.md), planlanan ve gerçekleşen iş takibi, dosyasız günlük özet ve vardiya devri |
| v1.8.0 | Project settings and user preferences / [Proje ayarları](templates/settings/PROJECT-SETTINGS.md), tercih kaynakları, kişisel görünüm, geçmiş ve geri alma |
| v1.9.0 | Project-specific milestones / [Projeye özel kilometre taşları](templates/nb-tracker/01-milestones.md), etki kontrolü, faaliyet bağlantıları ve geçmiş |
| v1.9.1 | English-first bilingual documentation / Önce İngilizce, ardından Türkçe belgeler |
| v1.10.0 | [Modules and custom fields / Modüller ve özel alanlar](docs/USER-GUIDE.md#modules) |
| v1.11.0 | [Workflows and approval matrix / İş akışları ve onay matrisi](docs/USER-GUIDE.md#workflows-and-approvals) |
| v1.12.0 | [Setup and Excel import / Kurulum ve Excel aktarımı](docs/USER-GUIDE.md#import-and-resume) |
| v1.12.1 | [Chat command prefix and help / Sohbet komutlarında ön ek ve yardım](docs/USER-GUIDE.md#commands) |
| v1.13.0 | [Project document review and cross-checking / Proje belgelerinin incelenmesi ve çapraz kontrolü](docs/USER-GUIDE.md#document-review) |
| v1.13.1 | [Master Document Register / Ana belge takip tablosu](docs/USER-GUIDE.md#mdr) |
| v1.13.2 | [Project folders and classification / Proje klasörleri ve sınıflandırma](docs/USER-GUIDE.md#document-folders) |
| v1.13.3 | [Register and duplicates / Belge takibi ve mükerrer dosyalar](docs/USER-GUIDE.md#document-duplicates) |
| v1.13.4 | [Document links and requirements / Belge ilişkileri ve gereklilikler](docs/USER-GUIDE.md#document-links) |
| v1.13.5 | [Revision impact and field drawings / Revizyon etkisi ve saha resimleri](docs/USER-GUIDE.md#drawing-revisions) |
| v1.13.6 | [Transmittals and owners / Gönderimler ve sorumlular](docs/USER-GUIDE.md#transmittals) |
| v1.13.7 | [Search and technical answers / Arama ve teknik yanıtlar](docs/USER-GUIDE.md#document-search) |
| v1.13.8 | [Field photos and video / Saha fotoğraf ve videoları](docs/USER-GUIDE.md#field-media) |
| v1.13.9 | [Delivery evidence and controlled copies / Teslim kanıtları ve kontrollü kopyalar](docs/USER-GUIDE.md#delivery-evidence) |
| v1.13.10 | [Access and archive integrity / Erişim ve arşiv bütünlüğü](docs/USER-GUIDE.md#archive-integrity) |
| v1.13.11 | [Universal interactive selections / Evrensel etkileşimli seçimler](docs/USER-GUIDE.md#universal-choices) |
| v1.14.0 | [Company templates / Şirket şablonları](docs/USER-GUIDE.md#company-templates) |
| v1.14.1 | [Sister ship setup / Kardeş gemi kurulumu](docs/USER-GUIDE.md#sister-ships) |
| v1.14.2 | [Design differences / Tasarım farkları](docs/USER-GUIDE.md#sister-compare) |
| v1.14.3 | [Historical durations / Geçmiş süreler](docs/USER-GUIDE.md#sister-schedule) |
| v1.14.4 | [Lessons and prevention / Dersler ve önleyici kontroller](docs/USER-GUIDE.md#lessons) |
| v1.14.5 | [Shared documents / Ortak belgeler](docs/USER-GUIDE.md#sister-documents) |
| v1.14.6 | [Personal preferences / Kişisel tercihler](docs/USER-GUIDE.md#personal-templates) |
| v1.14.7 | [Template history / Şablon geçmişi](docs/USER-GUIDE.md#template-history) |
| v1.15.0 | [Work breakdown structure / İş kırılım yapısı](docs/USER-GUIDE.md#wbs) |
| v1.15.1 | [Blocks, zones and spaces / Blok, bölge ve mahal](docs/USER-GUIDE.md#wbs-area) |
| v1.15.2 | [Systems and subsystems / Sistem ve alt sistem](docs/USER-GUIDE.md#wbs-system) |
| v1.15.3 | [Equipment tags / Ekipman kodları](docs/USER-GUIDE.md#wbs-tag) |
| v1.15.4 | [Work packages / İş paketleri](docs/USER-GUIDE.md#wbs-packages) |
| v1.15.5 | [Discipline interfaces / Disiplinler arası bağımlılıklar](docs/USER-GUIDE.md#wbs-interfaces) |
| v1.15.6 | [Yard code mapping / Tersane kod eşleştirmesi](docs/USER-GUIDE.md#wbs-map) |
| v1.15.7 | [Excel import / Excel aktarımı](docs/USER-GUIDE.md#wbs-import) |
| v1.16.0 | [Risk register / Risk kaydı](docs/USER-GUIDE.md#risks) |
| v1.16.1 | [Likelihood and impact / Olasılık ve etki](docs/USER-GUIDE.md#risks-score) |
| v1.16.2 | [Risk matrix / Risk matrisi](docs/USER-GUIDE.md#risks-matrix) |
| v1.16.3 | [Schedule exposure / Termin riski](docs/USER-GUIDE.md#risks-schedule) |
| v1.16.4 | [Supply exposure / Tedarik riski](docs/USER-GUIDE.md#risks-supply) |
| v1.16.5 | [Technical and class risks / Teknik riskler ve klas](docs/USER-GUIDE.md#risks-technical) |
| v1.16.6 | [Mitigation actions / Önleyici aksiyonlar](docs/USER-GUIDE.md#risks-actions) |
| v1.16.7 | [Weekly early warning / Haftalık erken uyarı](docs/USER-GUIDE.md#risks-weekly) |
| v1.17.0 | [Physical progress and earned value / Fiziksel ilerleme ve kazanılmış değer](docs/USER-GUIDE.md#progress) |
| v1.18.0 | [Critical path and schedule / Kritik yol ve iş programı](docs/USER-GUIDE.md#schedule) |
| v1.19.0 | [Management dashboard / Yönetim raporu](docs/USER-GUIDE.md#dashboard) |
| v1.20.0 | [Class and flag applicability / Klas ve bayrak uygulanabilirliği](docs/USER-GUIDE.md#rules) |
| v1.21.0 | [Maker and logistics tracking / Üretici ve sevkiyat takibi](docs/USER-GUIDE.md#supply) |
| v1.22.0 | [Contracts and claims / Sözleşme ve talepler](docs/USER-GUIDE.md#claims) |
| v1.23.0 | [Weight and stability / Ağırlık ve stabilite](docs/USER-GUIDE.md#weight) |
| v1.24.0 | [Tanks, blocks and spaces / Tank, blok ve mahal](docs/USER-GUIDE.md#spaces) |
| v1.25.0 | [System handover / Sistem teslimi](docs/USER-GUIDE.md#system-handover) |
| v1.26.0 | [Open source quality / Açık kaynak kalitesi](docs/USER-GUIDE.md#demo) |
| v1.27.0 | [Commercial scope / Ticari kapsam](docs/USER-GUIDE.md#commercial) |
| v1.28.0 | [Closure evidence / Kapatma kanıtları](docs/USER-GUIDE.md#qa28) |
| v1.29.0 | [Consistent reports / Tutarlı raporlar](docs/USER-GUIDE.md#qa29) |
| v1.30.0 | [Choices and navigation / Seçimler ve gezinme](docs/USER-GUIDE.md#qa30) |
| v1.31.0 | [Context and session continuity / Bağlam ve oturum sürekliliği](docs/USER-GUIDE.md#qa31) |
| v1.32.0 | [Regression and portability / Regresyon ve taşınabilirlik](docs/USER-GUIDE.md#qa32) |
| v1.32.1 | Browser test setup / Tarayıcı testi kurulumu |
| v1.33.0 | Verified delivery packages / Doğrulanmış teslim paketleri |
| v1.34.0 | Hold points and decision evidence / Bekleme noktaları ve karar kanıtları |
| v1.35.0 | Production and trial verdicts / İmalat ve deney sonuçları |
| v1.36.0 | Register integrity and weekly coverage / Kayıt bütünlüğü ve haftalık kapsam |
| v1.37.0 | Planning, WBS and supply / Planlama, WBS ve tedarik |
| v1.38.0 | Claims and notices / Sözleşme ve bildirimler |
| v1.39.0 | Project privacy / Proje gizliliği |
| v1.40.0 | Usability and performance / Kullanım ve performans |
| v1.41.0 | Cross-platform pilot kit and offline checks / Ortamlar arası pilot paketi ve çevrimdışı kontroller |
| v1.42.0 | Release validation / Yayın doğrulaması |
| v1.42.1 | Node.js 24 for GitHub Actions / GitHub Actions için Node.js 24 |
| v1.43.0 | Hull block production progress / Tekne blok imalat ilerlemesi |
| v1.43.1 | Block report validation and delay checks / Blok raporunda veri ve gecikme kontrolleri |
| v1.43.2 | Flag unusable baseline dates / Geçersiz baz plan tarihlerini işaretleme |
| v1.43.3 | Non-applicable block stages / Bloklarda uygulanmayan kademeler |
| v1.43.4 | Block report comparison / Blok raporu karşılaştırması |
| v1.44.0 | Order deadlines and risk bands / Sipariş tarihleri ve risk eşikleri |
| v1.45.0 | Source mapping and Excel preview / Kaynak eşleme ve Excel önizleme |
| v1.46.0 | Weekly owner draft / Haftalık armatör taslağı |
| v1.46.1 | Block scope, Excel preview, owner and order checks / Blok kapsamı, Excel önizlemesi, armatör ve sipariş kontrolleri |
| v1.46.2 | Partial progress, Excel review and community files / Kısmi ilerleme, Excel kontrolü ve topluluk dosyaları |
| v1.46.3 | Versioning and documentation / Sürüm yönetimi ve belgeler |
| v1.46.4 | Excel dates and validation / Excel tarihleri ve doğrulama |
| v1.46.5 | Distribution checks / Dağıtım kontrolleri |
| v1.46.6 | Report regression checks / Rapor karşılaştırma testleri |
| v1.47.0 | Focused skill and AI pilot / Sade çekirdek ve yapay zekâ pilotu |
| v1.47.1 | Consistent Excel checks and short chats / Tutarlı Excel kontrolleri ve kısa sohbetler |

## Release checklist / Her sürümde

1. Check this plan and Git tags first. Preserve numbering and implement only approved work.<br>Önce bu planı ve Git etiketlerini kontrol et. Önceki numaraları değiştirme. Yalnızca onaylanan kapsamı geliştir.
2. Move delivered work to history. Update the release, proposal and decision together. Keep deferred items.<br>Tamamlanan işi geçmişe taşı. Güncel sürüm, sıradaki öneri ve bekleyen kararı birlikte güncelle. Ertelenen işleri koru.
3. Align VERSION, CHANGELOG, README, core, guides, FAQs and examples. Change Excel only if necessary. Rebuild the universal file.<br>VERSION, CHANGELOG, README, ortak talimatlar, kılavuzlar, SSS ve örnekleri eşleştir. Yalnızca gerekirse Excel’i değiştir. Evrensel dosyayı yeniden üret.
4. Run tests. Save each version as a separate commit, tag and full ZIP. Include earlier ZIPs and Git history in the cumulative archive. Verify GitHub publication.<br>Testleri çalıştır. Her sürümü ayrı commit, etiket ve tam ZIP ile kaydet. Birleşik arşive önceki ZIP’leri ve Git geçmişini ekle. GitHub yayımını doğrula.
5. Report the outcome and one next proposal. Obtain separate approval. Omit the roadmap from daily project responses unless requested.<br>Kullanıcıya sonucu ve sıradaki tek öneriyi bildir. Kapsam onayını ayrı al. Günlük proje sorularında bu planı kendiliğinden gösterme.

Write GitHub descriptions and release notes in English first, then Turkish.

GitHub açıklamalarını ve sürüm notlarını önce İngilizce, ardından Türkçe yazın.

For every future release apply [shared decision rules](skills/mb-shipbuilding-project-skill/references/choices.md) and verify both clear natural-language input and unresolved choices.

Gelecek tüm sürümlerde [ortak seçim kurallarını](skills/mb-shipbuilding-project-skill/references/choices.md) uygulayın. Açık doğal dil yanıtlarını ve eksik kararları ayrı sınayın.
