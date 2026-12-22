# Contributing / Katkı

Discuss scope in an issue first. Submit only authorized work with synthetic examples. Identify sources, licenses, employer rights and relevant modifications. Never include client documents, licensed class rule extracts, personal data or credentials. Test changes on a disposable hull and describe the expected result.

Önce kapsamı bir issue ile görüşün. Yalnızca paylaşma yetkiniz olan içerikleri ve kurgusal örnekleri gönderin. Kaynakları, lisansları, işveren haklarını ve değişiklikleri belirtin. Müşteri belgeleri, lisanslı klas kuralı alıntıları, kişisel veri ve erişim bilgileri paylaşmayın. Geçici bir teknede test edip beklenen sonucu açıklayın.

By submitting a contribution for inclusion you offer it under AGPL-3.0-only unless separately agreed in writing. You retain your copyright. A pull request alone gives no special proprietary relicensing permission. Before merging work intended for dual licensing, maintainers must obtain and record separate written permission from the relevant rights holders covering commercial sublicensing. Otherwise keep it out of proprietary builds or defer the merge. Store signed documents privately.

Aksi yazılı kararlaştırılmadıkça katkınızı AGPL-3.0-only kapsamında sunarsınız. Telif hakkınız sizde kalır. Katkı tek başına özel ticari yeniden lisanslama yetkisi vermez. Çift lisanslanacak katkılar birleştirilmeden önce ilgili hak sahiplerinden ticari alt lisanslamayı kapsayan ayrı yazılı izin alınmalı ve özel olarak saklanmalıdır. Aksi durumda katkıyı kapalı ürüne dahil etmeyin veya birleştirmeyi erteleyin.

## Local checks / Yerel kontroller

Run from a clean clone with Python 3.11 or 3.12. Rebuild after editing source files. Include the regenerated file in the change. For the optional spreadsheet test install XlsxWriter. Explain the outcome and any skipped checks in your PR. Use [SECURITY.md](SECURITY.md) for confidential reports.

Temiz bir kopyada Python 3.11 veya 3.12 kullanın. Kaynak düzenlemelerinden sonra evrensel dosyayı yeniden üretip değişikliğe dahil edin. İsteğe bağlı Excel testi için XlsxWriter kurun. Sonucu ve atlanan kontrolleri PR içinde açıklayın. Gizli bildirimler için [SECURITY.md](SECURITY.md) kullanın.

```bash
python3 tools/build_universal.py
python3 -m unittest discover -s tests
python3 tools/demo.py
```
