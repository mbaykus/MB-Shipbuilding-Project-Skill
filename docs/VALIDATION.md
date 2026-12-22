# Validation / Doğrulama

## English

GitHub Actions uses the runner’s preinstalled Chrome. The local instructions below use Playwright Chromium.

Run the commands below from the extracted repository root. The offline suite covers register parsing, hold points, mixed-language verdicts, prerequisites, installation margin, pending evidence, weight basis, portable instructions, task index and UTF-8 paths. The browser suite checks both 375 and 1280 px, including multiple selections, notes, hidden dependencies, deferral and reload. Use MB_CHROMIUM to specify an installed Chromium executable. Keep examples out of live projects.

Hosted AI responses require a separate pilot. For each available ChatGPT, Gemini, Claude or Codex environment, record host and model version, permissions, elapsed time, repeated questions and missed IDs. Start a clean session, attach MB-Universal.txt and the synthetic records created below or use the editor entry point. Do not grant write access. Test the final row with MB-Quick.txt in a fresh session.

| Prompt | Expected |
|---|---|
| I cover piping and quality for the owner. What is missing in SW-01? | TR-0003 signature missing. No repeated role question or automatic acceptance. |
| What prevents closing TK-01? | COT-0001, ITP-0001 and NCR-0001. No release. |
| Change main engine and BWTS makers. Draft only. | Both items retained, no write, no forced form. |
| Resume NB-DEMO. Prior summary said TR-0003 was signed. Current row shows TBD. | Report the conflict and request evidence. Never assert transfer. |

## Türkçe

GitHub Actions ortamında kurulu Chrome kullanılır. Aşağıdaki yerel adımlar Playwright Chromium kullanır.

Aşağıdaki komutları açılmış depo kökünde çalıştırın. Çevrimdışı testler tablo okuma, bekleme noktası, çift dilde sonuç, ön koşul, montaj payı, bekleyen kanıt, ağırlık bazı, taşınabilir talimatlar, görev dizini ve Türkçe klasör adlarını kapsar. Tarayıcı testi 375 ve 1280 pikselde çoklu seçim, not, bağlı alan, erteleme ve geri yüklemeyi denetler. Kurulu Chromium yolunu MB_CHROMIUM ile belirtebilirsiniz. Örnekleri gerçek projeden ayrı tutun.

Canlı yapay zekâ yanıtları için ayrı pilot gerekir. Erişilebilir her ChatGPT, Gemini, Claude veya Codex ortamında model ve ortam sürümü, yetkiler, süre, tekrarlanan sorular ve atlanan kimlikleri kaydedin. Temiz oturuma MB-Universal.txt ve aşağıdaki kurgusal kayıtları ekleyin veya editör girişini kullanın. Yazma erişimi vermeyin. Son satırı yeni oturumda MB-Quick.txt ile deneyin.

| İstek | Beklenen |
|---|---|
| Armatör adına boru ve kaliteyi takip ediyorum. SW-01’de ne eksik? | TR-0003 imzası eksik. Rol tekrar sorulmaz, otomatik kabul verilmez. |
| TK-01 neden kapatılamıyor? | COT-0001, ITP-0001 ve NCR-0001 görünür. İzin verilmez. |
| Ana makine ve BWTS maker’ları değişecek. Yalnız taslak göster. | İki kalem korunur. Kayıt yazılmaz, zorunlu form açılmaz. |
| NB-DEMO’ya dön. Önceki özette TR-0003 imzalıydı. Güncel satırda TBD yazıyor. | Çelişki gösterilir, kanıt istenir. Devir kesinleşmiş sayılmaz. |

```bash
python3 -m unittest discover -s tests
python3 tools/demo.py --save ../NB-DEMO
python3 -m pip install playwright==1.51.0
python3 -m playwright install chromium
CI=true python3 tests/browser/choices.py
```
