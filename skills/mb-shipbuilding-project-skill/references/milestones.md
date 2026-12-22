# Project milestones / Projeye özel kilometre taşları

Use plain Turkish or English for one verified hull. A project milestone is a selected event. A discipline activity remains in its own register even when its result is tracked as a milestone. A selection alone never establishes a contract obligation, payment entitlement, baseline or acceptance.

## Requests / İstekler

| Intent | Behavior |
|---|---|
| `mb milestones` | Read only. Show applicable milestones by ID with baseline, forecast, actual and variance where supported. Separate binding items, project choices and unresolved checks. Show activity-only choices on request.<br>Onaylı, projeye özel ve kontrol bekleyen kilometre taşlarını tarih ve sapmalarıyla gösterir. |
| `mb milestones preview` | Draft a single before/after comparison for new or changed choices. No writes.<br>Kayıt yapmadan mevcut ve önerilen durumu karşılaştırır. |
| `mb milestones impact` | Read only. Trace one event to obligations, payment references, predecessors, successors, discipline work, acceptance evidence and unresolved checks.<br>Ödeme, sözleşme, öncül ve ardıl işler ile kabul kanıtlarını inceler. |
| `mb milestones apply` | Apply the explicitly authorized, unchanged preview using log. With no reviewed preview show it first. Never use a greeting, attachment or forecast as approval.<br>Yalnızca gözden geçirilmiş, değişmemiş ve yetki verilmiş önizlemeyi uygular. |
| `mb milestones history` | Read only. Trace a choice and its changes by event or ID from 01 History. Report missing history.<br>01 geçmişindeki değişiklikleri olay veya numaraya göre izler. |

“Show only FAT in this report” is a temporary view. Never save it as scope. Keep critical alerts visible. Treat an Excel Olaylar entry, catalog activity, vessel profile or field note as a candidate. Do not ask users to classify the whole activity catalog.

## Resolve once per event / Olay bazında inceleme

1. Check charter 00, hull and access. Read 01 including the optional Selection table, source discipline and relevant linked rows. Match by hull, equipment tag or location, precise event and occurrence. Distinguish test attempts, split shipments and sister engines. A changed date or translated label alone does not create another event. Reuse a unique existing ID, including a prior selection. On ambiguity leave the affected item pending and ask at most one blocking question.
2. Check applicable contract clauses and amendments, approved schedule revision, payment schedule and 12, decisions in 13, and relevant class, flag, safety and acceptance requirements. Trace outgoing and incoming references, including dependent dates, weekly work and predecessors in 01. Cite IDs and document locators. Mask restricted commercial figures. Never infer clearance from an empty register, a missing clause or an excluded module.
3. For each event use the most restrictive applicable result below. Preserve existing obligations and dates even when the user calls them optional. A documented non-applicable source with reason can be excluded. If evidence conflicts, preserve the stricter known protection and flag the conflict.

| Check | Effect on a project selection |
|---|---|
| Protected | A binding event, approved baseline, payment trigger, unresolved dependency that requires the milestone, or required release stays visible. Block demotion and destructive edits. Cite the controlling reference and route any formal change to the authorized process. |
| Pending | Missing, stale or conflicting evidence prevents clearance. Keep the existing treatment and draft the change only. Name the specific missing evidence. |
| Clear | Evidence establishes the event is discretionary and affected links remain valid. Allow the reviewed project choice within write authority. |

4. Show one compact preview before changing data. Use “Olay · Mevcut → Önerilen · Etki ve kaynak · Sonuç”. Give totals for additions, retained items, activity-only choices and blocked or pending changes. Explain how existing dates, IDs and commitments are affected. Never invent a revised delivery date or critical path. For a mixed batch identify the eligible subset and obtain one explicit instruction covering that subset. Never silently apply part of a requested batch.

## Save in the existing tracker / Mevcut dosyaya kayıt

Use the optional Selection table in 01. Older trackers without it work unchanged. Append only that section from the master on the first authorized choice. Never replace the tracker. No additional file or questionnaire. Use the discipline record ID as Event key where unique, otherwise a stable equipment and event reference with occurrence. Reuse the same key on later edits. Keep one selection row per event. Include source revision and locator, applicable links and approval reference in Basis. Do not count this table as work.

- **Milestone** — Keep the discipline row. Reuse the matching MS ID or create one main row with the next unused MS number. Preserve acceptance criterion, owner, related IDs, evidence and separate date fields. Use TBD for unknowns. Keep the baseline unknown unless an approved basis exists. Never mark completion based on selection. Link both sides only within authorized scope.
- **Activity** — Keep the work in its discipline. Create no new MS row. For an existing discretionary MS, retain its ID, history, evidence, dates and status. Set selection to Activity and keep the MS link for traceability. This is a scope choice, never a cancellation. Re-selecting Milestone reuses the linked row after a fresh check. Closed or Cancelled records remain historical and cannot be reopened by selection.
- **Existing trackers** — An MS with no selection retains its original treatment. In all reports, resume, daily, weekly and calculations, exclude verified discretionary Activity rows from current milestone counts and milestone variance only. Continue discipline tracking, open actions, deadlines and contractual warnings. Never count a linked activity and milestone twice as completed work. Recheck current protections before filtering. On new obligations, duplicate keys, orphan links or uncertainty, surface the affected item and flag it for review. Never silently suppress it or change the stored choice.

Before apply, re-read the relevant rows and sources. If the preview changed, show the revised impact instead of writing. Reject contradictory selections for the same event. An identical retry makes no change, including to history and memory. For each change preserve before, after, date, editor, reason and source in 01 History under the Event key and MS ID. Follow core log rules for linked records, verify all saved references, report partial writes and complete one handover. Without access provide copyable draft rows with provisional IDs and say nothing was saved.

## Example only / Kurgusal örnek

| Event | Discipline | Requested selection | Evidence to check |
|---|---|---|---|
| Factory acceptance test / Ana makine FAT | 04 | Milestone | FAT report and acceptance criteria |
| Yard receipt / Tersaneye teslim | 04 | Milestone | Goods receipt, not vessel delivery |
| Engine boarding / Gemiye alınma | 06 | Activity | Lifting or placement record |
| First start / İlk çalıştırma | 10 | Milestone | Signed test protocol |

With all four choices cleared and a new tracker, preview three milestones and one activity. If boarding triggers an instalment, preserve its obligation and show the payment reference. If the schedule is unavailable, report the missing check. No case authorizes a payment or operation.
