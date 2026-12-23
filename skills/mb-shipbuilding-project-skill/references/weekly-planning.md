# Weekly plan and daily view / Haftalık plan ve günlük görünüm

Apply the core workspace, memory, P0-03, language and recording rules first. Use this workflow on demand only. Within an active project, “Günaydın”, “Bugün ne var?”, “Beni güncelle”, “Good morning” and “Catch me up” request a daily brief. Outside a project, a greeting alone is just a greeting. “Nerede kalmıştık?” or “Where did we leave off?” starts with resume, adding today's first action if supported. Honor more specific requests first.

For daily, waiting, weekly and handover views, use references/approvals.md to merge duplicate approval references, flag upcoming inspection deadlines and group pending decisions by party. Keep elapsed and overdue days separate. Show linked critical holds before personal filters and identify missing proof separately. Do not run in the background.

Günlük, bekleyen işler, haftalık rapor ve devir için references/approvals.md kurallarıyla aynı onay kayıtlarını birleştirin, yaklaşan çağrı sürelerini belirtin ve beklenen kararları tarafa göre gruplayın. Bekleme ve gecikme günlerini ayırın. Kritik bekleme noktalarını kişisel filtrelerden önce, eksik kanıtları ayrı gösterin. Arka planda çalışmayın.

## One weekly plan, no daily files / Tek haftalık plan, dosyasız günlük takip

`mb weekly-plan` (“Haftalık planı aç”, “Plan this week”) shows the requested week with plan, actual, gap, delays and carryovers. Keep `mb weekly` as the read-only period report. The daily views read the same weekly rows and linked registers. Never create daily files, daily logs or separate weekly copies. If the plan is absent, derive a provisional view from records. Do not require a plan to answer a question.

- Use one private `<tracker>/HAFTALIK-PLAN.md` per verified hull. Only on an authorized first plan save copy the blank `templates/weekly/HAFTALIK-PLAN.md` from the repository or attachment and bind its header. Reject an unbound populated plan or mismatched hull before using its rows. Never edit the distributed master. Treat manually filled or uploaded plans as evidence, preview changes and reconcile against current rows. With no write access return just the affected copyable rows and history as an unsaved draft.
- Accept plain language, a table or direct manual edits. For a plan entry resolve the work and week from context. Use the project week start or Monday by default. Show its seven-day range. Keep optional details TBD. Use a linked register ID where unique or allocate the next unused WP-0001 style ID. Key rows by week start and stable work ID. Link related records without counting them again. Weekly work creates no contractual milestone.
- Match notes to an existing job and week before proposing new work. “Toplam 6 adet” replaces that week's actual with 6. “2 adet daha” adds 2 only to a known compatible actual and only for a distinct event. Check dated source and history on retry. If unclear whether cumulative or incremental, keep pending. Preserve target, original due date and source. Never sum cumulative snapshots, different units or different weeks as one week's output.
- Compare like units per row. Remaining = max(target − actual, 0), show any excess separately. Missing figures stay unknown. For qualitative work show status. Quantities alone cannot close a job. Group active work by latest applicable week at cutoff, preserving older snapshots for historical review. Include untransferred active jobs separately. Skip closed and cancelled work on carryover. On explicit transfer append or reconcile the next week's row with the same ID, original due, open constraint and prior week link. Propose only the known remaining quantity as the new target. New actual starts unknown. Leave the previous week intact. Never silently cascade a correction to a later week.
- `mb daily-update` or a plan edit proposes matched weekly progress and, where applicable, separate discipline changes together. A plan-only save never edits discipline registers. For explicit authorized writes use core log and history rules, including before/after, source and editor, then verify the affected rows. A verified manual edit can be reviewed without re-entering it. Do not infer prior values from a current snapshot.

## Build one working view / Güncel görünüm

1. State hull, cutoff and coverage briefly. Use the requested date or reliable current date in charter time zone. Label any fallback date or zone assumption. With no reliable anchor leave relative dates unresolved and give the undated result. Resolve “tomorrow” from the note's date, not the import date. Show absolute dates. Use recorded shift boundaries if requested and available. Treat ambiguous weekdays as tentative, especially on the named day. Never convert a tentative visit to a firm commitment.
2. Reconcile accessible current records and dated sources with memory. Deduplicate by hull and ID, grouping linked rows for one action while keeping their IDs. Distinguish work owner, party owing a reply and person following up. Keep missing owner, date or proof visible. No open item found in a partial extract says nothing about the rest of the vessel.
3. Give each item one highest applicable display priority. These labels never change source status or intake priorities P0–P3.

| Priority | Trigger |
|---|---|
| Critical / Kritik | Documented active safety issue, binding hold, contractual or delivery blocker. Show all, even outside personal scope. State impact and responsible escalation route. |
| High / Yüksek | Overdue action, action due today or documented prerequisite threatening imminent work. |
| Normal / Normal | Other actionable work within the requested window. |
| Follow-up / Takip | Awaiting reply, confirmation or evidence without higher urgency. |
| Information / Bilgi | Context or verified progress requiring no action. |

4. Within a level prefer stated duties, then earliest known deadline, then ID. Suppress excluded routine details without hiding obligations. Never infer ownership from a profession. Show all critical alerts once, flagging those outside the requested filter separately. Number actions with stable record IDs. For each give the next concrete step, owner, due date and brief reason when known.
5. Apply references/settings.md for detail and lookahead unless explicitly requested. **Kısa / Quick** by default gives all critical alerts then at most three next actions. Indicate remaining count if known. **Standart / Standard** adds delays, replies owed and upcoming work. **Ayrıntılı / Detailed** adds linked dependencies, sources and gaps. For explicit full lists include all matches. A format request applies once unless requested for this chat. Do not store personal preferences in shared records.

## Requests / İstekler

| Intent | Focus |
|---|---|
| `mb daily` | Morning priorities, unresolved carryovers and changes since the last reliable handover. If no comparison exists give a snapshot.<br>Sabah önceliklerini, devreden işleri ve son güvenilir devirden sonraki değişiklikleri gösterir. |
| `mb today` | Open work due or scheduled today. Flag overdue work separately.<br>Bugünkü açık işleri ve gecikmeleri ayrı listeler. |
| `mb tomorrow` | Next calendar day's work and prerequisites to secure today.<br>Yarınki işleri ve bugün tamamlanması gereken ön koşulları gösterir. |
| `mb overdue` | Active rows with Due strictly before cutoff. Give calendar days late. Exclude Closed and Cancelled. Separate unknown dates.<br>Termini geçmiş açık işleri takvim günüyle verir. Tarihsizleri ayırır. |
| `mb waiting` | Who owes what? Reconcile correspondence, minutes, maker promises and linked actions. Show party, requested item, last contact, committed date and ID.<br>Muhatabı, beklenen yanıtı, son teması, tarihi ve kayıt numarasını gösterir. |
| `mb follow-up` | Sort open chasers by recorded follow-up date. Distinguish a proposed chase date from a contractual due date. Draft a reminder on request, never send or schedule it.<br>Takip tarihine göre sıralar. Hatırlatmayı yalnızca taslak olarak hazırlar. |
| `mb blockers` | Trace explicit links from affected work to unmet conditions. Cite source and release authority if documented.<br>Engelleri belgeli ön koşullara, kaynağa ve yetkiliye bağlar. |
| `mb lookahead 14` | Include cutoff through cutoff + 13 calendar days. For N days use + N minus one. This week runs from cutoff through Sunday, next week Monday through Sunday unless project calendar differs. This month ends at month end. Through delivery uses the stated delivery target with its basis. Show bounds and undated items separately. Never guess a delivery date.<br>Başlangıç dahil 14 gün gösterir. Proje takvimi ile tarihsiz işleri belirtir. Teslim tarihini tahmin etmez. |
| `mb missing` | Identify relevant missing evidence or coverage for the current phase.<br>İlgili aşamada eksik kapsamı veya kanıtı gösterir. |
| `mb my-tasks` | Separate explicit assignments to the user from role-relevant suggestions. Without identity show only the latter.<br>Kişiye atanan işleri görev önerilerinden ayırır. |
| `mb daily-update` | Prepare one batch of proposed changes from field notes as below.<br>Saha notlarından tek bir değişiklik taslağı hazırlar. |
| `mb end-day` | Prepare the shift handover as below.<br>Vardiya devir özetini hazırlar. |

For dependencies and gaps consult references/activities.md, selected vessel profiles and references/pre-delivery.md only as relevant. Compare against the approved scope, procedure, ITP and schedule. For example, before first start trace only applicable documented prerequisites to the equipment and test IDs. Distinguish confirmed failed checks, missing proof and suggested checks. Missing proof alone does not prove failure. Flag any documented hold pending evidence. Do not infer a critical path, create tasks from the catalog or authorize operations.

## Field notes and handover / Saha notları ve devir

Split a note into events. Keep original wording in the authorized source and cite its location. Match hull, equipment or space, event, date, attempt and source against existing records and this batch before assigning IDs. Repeated input adds nothing. Show one numbered preview with target, existing or provisional ID, change, evidence and uncertainties. Ask at most one blocking question. Leave ambiguous changes pending. Apply only explicitly authorized changes via log, rechecking for duplicates and conflicts before writing. Complete one memory handover per saved batch. Report any partial save. Never change a contractual baseline by inference.

Illustrative routing only, never live data:

- Main engine landed → 06, reported placement only. No automatic installation completion or milestone.
- Port ballast tank 2 coating inspection failed → link 07 and 09. Preserve failed attempt, flag missing finding in 11 where relevant. Do not issue an NCR.
- Recheck tomorrow → separate planned 09 attempt linked to the failure, no acceptance implied.
- Generator service engineer expected Friday → 13 reported visit, link applicable 10 test, flag confirmation pending.
- Revised delivery schedule still awaited → update existing 13 follow-up if found. Keep 01 unchanged.

“İkinci madde tamamlandı” refers only to a unique ID in the latest numbered list for this hull. If ambiguous ask which record. Treat completion as reported, Pending review without acceptance evidence. Do not close related work automatically.

“Bugünü kapatalım” or “Wrap up today” returns verified completions dated today, separately reported progress, new issues, open carryovers with IDs, owners and dates, and tomorrow's first priority with its reason. Separate undated open issues from newly raised ones. Never close work by ending a shift. Only an explicit save request with access invokes checkpoint. If the same batch already saved a handover, reuse it. Otherwise return a copyable draft marked unsaved, following core handover fields. No background monitoring or notifications.

## Weekly owner draft / Haftalık armatör taslağı

For `mb weekly` requests naming “owner report” or “armatör raporu”, use the owner draft. Leave ordinary weekly reviews unchanged. Show the source and data date for each section. Flag stale, missing, excluded, future and unassessed items. Group open questions once. Do not send the draft.

`mb weekly` içinde “armatör raporu” veya “owner report” istenirse armatör taslağını kullanın. Normal haftalık incelemeyi koruyun. Her bölümde kaynak ve veri tarihini verin. Eski, eksik, kapsam dışı, ileri tarihli ve değerlendirilemeyen kayıtları belirtin. Soruları tek seferde gruplayın. Taslağı göndermeyin.

**What does the owner see?** Run `python3 tools/owner_report.py NB-DEMO/nb-tracker NB-DEMO 2027-01-06`. English is the default. Use `--lang tr`, `--previous old.json` or separately authorized `--details risks,orders`. The draft limits each section to five entries plus a remainder. Default risk and order sections contain counts. Check identifiers and any requested free text for sensitive content before sharing.

**Armatör ne görür?** Varsayılan dil İngilizcedir. Türkçe için `--lang tr`, önceki blok raporu için `--previous old.json`, ayrıca yetkilendirilmiş ayrıntılar için `--details risks,orders` kullanın. Her bölümde beş kayıt ve kalan sayı gösterilir. Varsayılan risk ve sipariş bölümleri sayısaldır. Paylaşmadan önce kimlikleri ve istenen serbest metinleri gizlilik açısından inceleyin.

Without Python use the same rules. Take block scope, coverage and percentage-point differences from the block report, never as whole-ship progress. Include late and uncertain pairs, open class IDs from 03, milestones and inspections from 01 and 09 for the next 14 days after cutoff. Use the five-level thresholds in 00 and project settings. Count outstanding overdue orders from 04. Use only open 13 rows explicitly prefixed “Owner decision:” or “Armatör kararı:” in Decision or defect. Show the ID and due date only. Use DATA-SOURCES frequencies where available. No invented dates.

Python yoksa aynı kuralları uygulayın. Blok kapsamı, ölçüm oranı ve yüzde puan farkını blok raporundan alın. Bu tüm gemi ilerlemesi değildir. Geciken ve belirsiz çiftleri, 03 açık klas kayıtlarını, rapor gününden sonraki 14 gün için 01 kilometre taşlarını ve 09 muayenelerini gösterin. 00 ve proje ayarlarındaki beşli eşikleri kullanın. 04 kaydındaki verilmemiş gecikmiş siparişleri sayın. Yalnız 13 kaydında Decision or defect alanı “Owner decision:” veya “Armatör kararı:” ile başlayan açık işlerin kimliğini ve terminini gösterin. Varsa DATA-SOURCES sıklıklarını kullanın. Tarih uydurmayın.

Compare block IDs and tonnes per block in both progress and owner reports. A swap can change progress even when total tonnes stay constant. If an older JSON lacks `block_tonnes`, state that block tonnage changes could not be checked.

İlerleme ve armatör raporlarında blok kodlarını ve her bloğun tonajını karşılaştırın. Toplam tonaj aynı kalsa da tonajların yer değiştirmesi ilerlemeyi değiştirebilir. Eski JSON dosyasında `block_tonnes` yoksa blok tonajı değişiminin denetlenemediğini belirtin.

Recognize full IACS society names and Türk Loydu in register 03. Keep unknown authorities for review. Count open entries in 13 without a decision prefix. Hide their IDs and contents.

03 kaydında IACS üyesi klas kuruluşlarının tam adlarını ve Türk Loydu’nu tanıyın. Bilinmeyen kuruluşları kontrolde tutun. 13 kaydında karar öneki olmayan açık satırların yalnız sayısını verin. Kimlik ve içerik göstermeyin.

**How much changed this week?** Compare reported and accepted work separately. Use hull totals when both exist. Otherwise match block and stage codes with valid values in both reports. Weight the differences with current tonnes × current stage weight. Divide by the matched weight. Show its share of current applicable work. With missing tonnes, label the result “known-tonnage blocks only” and withhold the coverage percentage. If old pair data or overlap is missing, state that no change can be calculated.

**Bu hafta ne kadar ilerledik?** Bildirilen işi ve kabulü ayrı karşılaştırın. Her iki tekne toplamı varsa bunları kullanın. Aksi halde iki raporda da geçerli değeri olan blok ve kademe kodlarını eşleyin. Farkları güncel tonaj × güncel kademe ağırlığıyla çarpıp toplamı ortak ağırlığa bölün. Güncel uygulanabilir işteki ortak payı gösterin. Tonaj eksikse “yalnız tonajı bilinen bloklar” yazın ve kapsam yüzdesi vermeyin. Eski çift verisi veya ortak iş yoksa farkın hesaplanamadığını belirtin.

**NB-DEMO** · With B02/ST-03 unreported, the measurable result is 16.77 at 77.50% coverage. B01/ST-02 moving from 40 to 50 adds 1.94 percentage points on common scope. Label these figures in the owner draft. Count unfinished rows without any plan date by stage as unassessed. Exclude valid non-applicable rows. Group missing actual dates by stage and reason. Keep row details in JSON.

**NB-DEMO** · B02/ST-03 bildirilmemişse hesaplanabilen sonuç 16,77 ve kapsam %77,50 olur. B01/ST-02’nin 40’tan 50’ye çıkması ortak kapsamda +1,94 yüzde puan getirir. Armatör taslağında bu değerlerin kapsamını belirtin. Plan tarihi bulunmayan bitmemiş işleri kademeye göre sayın, gecikmenin değerlendirilemediğini yazın. Geçerli uygulanmaz işleri saymayın. Eksik gerçek tarihleri kademe ve nedene göre gruplayın. Satır ayrıntılarını JSON’da tutun.
