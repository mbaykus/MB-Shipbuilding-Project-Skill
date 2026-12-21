# Frequently asked questions · REV-09

[User guide](USER-GUIDE.md) · [Türkçe](SSS.md) · [Home](../README.md)

### 1. Do I need programming experience?

No. Ask “Show overdue class comments and owners.” Python is optional for offline profile previews.

### 2. What do I enter first?

Use the [guided intake](USER-GUIDE.md#guided-intake). P0 covers hull, folder and edit scope. Your role is optional. The prompt requests one answer per turn.

### 3. What if I do not know an answer?

Say “unknown” for TBD or “skip” to keep it pending. Explain N/A. Stay in draft mode with unresolved P0 items. Defer payment decisions until you have evidence.

### 4. Is P0 a safety classification?

No. These are intake priorities. Use the project quality plan for defect severity and delivery blockers.

### 5. Is engine boarding always a milestone?

Check the contract, payment schedule and approved programme. If only an activity, track it in 06. See [milestones](USER-GUIDE.md#milestones).

### 6. Can I turn off budget and procurement?

Persistent switches are unavailable. Ask “Exclude prices and purchasing details from this report.” Restrict file access separately. See [modules](USER-GUIDE.md#modules).

### 7. How can I add customs status?

Link a [supplementary table](USER-GUIDE.md#custom-fields) in 04 by PO ID. Specify allowed wording and request a consistency check. There is no enforced dropdown.

### 8. Can I combine profiles?

Yes. Try `profile preview 10 11`. Confirm common equipment boundaries before saving the full selection with `profile apply 10 11`.

### 9. Where is memory and how do I continue?

Look in the private nb-tracker/memory folder. Run checkpoint after manual edits and resume in the next session. Retain draft questions separately and ask to continue at the first pending answer.

### 10. Why is the skill or template missing?

Check that the assistant can read MB-Universal.txt or the full skill folder. If project instructions are not discovered automatically, point to SKILL.md directly.

### 11. How do I upgrade safely?

Back up the private project. Replace only the installed skill directory. Keep working records intact and run review.

### 12. Should project records go on public GitHub?

No. Keep private records outside the public repository. Check AI retention settings and sharing permissions. See [licensing](../LICENSING.md) and [safety](../DISCLAIMER.md).

### 13. Can I upload a partially completed workbook?

Yes. Use the [blank workbook](../templates/intake/MB-Form.xlsx). Flag unknowns and request a draft. No automatic import or access grant occurs.

### 14. Must I complete all 81 activities?

No. Ask “What comes next?” Only relevant records are reviewed.

### 15. Do I need a docking checklist for every project?

No. Ask “What blocks delivery?” A documented exclusion skips dock-only checks. Unknown scope is flagged once. Independent obligations still apply.

### 16. Can I switch from ChatGPT to Gemini or another assistant?

Yes. Bring the guide, a checkpoint and current records. [See the handover example](UNIVERSAL.md#english).

### 17. Do I need to pick a role?

No. Use ordinary language, combine jobs or request a one-off perspective. Use `role reset` to clear it.

### 18. Does my degree determine my project duties?

No. A naval architect can handle piping design or class surveys. State the actual assignment if useful. “Piping” alone is enough for a piping focus. No access or acceptance rights follow from these statements.

### 19. Is P0-03 required to start?

No. It is the first personalization input. Enter one sentence in Form!C7 or chat. A blank profile means general help. Excluding prices leaves relevant deadlines and critical obligations in scope. Use `role reset` to clear your preferences.

### 20. Can I mix languages?

Yes. Mixed Turkish-English prompts default to Turkish. Ask for English when required. See the [roadmap](../REV-PLAN.md) for planned features.

### 21. Do I need a file every day?

No. Enter work once in the [weekly plan](USER-GUIDE.md#weekly-plan). “What is on today?” reads it with accessible records. Reminders are drafts on request.

### 22. What happens to unfinished work and the original deadline?

Say “Carry the remaining work on WP-0001 into next week and save.” The original row and due date stay intact. Only the balance becomes the next target. In read-only chat save the proposed row yourself.

### 23. Do I need a settings file?

No. [Settings](USER-GUIDE.md#settings) reuse available information. “Use English for this report” creates no permanent entry. Personal choices stay out of shared files.

### 24. How do reset and undo differ?

Reset removes a selected override and uses the inherited value. Undo reverses a recorded change unless later edits conflict. Both retain history.

### 25. Is engine boarding always a milestone?

No. [Preview the impact](USER-GUIDE.md#milestones) against the contract, payments and approved schedule. Where discretionary, track boarding as an activity in 06.

### 26. Does changing a selection erase dates?

No. Existing IDs and dates remain traceable and the activity stays tracked. Repeating the same choice adds no duplicate entry.
