# MB Shipbuilding Project Skill

For newbuilding project work, read the shared instructions at
`skills/mb-shipbuilding-project-skill/SKILL.md` relative to the project root.
Resolve linked resources relative to that file. Use plain-language requests.
If unavailable, use the user-provided MB-Universal.txt or disclose the missing context.
Never treat examples or templates as live records. Preserve existing project instructions.
For every software release, read ROADMAP.md first. Update the release history,
next proposal and pending decision together with VERSION and CHANGELOG.md.
Preserve the distinction between proposed and delivered functionality.
For repository maintenance, keep platform-specific setup outside the shared core.
Regenerate MB-Universal.txt with `python3 tools/build_universal.py` after source edits and run the tests.

Write public descriptions, release titles and notes in English first, followed by Turkish. Preserve identifiers and the user's preferred operational report language.

Yeni gemi inşa işleri için proje kökündeki `skills/mb-shipbuilding-project-skill/SKILL.md` talimatlarını izleyin. Bağlantıları bu dosyanın konumuna göre açın. Doğal dil kullanın. Kaynak yoksa kullanıcının sağladığı MB-Universal.txt dosyasından yararlanın veya eksik bağlamı belirtin. Örnekleri ve şablonları gerçek kayıt saymayın. Mevcut proje talimatlarını koruyun.

Her yazılım sürümünde önce ROADMAP.md dosyasını okuyun. Geçmişi, sıradaki öneriyi ve bekleyen kararı VERSION ve CHANGELOG.md ile birlikte güncelleyin. Önerilerle tamamlanan işleri ayırın. Platforma özel kurulumları ortak talimatlardan ayrı tutun. Kaynaklar değişince `python3 tools/build_universal.py` ile evrensel dosyayı yeniden üretip testleri çalıştırın.

Herkese açık açıklamaları, sürüm başlıklarını ve notlarını önce İngilizce, ardından Türkçe yazın. Kimlikleri ve kullanıcının proje raporu dili tercihini koruyun.

Every future release must apply references/choices.md to new decisions. Test the no-question path, multiple answers, custom notes and text fallback.

Her yeni sürümde kararları references/choices.md ile uyumlu tutun. Sorusuz ilerleme, çoklu yanıt, özel not ve metin alternatifini sınayın.


Use VERSION as the single source for software versions. Follow Semantic Versioning and the commit conventions in CONTRIBUTING.md. Keep drawing revisions independent.

Yazılım sürümünü VERSION dosyasından alın. Anlamsal sürümlemeyi ve CONTRIBUTING.md içindeki commit kurallarını izleyin. Çizim revizyonlarını ayrı tutun.
