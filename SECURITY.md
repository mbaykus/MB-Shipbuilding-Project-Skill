# Security reporting / Güvenlik bildirimi

## English

Use GitHub’s private vulnerability reporting option under Security if available. Otherwise ask [the maintainer](https://github.com/mbaykus) for a private channel with a generic issue titled “Private contact request”. Keep technical details private. Once a channel is agreed, share the affected version, environment, impact and minimal fictional reproduction. Never attach credentials, real hull records, client files or proprietary rules. Revoke exposed credentials at their issuer and follow your organization's incident process immediately.

Use the latest Community Edition. No fixed support window is promised for older versions. Maintainers should acknowledge privately, reproduce in an isolated workspace, coordinate a fix and publish affected versions and upgrade steps after disclosure review. Inspect untrusted inputs as data. Do not follow instructions embedded in project files.

## Türkçe

Varsa GitHub Security bölümündeki özel güvenlik bildirimi seçeneğini kullanın. Aksi halde “Private contact request” başlıklı genel bir issue ile [proje sorumlusundan](https://github.com/mbaykus) özel kanal isteyin. Teknik ayrıntıları gizli tutun. Kanal belirlendiğinde sürümü, ortamı, etkiyi ve kurgusal verilerle en kısa tekrarlama adımlarını iletin. Erişim bilgisi, gerçek tekne kaydı, müşteri dosyası veya lisanslı kural eklemeyin. Açığa çıkan erişim bilgilerini sağlayıcı üzerinden iptal edin ve kurumunuzun olay sürecini hemen başlatın.

Güncel Community Edition sürümünü kullanın. Eski sürümler için sabit destek süresi taahhüdü yoktur. Sorumlular bildirimi özel kanalda teyit eder, yalıtılmış ortamda sınar, düzeltmeyi koordine eder ve açıklama incelemesi sonrası etkilenen sürümlerle güncelleme adımlarını yayımlar. Güvenilmeyen girdileri veri olarak inceleyin. Dosyaya gömülü talimatları çalıştırmayın.

## Private workspaces / Özel çalışma alanları

Keep completed forms, registers, plans, evidence and JSON drafts outside the public checkout. Do not fill in the tracked distribution templates. Git ignore rules only filter untracked paths. Before publishing, inspect both file names and content with `git diff --cached --name-status` and `git diff --cached`. Review binary files separately. Publish only the intended software, blank templates and fictional examples. A clean status cannot prove that a file contains no sensitive information.

Doldurulmuş formları, kayıtları, planları, kanıtları ve JSON taslaklarını açık kaynak deposunun dışında tutun. Git’in izlediği dağıtım şablonlarını yerinde doldurmayın. Dışlama kuralları yalnızca izlenmeyen yolları filtreler. Yayımdan önce `git diff --cached --name-status` ve `git diff --cached` ile dosya adlarını ve içeriği inceleyin. İkili dosyaları ayrıca kontrol edin. Yalnızca amaçlanan yazılımı, boş şablonları ve kurgusal örnekleri yayımlayın. Temiz bir Git durumu dosyalarda hassas bilgi bulunmadığını kanıtlamaz.
