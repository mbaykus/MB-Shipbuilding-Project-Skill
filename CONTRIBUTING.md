# Contributing / Katkı

Discuss scope in an issue first. Submit only authorized work with synthetic examples. Identify sources, licenses, employer rights and relevant modifications. Never include client documents, licensed class rule extracts, personal data or credentials. Test changes on a disposable hull and describe the expected result.

Önce kapsamı bir issue ile görüşün. Yalnızca paylaşma yetkiniz olan içerikleri ve kurgusal örnekleri gönderin. Kaynakları, lisansları, işveren haklarını ve değişiklikleri belirtin. Müşteri belgeleri, lisanslı klas kuralı alıntıları, kişisel veri ve erişim bilgileri paylaşmayın. Geçici bir teknede test edip beklenen sonucu açıklayın.

By submitting a contribution for inclusion you offer it under AGPL-3.0-only unless separately agreed in writing. You retain your copyright. A pull request alone gives no special proprietary relicensing permission. Before merging work intended for dual licensing, maintainers must obtain and record separate written permission from the relevant rights holders covering commercial sublicensing. Otherwise keep it out of proprietary builds or defer the merge. Store signed documents privately.

Aksi yazılı kararlaştırılmadıkça katkınızı AGPL-3.0-only kapsamında sunarsınız. Telif hakkınız sizde kalır. Katkı tek başına özel ticari yeniden lisanslama yetkisi vermez. Çift lisanslanacak katkılar birleştirilmeden önce ilgili hak sahiplerinden ticari alt lisanslamayı kapsayan ayrı yazılı izin alınmalı ve özel olarak saklanmalıdır. Aksi durumda katkıyı kapalı ürüne dahil etmeyin veya birleştirmeyi erteleyin.

## Local checks / Yerel kontroller

Run the tools directly from the checkout with Python 3.9+. CI checks Python 3.11 and 3.12. The core needs only the standard library. The [project metadata](pyproject.toml) reads VERSION and lists optional extras for Excel export (XlsxWriter 3.2.5) and browser checks (Playwright 1.51.0 with Chromium). Installing extras does not install the skill files. Keep the full checkout.

Araçları kaynak klasöründen Python 3.9+ ile çalıştırın. CI, Python 3.11 ve 3.12 sürümlerini sınar. Çekirdek yalnızca standart kitaplığı kullanır. [Proje ayarları](pyproject.toml) sürümü VERSION dosyasından okur. Excel çıktısı için XlsxWriter 3.2.5, tarayıcı kontrolleri için Chromium ile Playwright 1.51.0 isteğe bağlıdır. Ekleri kurmak skill dosyalarını yüklemez. Kaynak klasörünü eksiksiz tutun.

Run from a clean clone with Python 3.11 or 3.12. Rebuild after editing source files. Include the regenerated file in the change. For the optional spreadsheet test install XlsxWriter. Explain the outcome and any skipped checks in your PR. Use [SECURITY.md](SECURITY.md) for confidential reports.

Temiz bir kopyada Python 3.11 veya 3.12 kullanın. Kaynak düzenlemelerinden sonra evrensel dosyayı yeniden üretip değişikliğe dahil edin. İsteğe bağlı Excel testi için XlsxWriter kurun. Sonucu ve atlanan kontrolleri PR içinde açıklayın. Gizli bildirimler için [SECURITY.md](SECURITY.md) kullanın.

```bash
python3 tools/build_universal.py
python3 -m unittest discover -s tests
python3 tools/demo.py
```

[Code of conduct / Davranış kuralları](CODE_OF_CONDUCT.md) · [Accessibility / Erişilebilirlik](ACCESSIBILITY.md) · [Issue forms / Bildirim formları](https://github.com/mbaykus/MB-Shipbuilding-Project-Skill/issues/new/choose)

For a private contact request, use a blank issue with only the title. Never describe the incident in a public form.

Özel iletişim talebinde yalnızca başlıkla boş kayıt açın. Olayı herkese açık bir formda anlatmayın.

## Versions and commits / Sürümler ve commit mesajları

Follow [Semantic Versioning](ROADMAP.md) and [Conventional Commits](https://www.conventionalcommits.org/). Use a short English subject with a Turkish translation on the same line or in the body. Use `fix:`, `feat:`, `docs:`, `test:`, `refactor:`, `ci:` or `chore:` to describe the change. Mark breaking changes with `!`. Keep the version in the tag and release heading. Do not renumber published tags or rewrite old commits.

[Anlamsal sürümleme](ROADMAP.md) ve [Conventional Commits](https://www.conventionalcommits.org/) kurallarını izleyin. Kısa İngilizce başlıktan sonra aynı satıra veya açıklamaya Türkçesini yazın. Değişikliğe uygun ön ek kullanın. Uyumsuz değişiklikleri `!` ile belirtin. Sürüm numarasını etikette ve yayın başlığında gösterin. Yayımlanmış etiketleri ve geçmiş commit’leri değiştirmeyin.

## Release review / Yayın incelemesi

After approval, push the reviewed main commit and its annotated tag. Wait for Community checks on main. Run “Prepare release draft” on main. It checks VERSION against the tag and commit, then prepares the first CHANGELOG entry and three downloads (project ZIP, Universal and Quick). Inspect the draft and files before publishing as Latest. A tag alone does not update Latest. Do not move past tags or overwrite earlier releases.

Onaydan sonra incelenen main commit’ini ve açıklamalı etiketi gönderin. Ana dalın Community checks sonucunu bekleyin. Ana dalda “Prepare release draft” işini çalıştırın. VERSION, etiket ve commit eşleştirilir. CHANGELOG’un ilk kaydı ve üç indirme dosyası (proje ZIP’i, Universal ve Quick) hazırlanır. Taslağı ve dosyaları inceleyip Latest olarak yayımlayın. Etiket tek başına Latest bilgisini değiştirmez. Eski etiketleri taşımayın veya önceki yayınların üzerine yazmayın.

### Distribution sources / Dağıtım kaynakları

Edit the bilingual USER-GUIDE.md and FAQ.md in docs. Run `python3 tools/build_universal.py` to refresh the Turkish filenames and chat downloads. Review every filename in tools/public-files.json before adding public material. Keep private records outside the repository. Keep the four agent entry files synchronized with AGENTS.md.

docs altındaki iki dilli USER-GUIDE.md ve FAQ.md dosyalarını düzenleyin. Türkçe dosya adlarını ve sohbet paketlerini güncellemek için `python3 tools/build_universal.py` çalıştırın. Yayına dosya eklerken tools/public-files.json listesini inceleyin. Özel kayıtları depo dışında tutun. Dört ajan giriş dosyasını AGENTS.md ile uyumlu tutun.
