# Risk register / Risk kaydı

Use authorized records only. Preview before explicit, scoped writes. Follow choices.md and keep unknowns pending.

Yalnız yetkili kaynakları kullan. Açıkça izin verilen kayıttan önce farkı göster. choices.md kurallarını uygula. Bilinmeyeni beklemede tut.

## Risk register / Risk kaydı · `mb risks`

Use the existing 00 risk register as the sole decision log for risks. Link a cause, uncertain event and consequence to a stable RSK ID, source, work package, owner and response. Distinguish an observed issue from a future threat or opportunity. Preview new candidates and deduplicate against open risks before authorized logging.

Riskler için mevcut 00 tablosunu tek ana kayıt olarak kullan. Neden, belirsiz olay ve sonucu kalıcı RSK kodu, kaynak, iş paketi, sorumlu ve önlemle bağla. Gerçekleşmiş sorun, olası tehdit ve fırsatı ayır. Yeni adayları açık risklerle karşılaştırıp yetkili kayıt öncesi göster.

## Likelihood and impact / Olasılık ve etki · `mb risks score`

Use the approved hull scale first. Optional five levels run from rare to almost certain and negligible to severe. Confirm probability and worst credible impact across schedule, cost, quality and safety with evidence. Multiply P by I only on the agreed scale. Missing inputs stay unscored.

Önce teknenin onaylı ölçeğini kullan. İsteğe bağlı beş düzey nadirden neredeyse kesine, ihmal edilebilir etkiden çok ağır etkiye gider. Olasılığı ve süre, maliyet, kalite, emniyet içindeki en ağır makul etkiyi kanıtla teyit et. Yalnız kararlaştırılmış ölçekte çarp. Eksik veriyi puanlama.

## Risk matrix / Risk matrisi · `mb risks matrix`

Group open IDs by likelihood row and impact column. Optional bands are 1–4 low, 5–9 moderate, 10–19 high, 20–25 critical. List unrated items separately. Escalate safety, class and release holds regardless of score.

Açık kodları olasılık satırı ve etki sütununda grupla. Örnek aralıklar 1–4 düşük, 5–9 orta, 10–19 yüksek, 20–25 kritiktir. Puansızları ayrı göster. Emniyet, klas ve yayın engellerini puandan bağımsız ilet.

## Schedule exposure / Termin riski · `mb risks schedule`

Compare baseline, forecast and actual separately against the cutoff. State calendar and dependencies. Show delay exposure in calendar days per item without adding overlapping delays or claiming critical path, damages or contractual entitlement.

Onaylı plan, tahmin ve gerçekleşmeyi rapor tarihiyle ayrı karşılaştır. Takvim ve bağımlılıkları belirt. Kalem bazında takvim günü farkı ver. Çakışan gecikmeleri toplama, kritik yol veya ceza sonucu çıkarma.

## Supply exposure / Tedarik riski · `mb risks supply`

Compare promised arrival with required-on-site date and actual receipt. Check vendor drawings, maker approval, FAT notice, transport, certificates, spares and service slot. Flag zero buffer and link the affected package. An order alone cannot prove readiness.

Vaat edilen tarihi sahada ihtiyaç tarihi ve gerçek teslimle karşılaştır. Maker resmi, onay, FAT bildirimi, lojistik, sertifika, yedek ve servis tarihini kontrol et. Sıfır tamponu işaretle ve pakete bağla. Sipariş tek başına hazır olunduğunu göstermez.

## Technical and class risks / Teknik riskler ve klas · `mb risks technical`

Cross-check drawing release, open class comments, hold points, inspection results and NCR verification by linked ID. Escalate missing releases even when marked closed. Distinguish routine review from a confirmed blocker. Never release work.

İlgili kimliklerle resim yayını, açık klas yorumları, bekleme noktası, muayene ve NCR doğrulamasını kontrol et. Kapalı görünse de eksik izni sorumluya ilet. Rutin inceleme ile doğrulanmış engeli ayır. İş izni verme.

## Mitigation actions / Önleyici aksiyonlar · `mb risks actions`

Link each intervention to an owner, due date, trigger, fallback and evidence in 00. Record the residual assessment separately after verifying the control. Preserve the initial rating and change history. Use existing weekly action IDs and require authorized disposition for closure.

Her önlemi sorumlu, termin, tetikleyici, yedek plan ve dayanakla 00 kaydına bağla. Önlemi doğruladıktan sonra kalan riski ayrı değerlendir. İlk puanı ve geçmişi koru. Haftalık aksiyon kodlarını kullan. Kapanış için yetkili karar ara.

## Weekly integration / Haftalık bağlantı

Review 00 and linked 01–13 rows, WBS and weekly entries within the user’s authorized scope. The optional local screen covers 00–11 only, including closed production and trial verdicts in 05–08 and 10. Identify source coverage, unresolved release holds, critical risks, actions due through cutoff + 7 calendar days and missing owners. Distinguish future risk from current delay. Use one line per risk with package, source, trigger, action, owner, due date and residual assessment. Show all critical blockers, then no more than three next actions unless expanded. Use the existing weekly plan for selected writes. No daily file, scheduled scan or outgoing notice.

Yetkili kapsamda 00, ilişkili 01–13, WBS ve haftalık planı incele. İsteğe bağlı yerel tarama yalnız 00–11 aralığını okur. 05–08 ve 10 içinde kapatılan işlerin sonuçlarını da inceler. Kaynak kapsamını, izni bekleyen işleri, kritik riskleri, rapor tarihinden sonraki yedi takvim gününe kadar aksiyonları ve eksik sorumluları göster. Mevcut gecikme ile olası riski ayır. Her risk için paket, kaynak, tetikleyici, aksiyon, sorumlu, termin ve kalan riski tek satırda ver. Tüm kritik engelleri ve ardından en fazla üç aksiyonu özetle. Seçilen kayıtlar için mevcut haftalık planı kullan. Günlük dosya oluşturma ve bildirim gönderme.

## Weekly early warning / Haftalık erken uyarı · `mb risks weekly`

Show urgent holds before ranked risks and the next seven days of actions. Reuse existing IDs and flag unavailable sources. Do not add duplicate daily or weekly files.

Önce acil engelleri, ardından öncelikli riskleri ve yedi günlük aksiyonları göster. Mevcut kodları kullan ve okunamayan kaynakları belirt. Yeni günlük veya haftalık dosya açma.

Use the same receipt, ETA, promise and inspection basis as `mb supply`. Show one action per ID with the margin and any contradictory dates. Flag loops in handover prerequisites. Pending evidence cannot support physical progress, service or an extension. Reject inconsistent baseline units.

`mb supply` ile aynı varış, ETA, taahhüt ve muayene esasını kullanın. Kimlik başına tek aksiyonda süre payını ve çelişen tarihleri gösterin. Devir ön koşulu döngülerini belirtin. Bekleyen kanıtla ilerleme, tebliğ veya süre uzatımı doğrulanmaz. Çelişen baz birimlerini reddedin.

### Register integrity and weekly coverage / Kayıt bütünlüğü ve haftalık kapsam

Flag duplicate headers and interrupted tables with file and line. Put shift notes after the last row. If a source is unavailable, mark the weekly review incomplete and withhold any all-clear until reread.

Yinelenen başlık veya bölünmüş tablo için dosya ve satırı göster. Vardiya notlarını son satırdan sonra tut. Kaynak okunamadığında haftalık incelemeyi eksik işaretle ve tekrar okuyana kadar sorun yok deme.

## Order deadlines and risk bands / Sipariş tarihleri ve risk eşikleri

`mb supply` and `mb risks weekly` check register 04 even without a delivery promise. Subtract Lead days and known Inspection days from Required on site. Mark omitted inspection time. Show both dates if Latest order differs and use the earlier one. Flag overdue orders, deadlines within 14 days and late or future Order dates. A PO, shipment or receipt without an Order date needs verification. Skip closed and cancelled orders.

`mb supply` ve `mb risks weekly` teslim sözü olmadan da 04 kaydını kontrol eder. Sahada gereken tarihten tedarik süresini ve bilinen muayene günlerini çıkarın. Muayene payı hariçse belirtin. Elle girilen son tarih farklıysa ikisini gösterip erken olanı kullanın. Geciken, 14 gün içinde yaklaşan, geç veya ileri tarihli siparişleri belirtin. Sipariş no, sevk veya teslim varsa eksik sipariş tarihini doğrulayın. Kapalı ve iptal edilmiş siparişleri atlayın.

**Which risk bands apply?** For an approved five-level scale use `PROJECT-SETTINGS.md` key `risk.bands` (default 20/10/5, descending integers 25–1). Stop scoring if invalid. Show trend and fallback from 00. Flag unknown trends and missing critical fallbacks. Group missing inputs in one question. Run `python3 tools/risks.py NB-DEMO/nb-tracker NB-DEMO 2027-01-06 --five-level`.

**Hangi risk eşikleri geçerli?** Onaylı beşli ölçekte `risk.bands` kullanın (varsayılan 20/10/5, 25–1 azalan tam sayılar). Geçersizse puanlamayı durdurun. 00 kaydından eğilim ve yedek planı gösterin. Bilinmeyen eğilimi ve kritik risklerde eksik planı işaretleyin. Eksikleri tek soruda gruplayın.

If lead time, inspection days or order date is invalid, keep the order status unknown. Name the invalid field and flag a valid recorded latest order date that has passed. Do not infer days late.

Tedarik süresi, muayene günü veya sipariş tarihi hatalıysa durumu belirsiz tutun. Hatalı alanı belirtin. Geçerli kayıtlı son sipariş tarihi geçmişse gösterin. Gecikme günü hesaplamayın.

**Trend** · Accept ↑ Rising, → Stable and ↓ Falling. Warn if the arrow contradicts the word or the word is unknown. Preserve the entry.

**Eğilim** · ↑ Artıyor, → Sabit ve ↓ Azalıyor geçerlidir. Ok ve sözcük çelişiyorsa veya sözcük bilinmiyorsa uyarın. Kaydı koruyun.
