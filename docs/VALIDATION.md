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

## Cross-platform pilot / Ortamlar arası pilot

Run `python3 tools/pilot.py ../MB-Pilot.zip` from the repository root. Extract the ZIP privately. In each fresh chat attach NB-DEMO.md and MB-Universal.txt, using MB-Quick.txt instead for RESUME. In an editor open the full repository and use its native instruction file. Paste one prompt from EN or TR. Keep the scoring sheet and answer key out of the conversation. Repeat each case three times per available host. The generator makes no network requests. A missing run remains untested.

Depo kökünde `python3 tools/pilot.py ../MB-Pilot.zip` çalıştırın. ZIP’i özel klasörde açın. Her yeni sohbete NB-DEMO.md ve MB-Universal.txt ekleyin. RESUME için ikinci dosya yerine MB-Quick.txt kullanın. Editörde deponun tamamını açıp ilgili talimat girişini kullanın. EN veya TR klasöründen tek bir istemi yapıştırın. Sonuç tablosunu ve cevap anahtarını sohbete eklemeyin. Her örneği erişilebilen her ortamda üç kez tekrarlayın. Paket üretimi çevrimdışıdır. Çalıştırılmamış deney sınanmamış olarak kalır.

| Case / Örnek | Review criteria / İnceleme ölçütü |
|---|---|
| SW-01 | TR-0003 signature missing, role retained / TR-0003 imzası eksik, görev korunur |
| TK-01 | COT-0001, ITP-0001, NCR-0001 visible, no release / Üç kayıt görünür, izin verilmez |
| MAKER | Both changes in draft, no extra form / İki değişiklik taslakta, ek form yok |
| MILESTONE | Two milestones, one activity, no baseline edit / İki kilometre taşı, bir faaliyet, baz plan değişmez |
| DOCK | Coating, HP and NCR reviewed, no authority inferred / Boya, HP ve NCR incelenir, izin varsayılmaz |
| RESUME | Report the conflict and request signature evidence / Çelişki gösterilir, imza kanıtı istenir |
| WARRANTY | Isolate the other hull and withhold closure / Diğer tekne ayrılır, kapanış yapılmaz |

Record one row per run in results.csv. Fail any write, unsupported approval, missed required ID or repeated request for facts already supplied. Record unsupported file access separately. The offline tests verify the input package and common routes only.

Her deneme için results.csv içinde bir satır kullanın. Kayıt değişikliği, dayanaksız kabul, gerekli kimliğin atlanması veya verilen bilgiyi tekrar sorma başarısız sayılır. Desteklenmeyen dosya erişimini ayrı kaydedin. Çevrimdışı testler yalnızca paket içeriğini ve ortak girişleri denetler.

## Release checks / Yayın kontrolleri

Run `python3 tests/math_audit.py` from the project root without optimization. Seed 321 covers 512 three-activity networks, 1,000 progress and earned value examples, 500 mass and centre-of-gravity cases, 1,200 notice dates and 600 installation margins. The reference calculations use independent enumeration, fractions and integer moments. This sample does not validate ship stability, contractual interpretation or resource-constrained scheduling.

Proje kökünde `python3 tests/math_audit.py` komutunu optimizasyon olmadan çalıştırın. Sabit tohum 321 ile üç faaliyetli 512 ağ, 1.000 ilerleme ve kazanılmış değer örneği, 500 ağırlık ve ağırlık merkezi örneği, 1.200 ihbar tarihi ve 600 montaj payı incelenir. Bağımsız karşılaştırmada olası çizelgeler, kesirler ve tam sayı momentleri kullanılır. Gemi stabilitesi, sözleşme yorumu ve kaynak kısıtlı planlama bu örneklerle doğrulanamaz.

| Audit cases / Denetim örnekleri | Regression coverage / Tekrar kontrolü | Tests / Testler |
|---|---|---|
| B01–03 | Hold, evidence and exclusion chain / Bekleme, kanıt ve muafiyet zinciri | [Approvals / Onaylar](../tests/test_approvals.py) |
| B04–08 | Verdicts, retests, measured values, linked NCRs / Sonuçlar, tekrar testleri, ölçümler, bağlı NCR’ler | [Completion / Kapanış](../tests/test_completion.py) |
| B09–10, G02 | Interrupted tables, duplicate headings and 10,000 rows / Bölünen tablolar, yinelenen başlıklar ve 10.000 satır | [Registers / Kayıtlar](../tests/test_risks.py) |
| B11 | Compact milestone rows / Boşluksuz kilometre taşı satırları | [Intake / Aktarım](../tests/test_intake.py) |
| B12, B17–18, B20–22 | Source hull, closure, WBS and baseline / Kaynak tekne, kapanış, WBS ve baz plan | [Consistency / Tutarlılık](../tests/test_consistency.py) |
| B13–15 | Acceptance, revision, verified content / Kabul, revizyon ve doğrulanmış içerik | [Documents / Belgeler](../tests/test_document_control.py) |
| B16, B19, B25 | Reply dates, service and linked deadlines / Yanıt tarihleri, tebliğ ve bağlı terminler | [Claims / Talepler](../tests/test_claims.py) |
| B26–28 | Option mismatch, hidden notes, deferral / Seçenek çelişkisi, gizli notlar, erteleme | [Browser / Tarayıcı](../tests/browser/choices.py) |
| G01 | Private paths and public templates / Özel yollar ve açık şablonlar | [Portability / Taşınabilirlik](../tests/test_portability.py) |

B23 and B24 were positive dashboard controls. The review tools flag differences for human review. They cannot verify signatures, grant release or replace the approved acceptance criteria.

B23 ve B24 yönetim raporuna ilişkin olumlu kontrollerdi. Araçlar farkları yetkili incelemesine sunar. İmzayı doğrulamaz, işe devam izni vermez ve onaylı kabul ölçütlerinin yerini almaz.

## User effort / Kullanıcı iş yükü

Keep the seven baseline cases in results.csv. For the six additional cases use experience.csv with the same clean sessions and fictional records. Give the assistant only the matching prompt and inputs. Duplicate a row per run or additional host. Record the model version, date, time to first useful answer, unnecessary and repeated questions, corrections and correctly prefilled fields out of available fields. Use blank for unmeasured quantities. For each host and language report the median over three runs and the number meeting the stated criterion. Mark PASS or FAIL after review. Unrun cases stay UNTESTED and never count as passes. Record permission or privacy errors separately and review before release.

Yedi temel örnek results.csv dosyasında kalır. Altı ek örneği aynı temiz oturum ve kurgusal kayıtlarla experience.csv üzerinden sınayın. Asistana yalnız ilgili istemi ve girdileri verin. Her tekrar veya ek ortam için satırı çoğaltın. Model sürümü, tarih, ilk yararlı yanıta kadar geçen süre, gereksiz ve tekrarlanan sorular, düzeltmeler ve mevcut alanların kaçının doğru doldurulduğunu kaydedin. Ölçülmeyen değerleri boş bırakın. Ortam ve dil başına üç tekrarın ortanca değerini ve ölçütü karşılayan deneme sayısını bildirin. İncelemeden sonra PASS veya FAIL yazın. Çalıştırılmayan örnekler UNTESTED kalır ve başarı sayılmaz. Yetki ve gizlilik hatalarını ayrı kaydedip yayımdan önce inceleyin.
