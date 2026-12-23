# MB Shipbuilding Project Skill · Roadmap / Revizyon planı

**Current release** — REV-46.2 · v1.46.2

**Güncel sürüm** — REV-46.2 · v1.46.2

**Next proposal** — None scheduled

**Sıradaki öneri** — Planlanmış revizyon yok

**Decision** — REV-43–46.2 implemented. Review the combined release before publishing. Verification uses fictional data.

**Karar** — REV-43–46.2 uygulandı. Toplu sürümü yayımlamadan önce inceleyin. Doğrulamada kurgusal veri kullanılır.

[GitHub releases / GitHub sürümleri](https://github.com/mbaykus/mb-shipbuilding-project-skill/releases) · [Changelog / Değişiklik günlüğü](CHANGELOG.md) · [Report language / Rapor dili](skills/mb-shipbuilding-project-skill/references/terminology.md)

This roadmap covers software development. For a vessel schedule, see the master activity list. Summarize the current release, next proposal and pending decision first. Expand on request.

Bu plan yazılımın geliştirme sırasını gösterir. Bir teknenin iş programı için [ana faaliyet listesine](skills/mb-shipbuilding-project-skill/references/activities.md) bakın. “Revizyon planını göster” dendiğinde önce güncel sürümü, sıradaki işi ve bekleyen kararı özetleyin. Ayrıntıları istenirse açın.

## Package scope / Paket kapsamı

Audit follow-up / Denetim takibi

- REV-33 · Verified delivery packages / Doğrulanmış teslim paketleri · Delivered / Tamamlandı
- REV-34 · Hold points and decision evidence / Bekleme noktaları ve karar kanıtları · Delivered / Tamamlandı
- REV-35 · Production and trial verdicts / İmalat ve deney sonuçları · Delivered / Tamamlandı
- REV-36 · Register integrity and weekly coverage / Kayıt bütünlüğü ve haftalık kapsam · Delivered / Tamamlandı
- REV-37 · Planning, WBS and supply / Planlama, WBS ve tedarik · Delivered / Tamamlandı
- REV-38 · Claims and notices / Sözleşme ve bildirimler · Delivered / Tamamlandı
- REV-39 · Project privacy / Proje gizliliği · Delivered / Tamamlandı
- REV-40 · Usability and performance / Kullanım ve performans · Delivered / Tamamlandı
- REV-41 · Cross-platform pilot kit and offline checks / Ortamlar arası pilot paketi ve çevrimdışı kontroller · Delivered / Tamamlandı
- REV-42 · Release validation / Yayın doğrulaması · Delivered / Tamamlandı

Quality review · REV-28–32 / Kalite denetimi · REV-28–32

- REV-28 · Closure evidence / Kapatma kanıtları · Delivered / Tamamlandı
- REV-29 · Consistent reports / Tutarlı raporlar · Delivered / Tamamlandı
- REV-30 · Choices and navigation / Seçimler ve gezinme · Delivered / Tamamlandı
- REV-31 · Context and session continuity / Bağlam ve oturum sürekliliği · Delivered / Tamamlandı
- REV-32 · Regression and portability / Regresyon ve taşınabilirlik · Delivered / Tamamlandı

## Release history / Sürüm geçmişi

| Revision / Revizyon | Git tag / Git etiketi | Delivered scope / Teslim edilen kapsam |
|---|---|---|
| REV-00 | v1.0.0 | Initial release / 14 takip dosyası ve ortak talimatlar |
| REV-01 | v1.1.0 | Project memory and context / Proje hafızası ve oturum devri |
| REV-01A | v1.1.1 | Community Edition licensing / Lisanslama, katkı ve emniyet belgeleri |
| REV-02 | v1.2.0 | Vessel profiles / 17 gemi tipi ve özel profil |
| REV-02A | v1.2.1 | User guides and FAQs / İki dilde kullanım kılavuzu, SSS ve P0–P3 görüşmesi |
| REV-02B | v1.2.2 | Excel project intake / Excel başlangıç formu ve örnek tekne |
| REV-03 | v1.3.0 | Master Newbuilding Activity List / 81 faaliyet ve aşama incelemesi |
| REV-04 | v1.4.0 | Pre-delivery management / Son havuz ve teslim öncesi inceleme |
| REV-05 | v1.5.0 | Universal AI support / Tek dosyalık evrensel sürüm ve ajan girişleri |
| REV-06 | v1.6.0 | Role-aware assistance / Göreve göre yardım |
| REV-06A | v1.6.1 | Project responsibilities and professional background / Meslek, organizasyon, görev ve disiplin ayrımı |
| REV-06B | v1.6.2 | P0-03 personal context / P0-03 profil önceliği ve kapsam tercihleri |
| REV-06C | v1.6.3 | Revision roadmap and shipbuilding terminology / Kalıcı revizyon planı, Türkçe rapor dili ve profil önizlemesi |
| REV-07 | v1.7.0 | Weekly work plan and daily project assistant / [Haftalık plan](templates/weekly/HAFTALIK-PLAN.md), planlanan ve gerçekleşen iş takibi, dosyasız günlük özet ve vardiya devri |
| REV-08 | v1.8.0 | Project settings and user preferences / [Proje ayarları](templates/settings/PROJECT-SETTINGS.md), tercih kaynakları, kişisel görünüm, geçmiş ve geri alma |
| REV-09 | v1.9.0 | Project-specific milestones / [Projeye özel kilometre taşları](templates/nb-tracker/01-milestones.md), etki kontrolü, faaliyet bağlantıları ve geçmiş |
| REV-09A | v1.9.1 | English-first bilingual documentation / Önce İngilizce, ardından Türkçe belgeler |
| REV-10 | v1.10.0 | [Modules and custom fields / Modüller ve özel alanlar](docs/USER-GUIDE.md#modules) |
| REV-11 | v1.11.0 | [Workflows and approval matrix / İş akışları ve onay matrisi](docs/USER-GUIDE.md#workflows-and-approvals) |
| REV-12 | v1.12.0 | [Setup and Excel import / Kurulum ve Excel aktarımı](docs/USER-GUIDE.md#import-and-resume) |
| REV-12.1 | v1.12.1 | [Chat command prefix and help / Sohbet komutlarında ön ek ve yardım](docs/USER-GUIDE.md#commands) |
| REV-13 | v1.13.0 | [Project document review and cross-checking / Proje belgelerinin incelenmesi ve çapraz kontrolü](docs/USER-GUIDE.md#document-review) |
| REV-13.1 | v1.13.1 | [Master Document Register / Ana belge takip tablosu](docs/USER-GUIDE.md#mdr) |
| REV-13.2 | v1.13.2 | [Project folders and classification / Proje klasörleri ve sınıflandırma](docs/USER-GUIDE.md#document-folders) |
| REV-13.3 | v1.13.3 | [Register and duplicates / Belge takibi ve mükerrer dosyalar](docs/USER-GUIDE.md#document-duplicates) |
| REV-13.4 | v1.13.4 | [Document links and requirements / Belge ilişkileri ve gereklilikler](docs/USER-GUIDE.md#document-links) |
| REV-13.5 | v1.13.5 | [Revision impact and field drawings / Revizyon etkisi ve saha resimleri](docs/USER-GUIDE.md#drawing-revisions) |
| REV-13.6 | v1.13.6 | [Transmittals and owners / Gönderimler ve sorumlular](docs/USER-GUIDE.md#transmittals) |
| REV-13.7 | v1.13.7 | [Search and technical answers / Arama ve teknik yanıtlar](docs/USER-GUIDE.md#document-search) |
| REV-13.8 | v1.13.8 | [Field photos and video / Saha fotoğraf ve videoları](docs/USER-GUIDE.md#field-media) |
| REV-13.9 | v1.13.9 | [Delivery evidence and controlled copies / Teslim kanıtları ve kontrollü kopyalar](docs/USER-GUIDE.md#delivery-evidence) |
| REV-13.10 | v1.13.10 | [Access and archive integrity / Erişim ve arşiv bütünlüğü](docs/USER-GUIDE.md#archive-integrity) |
| REV-13.11 | v1.13.11 | [Universal interactive selections / Evrensel etkileşimli seçimler](docs/USER-GUIDE.md#universal-choices) |
| REV-14 | v1.14.0 | [Company templates / Şirket şablonları](docs/USER-GUIDE.md#company-templates) |
| REV-14.1 | v1.14.1 | [Sister ship setup / Kardeş gemi kurulumu](docs/USER-GUIDE.md#sister-ships) |
| REV-14.2 | v1.14.2 | [Design differences / Tasarım farkları](docs/USER-GUIDE.md#sister-compare) |
| REV-14.3 | v1.14.3 | [Historical durations / Geçmiş süreler](docs/USER-GUIDE.md#sister-schedule) |
| REV-14.4 | v1.14.4 | [Lessons and prevention / Dersler ve önleyici kontroller](docs/USER-GUIDE.md#lessons) |
| REV-14.5 | v1.14.5 | [Shared documents / Ortak belgeler](docs/USER-GUIDE.md#sister-documents) |
| REV-14.6 | v1.14.6 | [Personal preferences / Kişisel tercihler](docs/USER-GUIDE.md#personal-templates) |
| REV-14.7 | v1.14.7 | [Template history / Şablon geçmişi](docs/USER-GUIDE.md#template-history) |
| REV-15 | v1.15.0 | [Work breakdown structure / İş kırılım yapısı](docs/USER-GUIDE.md#wbs) |
| REV-15.1 | v1.15.1 | [Blocks, zones and spaces / Blok, bölge ve mahal](docs/USER-GUIDE.md#wbs-area) |
| REV-15.2 | v1.15.2 | [Systems and subsystems / Sistem ve alt sistem](docs/USER-GUIDE.md#wbs-system) |
| REV-15.3 | v1.15.3 | [Equipment tags / Ekipman kodları](docs/USER-GUIDE.md#wbs-tag) |
| REV-15.4 | v1.15.4 | [Work packages / İş paketleri](docs/USER-GUIDE.md#wbs-packages) |
| REV-15.5 | v1.15.5 | [Discipline interfaces / Disiplinler arası bağımlılıklar](docs/USER-GUIDE.md#wbs-interfaces) |
| REV-15.6 | v1.15.6 | [Yard code mapping / Tersane kod eşleştirmesi](docs/USER-GUIDE.md#wbs-map) |
| REV-15.7 | v1.15.7 | [Excel import / Excel aktarımı](docs/USER-GUIDE.md#wbs-import) |
| REV-16 | v1.16.0 | [Risk register / Risk kaydı](docs/USER-GUIDE.md#risks) |
| REV-16.1 | v1.16.1 | [Likelihood and impact / Olasılık ve etki](docs/USER-GUIDE.md#risks-score) |
| REV-16.2 | v1.16.2 | [Risk matrix / Risk matrisi](docs/USER-GUIDE.md#risks-matrix) |
| REV-16.3 | v1.16.3 | [Schedule exposure / Termin riski](docs/USER-GUIDE.md#risks-schedule) |
| REV-16.4 | v1.16.4 | [Supply exposure / Tedarik riski](docs/USER-GUIDE.md#risks-supply) |
| REV-16.5 | v1.16.5 | [Technical and class risks / Teknik riskler ve klas](docs/USER-GUIDE.md#risks-technical) |
| REV-16.6 | v1.16.6 | [Mitigation actions / Önleyici aksiyonlar](docs/USER-GUIDE.md#risks-actions) |
| REV-16.7 | v1.16.7 | [Weekly early warning / Haftalık erken uyarı](docs/USER-GUIDE.md#risks-weekly) |
| REV-17 | v1.17.0 | [Physical progress and earned value / Fiziksel ilerleme ve kazanılmış değer](docs/USER-GUIDE.md#progress) |
| REV-18 | v1.18.0 | [Critical path and schedule / Kritik yol ve iş programı](docs/USER-GUIDE.md#schedule) |
| REV-19 | v1.19.0 | [Management dashboard / Yönetim raporu](docs/USER-GUIDE.md#dashboard) |
| REV-20 | v1.20.0 | [Class and flag applicability / Klas ve bayrak uygulanabilirliği](docs/USER-GUIDE.md#rules) |
| REV-21 | v1.21.0 | [Maker and logistics tracking / Üretici ve sevkiyat takibi](docs/USER-GUIDE.md#supply) |
| REV-22 | v1.22.0 | [Contracts and claims / Sözleşme ve talepler](docs/USER-GUIDE.md#claims) |
| REV-23 | v1.23.0 | [Weight and stability / Ağırlık ve stabilite](docs/USER-GUIDE.md#weight) |
| REV-24 | v1.24.0 | [Tanks, blocks and spaces / Tank, blok ve mahal](docs/USER-GUIDE.md#spaces) |
| REV-25 | v1.25.0 | [System handover / Sistem teslimi](docs/USER-GUIDE.md#system-handover) |
| REV-26 | v1.26.0 | [Open source quality / Açık kaynak kalitesi](docs/USER-GUIDE.md#demo) |
| REV-27 | v1.27.0 | [Commercial scope / Ticari kapsam](docs/USER-GUIDE.md#commercial) |
| REV-28 | v1.28.0 | [Closure evidence / Kapatma kanıtları](docs/USER-GUIDE.md#qa28) |
| REV-29 | v1.29.0 | [Consistent reports / Tutarlı raporlar](docs/USER-GUIDE.md#qa29) |
| REV-30 | v1.30.0 | [Choices and navigation / Seçimler ve gezinme](docs/USER-GUIDE.md#qa30) |
| REV-31 | v1.31.0 | [Context and session continuity / Bağlam ve oturum sürekliliği](docs/USER-GUIDE.md#qa31) |
| REV-32 | v1.32.0 | [Regression and portability / Regresyon ve taşınabilirlik](docs/USER-GUIDE.md#qa32) |
| REV-32.1 | v1.32.1 | Browser test setup / Tarayıcı testi kurulumu |
| REV-33 | v1.33.0 | Verified delivery packages / Doğrulanmış teslim paketleri |
| REV-34 | v1.34.0 | Hold points and decision evidence / Bekleme noktaları ve karar kanıtları |
| REV-35 | v1.35.0 | Production and trial verdicts / İmalat ve deney sonuçları |
| REV-36 | v1.36.0 | Register integrity and weekly coverage / Kayıt bütünlüğü ve haftalık kapsam |
| REV-37 | v1.37.0 | Planning, WBS and supply / Planlama, WBS ve tedarik |
| REV-38 | v1.38.0 | Claims and notices / Sözleşme ve bildirimler |
| REV-39 | v1.39.0 | Project privacy / Proje gizliliği |
| REV-40 | v1.40.0 | Usability and performance / Kullanım ve performans |
| REV-41 | v1.41.0 | Cross-platform pilot kit and offline checks / Ortamlar arası pilot paketi ve çevrimdışı kontroller |
| REV-42 | v1.42.0 | Release validation / Yayın doğrulaması |
| REV-42.1 | v1.42.1 | Node.js 24 for GitHub Actions / GitHub Actions için Node.js 24 |
| REV-43 | v1.43.0 | Hull block production progress / Tekne blok imalat ilerlemesi |
| REV-43.1 | v1.43.1 | Block report validation and delay checks / Blok raporunda veri ve gecikme kontrolleri |
| REV-43.2 | v1.43.2 | Flag unusable baseline dates / Geçersiz baz plan tarihlerini işaretleme |
| REV-43.3 | v1.43.3 | Non-applicable block stages / Bloklarda uygulanmayan kademeler |
| REV-43.4 | v1.43.4 | Block report comparison / Blok raporu karşılaştırması |
| REV-44 | v1.44.0 | Order deadlines and risk bands / Sipariş tarihleri ve risk eşikleri |
| REV-45 | v1.45.0 | Source mapping and Excel preview / Kaynak eşleme ve Excel önizleme |
| REV-46 | v1.46.0 | Weekly owner draft / Haftalık armatör taslağı |
| REV-46.1 | v1.46.1 | Block scope, Excel preview, owner and order checks / Blok kapsamı, Excel önizlemesi, armatör ve sipariş kontrolleri |
| REV-46.2 | v1.46.2 | Partial progress, Excel review and community files / Kısmi ilerleme, Excel kontrolü ve topluluk dosyaları |

## Release checklist / Her revizyonda

1. Check this plan and Git tags first. Preserve numbering and implement only approved work.<br>Önce bu planı ve Git etiketlerini kontrol et. Önceki numaraları değiştirme. Yalnızca onaylanan kapsamı geliştir.
2. Move delivered work to history. Update the release, proposal and decision together. Keep deferred items.<br>Tamamlanan işi geçmişe taşı. Güncel sürüm, sıradaki öneri ve bekleyen kararı birlikte güncelle. Ertelenen işleri koru.
3. Align VERSION, CHANGELOG, README, core, guides, FAQs and examples. Change Excel only if necessary. Rebuild the universal file.<br>VERSION, CHANGELOG, README, ortak talimatlar, kılavuzlar, SSS ve örnekleri eşleştir. Yalnızca gerekirse Excel’i değiştir. Evrensel dosyayı yeniden üret.
4. Run tests. Save each revision as a separate commit, tag and full ZIP. Include earlier ZIPs and Git history in the cumulative archive. Verify GitHub publication.<br>Testleri çalıştır. Her revizyonu ayrı commit, etiket ve tam ZIP ile kaydet. Birleşik arşive önceki ZIP’leri ve Git geçmişini ekle. GitHub yayımını doğrula.
5. Report the outcome and one next proposal. Obtain separate approval. Omit the roadmap from daily project responses unless requested.<br>Kullanıcıya sonucu ve sıradaki tek öneriyi bildir. Kapsam onayını ayrı al. Günlük proje sorularında bu planı kendiliğinden gösterme.

Write GitHub descriptions and release notes in English first, then Turkish.

GitHub açıklamalarını ve sürüm notlarını önce İngilizce, ardından Türkçe yazın.

For every future revision apply [shared decision rules](skills/mb-shipbuilding-project-skill/references/choices.md) and verify both clear natural-language input and unresolved choices.

Gelecek tüm revizyonlarda [ortak seçim kurallarını](skills/mb-shipbuilding-project-skill/references/choices.md) uygulayın. Açık doğal dil yanıtlarını ve eksik kararları ayrı sınayın.
