# Work breakdown structure / İş kırılım yapısı

Use authorized records only. Preview before explicit, scoped writes. Follow choices.md and keep unknowns pending.

Yalnız yetkili kaynakları kullan. Açıkça izin verilen kayıttan önce farkı göster. choices.md kurallarını uygula. Bilinmeyeni beklemede tut.

## Work breakdown structure / İş kırılım yapısı · `mb wbs`

Build a hull-specific tree using stable text codes and explicit parents. Start with available yard records. Reject duplicate codes, cycles, missing parents and mixed hulls. Count leaf work once and keep contractual milestones separate.

Sabit metin kodları ve açık üst kodlarla tekneye özgü ağaç kur. Tersane verilerini kullan. Mükerrer kod, döngü, eksik üst kod ve farklı tekneye ait satırları reddet. Alt işi bir kez say ve sözleşme kilometre taşlarını ayrı tut.

## Blocks, zones and spaces / Blok, bölge ve mahal · `mb wbs area`

Filter block, zone and space independently. Combine multiple choices within a field by union, then intersect fields. Cross-reference production records and show unlocated work separately. Do not guess a space from a block code.

Blok, bölge ve mahali ayrı süz. Aynı alanda seçilenleri birleştir, alanların kesişimini al. Üretim kayıtlarına bağla ve konumu eksik işleri ayır. Bloktan mahal çıkarma.

## Systems and subsystems / Sistem ve alt sistem · `mb wbs system`

Link subsystem to its parent system across all locations. Cross-check P&IDs and test boundaries. Group packages by system without duplicating shared activities.

Alt sistemi tüm mahallerde ana sisteme bağla. P&ID ve test sınırlarını doğrula. Ortak işleri çoğaltmadan sistem bazında göster.

## Equipment tags / Ekipman kodları · `mb wbs tag`

Use hull and equipment tag together as the asset key. Permit several work steps for one tag. Flag conflicting primary systems, link MDR and PO references and preserve vendor aliases.

Varlık anahtarı olarak tekne ile ekipman kodunu birlikte kullan. Tek ekipmana birden fazla adım bağla. Çakışan ana sistemleri işaretle. MDR ve sipariş bağlantılarını, üretici kodlarını koru.

## Work packages / İş paketleri · `mb wbs packages`

Use a unique package ID per executable work item. Keep discipline, owner, due date, status, evidence and cost code separate. Link to weekly, inspection and VO IDs. Require evidence for closure and never infer cost from a code.

Her uygulanabilir iş için benzersiz paket kodu kullan. Disiplin, sorumlu, termin, durum, kanıt ve maliyet kodunu ayrı tut. Haftalık iş, muayene ve VO kayıtlarına bağla. Kanıtsız kapatma. Koddan maliyet çıkarma.

## Discipline interfaces / Disiplinler arası bağımlılıklar · `mb wbs interfaces`

Trace direct and upstream predecessor packages across disciplines. Show open tasks, missing evidence, inspections and holds separately. Check utilities and maker attendance even if the dependency list is empty. Never authorize start-up.

Disiplinler arası doğrudan ve dolaylı öncülleri izle. Açık iş, eksik kanıt, muayene ve bekleme noktalarını ayrı göster. Liste boşken de yardımcı sistemleri ve maker katılımını kontrol et. Çalıştırma izni verme.

## Yard code mapping / Tersane kod eşleştirmesi · `mb wbs map`

Keep the original local code and its revision in private mapping records. Resolve collisions before adopting a canonical code. Only use licensed SFI mappings provided by the authorized user. Do not publish or reconstruct those lists.

Özgün tersane kodunu ve sürümünü özel eşleştirmede koru. Ortak koddan önce çakışmaları çöz. Sadece kullanıcının yetkili olduğu SFI eşleştirmesini yerelde kullan. Listeyi yayımlama veya yeniden üretme.

## Excel import / Excel aktarımı · `mb wbs import`

Read only the WBS sheet and compare validated rows with existing project codes. Show added, changed, conflicting and unchanged items. Never overwrite a baseline. Require scoped approval before saving. The local helper exports a new full JSON snapshot only.

Yalnızca WBS sayfasını oku ve doğrulanan satırları proje kodlarıyla karşılaştır. Yeni, değişen, çelişkili ve aynı kayıtları göster. Onaylı planı ezme. Yazma için kapsamlı izin ara. Yerel araç yeni tam JSON kopyası çıkarır.

### Planning, WBS and supply / Planlama, WBS ve tedarik

A closed order needs receipt, release and evidence. Verify missing records before relying on closure. A WBS predecessor with TBD evidence still blocks its successor. Keep one baseline, scope and cutoff per progress report. Changing the source hull requires a fresh sister-ship preview.

Kapalı siparişte teslim alma, serbest bırakma ve kanıtı kontrol et. Eksik kayıt varsa kapanışı doğrula. Kanıtı TBD olan öncül iş, sonraki işi engeller. İlerleme raporunda tek baz plan, kapsam ve kesim tarihi kullan. Kaynak tekne değişirse kardeş gemi önizlemesini yenile.
