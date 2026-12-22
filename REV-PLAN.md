# MB Shipbuilding Project Skill · Roadmap / Revizyon planı

**Current release** — REV-16.7 · v1.16.7

**Güncel sürüm** — REV-16.7 · v1.16.7

**Next proposal** — REV-17 · v1.17.0 · Progress and earned value

**Sıradaki öneri** — REV-17 · v1.17.0 · İlerleme ve kazanılmış değer

**Decision** — REV-17 awaits scope approval.

**Karar** — REV-17 için kapsam onayı bekleniyor.

[GitHub releases / GitHub sürümleri](https://github.com/mbaykus/mb-shipbuilding-project-skill/releases) · [Changelog / Değişiklik günlüğü](CHANGELOG.md) · [Report language / Rapor dili](skills/mb-shipbuilding-project-skill/references/terminology.md)

This roadmap covers software development. For a vessel schedule, see the master activity list. Summarize the current release, next proposal and pending decision first. Expand on request.

Bu plan yazılımın geliştirme sırasını gösterir. Bir teknenin iş programı için [ana faaliyet listesine](skills/mb-shipbuilding-project-skill/references/activities.md) bakın. “Revizyon planını göster” dendiğinde önce güncel sürümü, sıradaki işi ve bekleyen kararı özetleyin. Ayrıntıları istenirse açın.

## Package scope / Paket kapsamı

Approved through REV-16.7 in this order: template reuse, work packages and risk management. REV-17 remains a proposal for progress, SPI, CPI and forecasts using approved weights, budgets and actuals.

REV-16.7 dahil şablon kullanımı, iş paketleri ve risk yönetimi onaylandı. REV-17 önerisi onaylı ağırlıklar, bütçe ve gerçekleşmeler üzerinden ilerleme, SPI, CPI ve tahminleri kapsar.

## Next steps / Sonraki işler

The order from REV-18 onward is provisional. Approval fixes the scope and numbering. Listing work authorizes no development, budget or deadline.

REV-18 ve sonrası için sıra öneridir. Numaralar kapsam onaylanınca kesinleşir. Tarih ve bütçe taahhüdü yoktur. Bir işin buraya yazılması geliştirme izni vermez.

| Candidate revision / Aday revizyon | Scope / Kapsam | Expected outcome / Tamamlandığında kullanıcı ne yapabilir? |
|---|---|---|
| REV-18 | Critical path and schedule / Kritik yol ve iş programı | Calculate critical path, float and delay impact where logic, durations and calendars permit. / Bağımlılıklar, süreler ve takvim yeterliyse kritik yolu, bollukları ve gecikme etkisini hesaplar. |

## Future proposals / Daha sonraki öneriler

Unnumbered proposals extend existing registers.

Numara verilmemiş işler, mevcut kayıtların olası genişletmeleridir.

| Topic / Konu | Current basis / Mevcut dayanak | Potential extension / Açık geliştirme |
|---|---|---|
| Class and flag / Klas ve bayrak | 03 and profiles / 03 ve gemi profilleri | Regulatory applicability and effective dates / Mevzuatın uygulanabilirlik ve yürürlük matrisi |
| Makers and procurement / Üretici ve satın alma | 04 | Long-lead equipment, manufacturing and shipping / Uzun terminli ekipman, imalat ve sevkiyat takibi |
| Contracts and claims / Sözleşme ve talepler | 12–13 | Notice periods, extensions, guarantees and claims / İhbar süreleri, süre uzatımı, teminat ve talep kayıtları |
| Weight and stability / Ağırlık ve stabilite | 02 and 10 / 02 ve 10 | Weight changes, center of gravity and approved calculations / Ağırlık değişimi, ağırlık merkezi ve onaylı hesap referansları |
| Tanks, blocks and spaces / Tank, blok ve mahal | 05–09 | Completion and closure permits by location / Mahal bazında tamamlanma ve kapatma izinleri |
| System handover / Sistem teslimi | 06, 09–11 | Mechanical completion, commissioning and handover packages / Mekanik tamamlama, devreye alma ve sistem devir paketleri |
| Reporting / Raporlama | Text reports / Mevcut metin raporları | Optional Excel, PDF, Gantt and management views / İsteğe bağlı Excel, PDF, Gantt ve yönetim görünümü |
| Open source quality / Açık kaynak kalitesi | Tests and contribution guide / Testler ve katkı rehberi | GitHub checks, sample project, security and contribution documents / Otomatik GitHub testleri, örnek proje, güvenlik ve katkı belgeleri |
| Commercial scope / Ticari kapsam | Licensing guide / Lisanslama rehberi | Separate rights and scope review for training, support, private libraries and ERP integrations / Eğitim, destek, özel kütüphaneler ve ERP bağlantıları için ayrı hak ve kapsam incelemesi |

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
| REV-13.2 | v1.13.2 | [Project folders and classification / Proje klasörleri ve sınıflandırma](docs/USER-GUIDE.md#document-control) |
| REV-13.3 | v1.13.3 | [Register and duplicates / Belge takibi ve mükerrer dosyalar](docs/USER-GUIDE.md#document-control) |
| REV-13.4 | v1.13.4 | [Document links and requirements / Belge ilişkileri ve gereklilikler](docs/USER-GUIDE.md#document-control) |
| REV-13.5 | v1.13.5 | [Revision impact and field drawings / Revizyon etkisi ve saha resimleri](docs/USER-GUIDE.md#document-control) |
| REV-13.6 | v1.13.6 | [Transmittals and owners / Gönderimler ve sorumlular](docs/USER-GUIDE.md#document-control) |
| REV-13.7 | v1.13.7 | [Search and technical answers / Arama ve teknik yanıtlar](docs/USER-GUIDE.md#document-control) |
| REV-13.8 | v1.13.8 | [Field photos and video / Saha fotoğraf ve videoları](docs/USER-GUIDE.md#document-control) |
| REV-13.9 | v1.13.9 | [Delivery evidence and controlled copies / Teslim kanıtları ve kontrollü kopyalar](docs/USER-GUIDE.md#document-control) |
| REV-13.10 | v1.13.10 | [Access and archive integrity / Erişim ve arşiv bütünlüğü](docs/USER-GUIDE.md#document-control) |
| REV-13.11 | v1.13.11 | [Universal interactive selections / Evrensel etkileşimli seçimler](docs/USER-GUIDE.md#choices) |
| REV-14 | v1.14.0 | [Company templates / Şirket şablonları](docs/USER-GUIDE.md#sister-ships) |
| REV-14.1 | v1.14.1 | [Sister ship setup / Kardeş gemi kurulumu](docs/USER-GUIDE.md#sister-ships) |
| REV-14.2 | v1.14.2 | [Design differences / Tasarım farkları](docs/USER-GUIDE.md#sister-ships) |
| REV-14.3 | v1.14.3 | [Historical durations / Geçmiş süreler](docs/USER-GUIDE.md#sister-ships) |
| REV-14.4 | v1.14.4 | [Lessons and prevention / Dersler ve önleyici kontroller](docs/USER-GUIDE.md#sister-ships) |
| REV-14.5 | v1.14.5 | [Shared documents / Ortak belgeler](docs/USER-GUIDE.md#sister-ships) |
| REV-14.6 | v1.14.6 | [Personal preferences / Kişisel tercihler](docs/USER-GUIDE.md#sister-ships) |
| REV-14.7 | v1.14.7 | [Template history / Şablon geçmişi](docs/USER-GUIDE.md#sister-ships) |
| REV-15 | v1.15.0 | [Work breakdown structure / İş kırılım yapısı](docs/USER-GUIDE.md#wbs) |
| REV-15.1 | v1.15.1 | [Blocks, zones and spaces / Blok, bölge ve mahal](docs/USER-GUIDE.md#wbs) |
| REV-15.2 | v1.15.2 | [Systems and subsystems / Sistem ve alt sistem](docs/USER-GUIDE.md#wbs) |
| REV-15.3 | v1.15.3 | [Equipment tags / Ekipman kodları](docs/USER-GUIDE.md#wbs) |
| REV-15.4 | v1.15.4 | [Work packages / İş paketleri](docs/USER-GUIDE.md#wbs) |
| REV-15.5 | v1.15.5 | [Discipline interfaces / Disiplinler arası bağımlılıklar](docs/USER-GUIDE.md#wbs) |
| REV-15.6 | v1.15.6 | [Yard code mapping / Tersane kod eşleştirmesi](docs/USER-GUIDE.md#wbs) |
| REV-15.7 | v1.15.7 | [Excel import / Excel aktarımı](docs/USER-GUIDE.md#wbs) |
| REV-16 | v1.16.0 | [Risk register / Risk kaydı](docs/USER-GUIDE.md#risks) |
| REV-16.1 | v1.16.1 | [Likelihood and impact / Olasılık ve etki](docs/USER-GUIDE.md#risks) |
| REV-16.2 | v1.16.2 | [Risk matrix / Risk matrisi](docs/USER-GUIDE.md#risks) |
| REV-16.3 | v1.16.3 | [Schedule exposure / Termin riski](docs/USER-GUIDE.md#risks) |
| REV-16.4 | v1.16.4 | [Supply exposure / Tedarik riski](docs/USER-GUIDE.md#risks) |
| REV-16.5 | v1.16.5 | [Technical and class risks / Teknik riskler ve klas](docs/USER-GUIDE.md#risks) |
| REV-16.6 | v1.16.6 | [Mitigation actions / Önleyici aksiyonlar](docs/USER-GUIDE.md#risks) |
| REV-16.7 | v1.16.7 | [Weekly early warning / Haftalık erken uyarı](docs/USER-GUIDE.md#risks) |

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
