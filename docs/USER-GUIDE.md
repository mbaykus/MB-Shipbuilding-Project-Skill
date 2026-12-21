# MB Shipbuilding Project Skill · User guide

[Türkçe](KULLANIM-KILAVUZU.md) · [FAQ](FAQ.md) · [Home](../README.md)

REV-09 · v1.9.0 includes Excel intake. Examples are fictional. Start in a disposable project. Use “show a draft only” to avoid edits.

[Start in any AI assistant](UNIVERSAL.md#english) · [Single text attachment](../MB-Universal.txt)

Use ordinary text in ChatGPT, Gemini, Claude or another assistant. The examples work without a prefix. In read-only chats all write requests produce drafts. The write column assumes authorized workspace access.

## P0-03 · Personalize the answer

> Which party do you represent on this project and what work do you cover?

For tailored work, the assistant checks known context before asking this once. Type a single sentence in chat or Form!C7. The profile sets priorities without changing project requirements. Leave C7 blank for general help. The summary counts this as skipped. Existing workbooks remain usable.

“I cover machinery and piping for the owner. Exclude commercial detail.” Expect inspection evidence and open tests before budget questions. Critical delivery dependencies stay visible without prices. “Include payment dates but keep amounts hidden” narrows the exclusion. Use `role` to check it or `role reset` to clear all preferences for this conversation.

Say “I’m a pipe fitter. What needs attention?” or use your own P0-03 in the Excel form. No selection is required. [Role examples](../skills/mb-shipbuilding-project-skill/references/roles.md) cover both duties and disciplines. Use your own wording or combine duties.

Your profession, organization, project roles and disciplines are independent. Use one sentence in chat or in the existing P0-03 cell. No extra fields are required.

- “I am a naval architect.” General help. No assumed stability or approval work.
- “I am a naval architect working as a class surveyor.” Review assigned survey evidence and open class items.
- “I represent the yard as production engineer for piping.” Prioritize pipe work and dependencies without adding machinery installation.
- “I also coordinate commissioning.” Add that duty. “I no longer coordinate commissioning” removes it.

Use `role` to check the interpretation. Corrections apply in this conversation. Existing single labels still work.

| Example | Result |
|---|---|
| `role` | Show current perspective |
| `role commissioning engineer` | Prioritize test prerequisites in this conversation |
| `weekly as planner for this report only` | Emphasize dates and dependencies once |
| `role reset` | Restore general answers |

A role changes emphasis only. Access and approval rights stay unchanged. Ask for a personal handover when switching tools.

## Report language

“Review open NCRs in English” selects English. Mixed Turkish-English requests default to Turkish while retaining equipment IDs, units and accepted abbreviations. Use `python3 skills/mb-shipbuilding-project-skill/preview.py 08 --lang en` for the English offline preview. Custom text remains as supplied. Ask “Show the [software roadmap](../REV-PLAN.md)” for the current and proposed revisions.

## Commands

Start with “What comes next?” The [81 activities](../skills/mb-shipbuilding-project-skill/references/activities.md) are a reference. Skip the workbook and guided intake unless helpful. Replace sample IDs, paths and dates. “Draft only” prevents edits.

| Example request | Purpose and expected result | Writes |
|---|---|---|
| `init from /data/templates/nb-tracker for NB-DEMO` | Copy missing registers into a new project | Tracker |
| `profile` | List types or preview the known type | No |
| `profile preview 10 11` | Show combined Ro-Ro and Ro-Pax candidates | No |
| `profile apply 10 11` | Save complete profile selection, primary first | 00 and memory |
| `profile custom X-barge` | Create a private barge template | profiles/ |
| `log Add CL-17 item 4 to 03, owner Design, due 2027-06-10` | Record a class comment and return its ID | 03 and memory |
| `review as of 2027-06-11` | Find overdue work, conflicts and missing evidence | No |
| `review activities after launch` | Match actual status to candidate next actions | No |
| `weekly 2027-06-05 to 2027-06-11` | Summarize the week and lookahead (default 14 days) | No |
| `delivery as of 2027-12-01` | Separate blockers, carryovers and missing proof | No |
| `checkpoint after manual edits` | Save an evidence-based handover | Memory |
| `resume engine delivery` | Recover the last decision and next step | No |

Authorized writes respect hull checks and handover settings. Optional terminal tool from repository root: `python3 skills/mb-shipbuilding-project-skill/preview.py 10 11` prints a read-only table. Append `--custom /private/X-barge.md` to include a local profile.

## Before delivery

Ask “What blocks delivery?” or use `delivery`. No extra form. The [review](../skills/mb-shipbuilding-project-skill/references/pre-delivery.md) checks applicable evidence. A failed test linked to an NCR is one issue. A missing report alone is a gap. Only authorized personnel release work.

Optional read-only shortcuts work as plain text. Use only the one you need.

| Example | Result |
|---|---|
| `pre-delivery as of 2027-12-01` | Same full review as delivery, with blockers and next actions |
| `final-docking before trials` | Compare planned sequence and dock slot with requirements |
| `docking-checklist open work only` | Return outstanding dock work and attendance records |
| `underwater-inspection stern gear` | Trace seal and propeller findings to evidence |
| `final-painting port side` | Compare coating and immersion records with approved limits |
| `undocking-review open holds` | List missing signed releases and relevant afloat checks |
| `cosmetic-review crew cabins` | List damage, cleanup and handover gaps |

Example: “No final dock is planned. What proof is missing?” Expect the relevant contract reference or accepted alternative to be checked first. No plan alone cannot establish an exemption.

## Excel intake

Use the Turkish [blank workbook](../templates/intake/MB-Form.xlsx) for each hull. The [example](../templates/intake/MB-Ornek.xlsx) is fictional. In Form enter answers in C, status in D and source or reason in E. Select Bildirildi for supplied answers, Bilinmiyor for unknowns, Beklemede to defer or Uygulanmaz with justification where allowed. In Olaylar distinguish milestones (Kilometre taşı) from activities (Faaliyet) and indicate payment links separately. Başlangıç summarizes the 20 questions only.

Upload the saved copy to an authorized private session with spreadsheet support. Ask “Review my intake, show conflicts and ask only unanswered questions one by one from P0. Show a draft before saving.” If the agent cannot read Excel, paste both input tables. Keep business records out of public GitHub.

## Installation

For chat, attach MB-Universal.txt and ask your question. For workspace agents, extract the [release](https://github.com/mbaykus/mb-shipbuilding-project-skill/releases), open the project and reference skills/mb-shipbuilding-project-skill/SKILL.md. Copy templates/nb-tracker into a private directory for each hull. Check files 00–13, complete charter 00 and try `profile preview 08` for a tug. Use `profile apply 08` only to save the confirmed selection. See the [profile catalog](../skills/mb-shipbuilding-project-skill/vessel-profiles/README.md).

## Guided intake

Use this prompt after installation. This is a conversation pattern. The software does not enforce these priorities. P0 covers safe identification before saving. P0-03 takes priority for personalization. A blank profile allows general help. P1 is required before relying on the relevant project decision. P2 is needed for the specific calculation or task. P3 is optional. These levels concern missing inputs, not defect severity.

> Work in draft mode. Use the intake table below. Read only permitted sources. Show confirmed answers and their references once. Reuse my P0-03 answer. Ask it once only when needed. Skip unrelated topics and ask only one relevant question at a time. Give one example and explain what depends on it. Never copy example values. Accept “unknown” as TBD, “skip” as pending and N/A only with a reason. Verify hull, workspace and write scope before editing. Keep working on independent drafts. Ask about each milestone separately, including whether it affects payments. After each tier show answers, evidence and gaps. At the end show a proposed diff by file. Save only explicitly authorized changes after I say “save”. Respect draft-only scope until I change it.

Copy the table with the prompt if your agent cannot read this guide. Replace 03 with the register for the current task.

| Level | Question | Example | Target | Risk if missing |
|---|---|---|---|---|
| P0 | What is the hull ID? | NB-DEMO | 00 | Writing to the wrong hull |
| P0 | Which tracker is in scope? | NB-DEMO/nb-tracker | Oturum / Session | Editing master templates |
| P0 | Which party do you represent on this project and what work do you cover? | Piping for the owner | Session | General help |
| P0 | Which files may be edited? | Yalnız taslak / Draft only | Oturum / Session | Unauthorized edits |
| P1 | What type of vessel is this? | ASD tug | 00 | Wrong profile |
| P1 | Which contract revision governs? | C-01 Rev B §8 | 00 | Obligations unknown |
| P1 | Which specification governs? | TS-01 Rev C | 00 | Scope unknown |
| P1 | Which flag state applies? | Türkiye | 00 | Incomplete flag review |
| P1 | Which class society applies? | Türk Loydu | 00 | Incomplete class review |
| P1 | What is the approved delivery date? | 2027-12-15 | 00, 01 | No delivery variance |
| P1 | Which schedule is approved? | PLN-01 Rev 2 | 00, 01 | Unverified baseline |
| P1 | Who accepts this milestone? | Armatör PM / Owner PM | 00 | Acceptance pending |
| P1 | Which event triggers payment? | FAT, C-01 §8.2 | 01, 12 | Payment impact unknown |
| P2 | Who owns this task? | Tasarım / Design | 03 | Missing owner |
| P2 | When is it due? | 2027-06-10 | 03 | Unknown lateness |
| P2 | Which document supports it? | CL-17 Rev A §4 | 03 | Evidence missing |
| P2 | Which time zone applies? | Europe/Istanbul | 00 | Cutoff unclear |
| P2 | What is the budget currency? | EUR | 00, 12 | No aggregation |
| P3 | Which report language? | Türkçe / Turkish | Oturum / Session | Language unspecified |
| P3 | Which sections should appear? | QA, Engineering | Oturum / Session | Filter unspecified |

**Example exchange** — Agent asks “Is engine boarding a milestone?” You answer “No, track it as an activity.” Agent then asks “Does the contract link a payment to boarding?” You answer “Unknown.” Keep the payment check pending, request the payment schedule and retain the activity. Never treat silence as a waiver.

Track progress with one line per question, e.g. `P1 | Payment trigger | TBD | Missing schedule | Commercial team | Pending`. Resume by supplying this list and asking for the first pending item.

## First record

> Log a class comment in 03 for NB-DEMO. CL-17 Rev A item 4 requests the revised main engine foundation drawing. Owner Design, due 2027-06-10. No acceptance yet.

Run `review as of 2027-06-11`. Expect one day overdue if still open. Use the assigned TQ ID to link the drawing. Preserve the reply and obtain acceptance evidence before closure.

## Milestones

> Keep engine boarding as an activity. Track factory acceptance testing (FAT), arrival at the yard and first start as milestones. Check contract and payment conflicts before drafting. Do not edit yet.

| Event | Registers | Example evidence |
|---|---|---|
| Engine FAT | 01, 04 | Signed FAT report |
| Yard receipt | 01, 04 | Receipt note |
| Boarding | 06 | Placement record |
| First start | 01, 10 | Test protocol |

Preserve any payment obligation. Without the agreement the conflict check remains pending. After verification, ask “Add only the three selected milestones to 01, keep boarding in 06, avoid duplicates and show changes.” For manual edits use one row per event. Keep approved baseline, forecast and actual dates separate. Update History.

Store hull-specific choices in the optional Selection table of 01. If an older tracker lacks it, the first authorized save appends only this section. Selection rows do not count as work.

| Command | Request | Result |
|---|---|---|
| `milestones` | Show this hull’s milestones. | Binding and discretionary events, dates and supported variance |
| `milestones preview` | Preview tracking boarding as an activity. | Current and proposed treatment side by side |
| `milestones impact` | Which payments and successors depend on MS-0003? | Linked clauses, records and missing evidence |
| `milestones apply` | Save the three eligible choices in the preview. | Saves only the authorized subset after rechecking current evidence |
| `milestones history` | How was MS-0003 tracked previously? | Previous choices, reasons and sources |

Only `milestones apply` can write. Without access expect a copyable draft. “Show only FAT in this report” never changes project scope.

**Fictional check** — For an eligible boarding event a selection row could read `SYS-0007 | Engine boarding | Activity | N/A | Decision K-04, schedule R3`. Keep any existing MS-0003 instead of N/A. If payment clause 5 ties boarding to an instalment, block demotion. If the payment schedule is missing, keep the decision pending. To restore milestone tracking preview the same event and reuse its original ID.

## Modules

> I represent the owner on site. Exclude budget and purchasing details from this weekly report. Show quality, engineering, production and commissioning. Mention delivery blockers without prices. Do not edit records.

Check that costs and PO details are absent. To restore dates, ask “Include purchasing deadlines again while keeping prices hidden.” Permanent module switches are planned. A report filter does not restrict file access. Retain 04 and 12 and share only authorized data.

## Custom fields

> Draft a separate table in 04 linked by PO ID. Include origin, Incoterms and customs status. Allow Pending, Processing and Cleared. Preserve the main table.

| PO ID | Origin | Incoterms rule, place and edition | Customs | Evidence |
|---|---|---|---|---|
| PO-0025 | TBD | TBD | Pending | TBD |

Replace the fictional ID. Add line number for multi-line orders. Paste the table into your working copy or explicitly request saving it. Ask “List unknown PO IDs and customs values outside the three choices. Do not edit.” Plain Markdown does not enforce dropdowns or types. Managed custom fields are planned.

## Handover

Use `log` to update records and `review` to check them. Ask “Run weekly for 2027-06-05 through 2027-06-11. Show owners and due dates for the next 14 days.” Use `delivery` to review blockers. These reports are read-only. Run `checkpoint` after manual edits to save memory. In a new session use `resume` to verify the hull and next action. Closing the app does not save a handover. Compare with private backups before correcting records and retain history.

[FAQ](FAQ.md) · [Safety](../DISCLAIMER.md)

## Weekly plan

Copy the [blank plan](../templates/weekly/HAFTALIK-PLAN.md) once to the hull's private `nb-tracker/` and set the hull header, or say “Create and save this hull's weekly plan.” Keep all weeks in one file. No daily file is needed. In read-only chat copy draft rows to your private plan and supply the latest copy next session.

### First week example

1. “Add 10 engine room pipe circuit pressure tests for the week of 2027-06-07. Piping team, due June 11. Save to the weekly plan.”
2. “June 9 site note for WP-0001 reports 6 circuits tested in total this week. Save to the plan only.”
3. “June 10 site note reports 2 more circuits tested. Update the plan and show the balance.”

| Week start | ID | Work and location | Owner | Due | Target | Actual | Status | Next step | Source |
|---|---|---|---|---|---|---|---|---|---|
| 2027-06-07 | WP-0001 | Engine room pressure tests | Piping team | 2027-06-11 | 10 circuits | 8 circuits | In progress | Test 2 circuits | June 9 and 10 site notes |

“Carry the balance into the week of June 14 and save.” The original row stays at 8. The new row keeps the ID and deadline, with target 2 and actual unknown. Testing alone does not establish acceptance.

For manual entry fill in the week start, ID and work. Use TBD for unknowns and record edits with sources in History. Upload the file and ask “Compare planned and actual work this week.” Check the hull and matching rows before import.

### Requests and examples

The first two requests can update the plan with explicit save instructions and access. The remaining views are read-only. You can separately request a handover save.

| Request | Example | Result |
|---|---|---|
| `weekly-plan` | Add two tank coating inspections this week and save. | Target, actual, balance and constraints |
| `daily-update` | Two more circuits tested today for WP-0001. | One proposed batch |
| `daily` | Good morning, I cover piping. | All critical alerts and up to three next actions |
| `today` | Which tests are scheduled today? | Today's work and separate overdue alerts |
| `tomorrow` | What do we need for tomorrow's first start? | Tomorrow's work and documented prerequisites |
| `overdue` | What is late? | Days late for active items |
| `waiting` | Who owes me a reply? | Party, deliverable, date and ID |
| `follow-up` | Draft a reminder to the yard for the schedule. | Chase date and unsent draft |
| `blockers` | What is holding up launch? | Documented constraints and linked work |
| `lookahead 14` | Show the next 14 days. | Today plus 13 days, undated items separate |
| `missing` | Which coating records are missing for final docking? | Evidence gaps and verified findings |
| `my-tasks` | What is assigned to me? | Assignments separate from role suggestions |
| `end-day` | Wrap up today. | Completions, new issues, carryovers and tomorrow's first priority |
| `weekly` | Prepare the weekly report. | Period report with plan versus actual |

Quick is the default. Standard adds pending replies and Detailed includes dependencies and sources. Try “Port ballast tank 2 failed coating inspection. Recheck tomorrow.” The failed attempt stays on record and the recheck is proposed separately. No automatic NCR is issued.

## Settings

Start without a form. “I cover piping for the owner. We work half days on Saturdays. Use English for weekly reports.” To persist shared values say “Save Saturday half days and English weekly reports in project settings.” Other working days remain unknown.

| Command | Example | Result |
|---|---|---|
| `settings` | Show my settings and their sources. | Effective values and optional copyable export |
| `settings project` | Show this hull's shared settings. | Project view without personal choices |
| `settings personal` | What preferences apply in this chat? | Private choices and duration |
| `settings explain` | Why is the weekly report in English? | Winning source and any exception |
| `settings history` | Did the reporting day change this month? | Dates, sources and previous values |
| `settings update` | Save a 21-day lookahead for this project. | Updates future views with permission |
| `settings reset` | Reset the project's weekly language and save. | Removes that override and shows the inherited language |
| `settings undo` | Undo project change SET-0002 and save. | Restores previous overrides in a new entry if no conflict exists |

The first five are read-only. The last three require an explicit save request and write access for project edits. The first save creates private `nb-tracker/PROJECT-SETTINGS.md` from the [blank template](../templates/settings/PROJECT-SETTINGS.md). In read-only chat copy the draft to your working file and supply it next session.

### One report in Turkish

Suppose the company uses Turkish and this hull's weekly reports use English. “Use Turkish for this report only” leaves the next weekly report in English. “Keep answers brief for this chat” expires with the session.

Defaults apply in order from general to vessel type, company, project and personal view. One-off choices apply to the requested output only. Personal views preserve shared delivery obligations. Role and exclusions stay in chat. Request a private copyable summary if private storage is unavailable.

For example, `weekly_language` can be `en` and `lookahead_days` can be `21`. Starting June 1, the view includes June 21. An explicit `lookahead 14` ends June 14 for that request only. A report day never triggers automatic delivery.
