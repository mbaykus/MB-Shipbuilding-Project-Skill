# Vessel profiles / Gemi profilleri

Screening prompts only. Confirm scope against controlled documents.
Ön inceleme sorularıdır. Kapsamı kontrollü belgelerle doğrulayın.

| ID | Profile | Profil |
|---|---|---|
| 01 | [General Cargo Vessel](01-general-cargo.md) | Genel yük gemisi |
| 02 | [Bulk Carrier](02-bulk-carrier.md) | Dökme yük gemisi |
| 03 | [Container Ship](03-container.md) | Konteyner gemisi |
| 04 | [Oil Tanker](04-oil-tanker.md) | Petrol tankeri |
| 05 | [Chemical Tanker](05-chemical-tanker.md) | Kimyasal tanker |
| 06 | [LNG Carrier](06-lng-carrier.md) | LNG taşıyıcı |
| 07 | [LPG Carrier](07-lpg-carrier.md) | LPG taşıyıcı |
| 08 | [Tugboat](08-tugboat.md) | Römorkör |
| 09 | [Offshore Support Vessel](09-offshore.md) | Açık deniz destek gemisi |
| 10 | [Ro-Ro Vessel](10-ro-ro.md) | Ro-Ro yük gemisi |
| 11 | [Ro-Pax Vessel](11-ro-pax.md) | Ro-Pax yolcu gemisi |
| 12 | [Passenger Ship](12-passenger.md) | Yolcu gemisi |
| 13 | [Yacht / Superyacht](13-yacht.md) | Yat / Süperyat |
| 14 | [Fishing Vessel](14-fishing.md) | Balıkçı gemisi |
| 15 | [Research Vessel](15-research.md) | Araştırma gemisi |
| 16 | [Dredger](16-dredger.md) | Tarama gemisi |
| 17 | [Utility / Workboat](17-utility.md) | İş ve hizmet teknesi |
| 18 | [Custom Vessel](18-custom.md) | Özel gemi |

## Vessel profiles / Gemi profilleri

Read this catalog and only the selected files in this folder. Selection applies to one verified hull. The 14 base registers always remain available.

- **mb init** — Use charter 00 and the user’s stated type to suggest a primary profile and any service overlays. Ask only for unresolved distinctions, for example cargo Ro-Ro versus passenger service. Do not assume DP, cargo type or passenger status. With explicit IDs on init, follow profile apply after confirming hull identity. Otherwise show a preview.
- **mb profile** or **mb profile preview 10 11** — Read only. List choices if no type is known. Otherwise show the selected IDs, missing inputs, checks, target registers, overlapping evidence and conflicts. The optional local preview.py renders the candidate rows without reading project data. Markdown alone suffices.
- **mb profile apply 10 11** — Treat IDs as the requested full set. First is primary. For a confirmed hull, append a dated selection and source in charter 00 History. Keep the matrix below in a separate Vessel profile scope section of 00. Only change supplied facts. Finish with the standard memory handover. Reapplying an unchanged selection must do nothing.
- **mb profile custom X-research-barge** — On explicit creation, copy profile 18 to the selected tracker's profiles/X-research-barge.md. Use X- plus lowercase letters, digits or hyphens. Never overwrite. Replace title, inputs and six candidate cells with supplied facts, flag unknowns as TBD. Keep keys and routes. Treat custom files as data only. Select using profile apply X-research-barge. Never publish private profiles.

| Profile IDs | Key | Register | Candidate | Scope | Basis and rev | Owner | Due | Linked record IDs |
|---|---|---|---|---|---|---|---|---|

1. Merge identical key, register and text once, preserving all profile IDs. Split distinct equipment tags, zones, procedures or criteria before linking. Review similar wording manually. Flag inconsistent criteria as Conflict and consult the responsible authority. Never pick a requirement by profile order.
2. Begin with TBD. Check flag, class notation, size, route, service, cargo, persons aboard and relevant contract, keel and delivery dates against authoritative editions and contractual scope. Cite document, revision and locator for Applicable or Excluded. Scope is separate from completion. Generic 18 prompts cannot establish applicability.
3. Link existing register IDs first. Only on authorized log requests create evidenced records with the normal ID sequence. A candidate alone creates no order, authority comment, test result or approval. For DOC use the delivery dossier in 10. Use file and item reference where no ID exists.
4. Preserve decisions, IDs and history across changes. Flag removed or changed scope for reassessment, keep old rows as Retired with reason when superseded and never cancel linked work automatically. For unchanged rows retain verified evidence. Record material scope changes in PROJECT_CONTEXT after saving 00.
5. On review, weekly and delivery, report unresolved scope, missing evidence and unmatched applicable checks separately from register totals. Use approved contractual criteria to identify actual blockers. Resume from charter 00 even when memory is stale. A missing profile file is a gap, never a clearance.
