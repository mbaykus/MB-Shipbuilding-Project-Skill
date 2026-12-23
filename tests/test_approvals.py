from datetime import date
import re
import sys
import unittest
from tools.build_universal import ROOT, SKILL, build

sys.path.insert(0, str(SKILL))
from approval_checks import age, assess


def step(key, party="Class", **extra):
    return dict(id=key, party=party, authority_ref="ITP 4", revision="03",
                applies=True, action="release", point="H", **extra)


def decision(key, **changes):
    return dict(dict(step=key, date=date(2027, 6, 10), revision="03", signer="Class",
                     action="release", outcome="accepted", conditions_open=False,
                     reference="Signed report 17"), **changes)


class Approvals(unittest.TestCase):
    def test_clocks(self):
        now = date(2027, 6, 14)
        self.assertEqual(age(now, date(2027, 6, 2), date(2027, 6, 10)), (12, 4))
        self.assertEqual(age(now, now, now), (0, 0))
        self.assertEqual(age(now), (None, None))
        with self.assertRaises(ValueError):
            age(now, date(2027, 6, 15))

    def test_hold(self):
        self.assertEqual(assess([step("A")])["A"], "awaiting release")
        for change in (dict(reference="TBD"), dict(revision="02"), dict(step="B"),
                       dict(action="attendance"), dict(conditions_open=True),
                       dict(outcome="failed"), dict(signer="Owner")):
            with self.subTest(change=change):
                self.assertNotEqual(assess([step("A", decision=decision("A", **change))])["A"],
                                    "documented")

    def test_parallel_and_order(self):
        a = step("A", decision=decision("A"))
        b = step("B", party="Owner")
        c = step("C", after=["A", "B"], decision=decision("C"))
        self.assertEqual(assess([c, b, a])["C"], "predecessor pending")
        b["decision"] = decision("B", signer="Owner")
        self.assertEqual(assess([c, a, b])["C"], "documented")
        c["decision"]["date"] = date(2027, 6, 9)
        self.assertEqual(assess([a, b, c])["C"], "unverified")

    def test_conditions_and_invalid_links(self):
        a = step("A")
        a["applies"] = False
        self.assertEqual(assess([a])["A"], "unverified")
        a["exclusion_ref"] = "ITP 2.3"
        self.assertEqual(assess([a])["A"], "excluded")
        for rows in ([a, a], [step("B", after=["A"])],
                     [step("A", after=["B"]), step("B", after=["A"])]):
            with self.assertRaises(ValueError):
                assess(rows)

    def test_delegation(self):
        grant = dict(principal="Class", delegate="Deputy", step="A", revoked=False,
                     start=date(2027, 6, 1), end=date(2027, 6, 10), reference="D-01")
        a = step("A", decision=decision("A", signer="Deputy"), delegation=grant)
        self.assertEqual(assess([a])["A"], "documented")
        for change in (dict(end=date(2027, 6, 9)), dict(revoked=True), dict(step="B"),
                       dict(reference=""), dict(principal="Yard")):
            a["delegation"] = dict(grant, **change)
            self.assertEqual(assess([a])["A"], "unverified")

    def test_portable_workflows(self):
        ref = (SKILL / "references/approvals.md").read_text(encoding="utf-8")
        self.assertIn(ref.strip(), build())
        rows = re.findall(r"^\| WF-(\d+) \| [^|]+ \| ([\d, ]+) \|", ref, re.M)
        self.assertEqual([int(i) for i, _ in rows], list(range(1, 21)))
        self.assertTrue(all(0 <= int(r) <= 13 for _, regs in rows for r in regs.split(",")))
        matrix = (ROOT / "templates/approvals/APPROVAL-MATRIX.md").read_text(encoding="utf-8")
        self.assertIn(matrix.strip(), build())
        self.assertIn("Hull / Tekne** — TBD", matrix)
        tables = [l.strip("|").split("|") for l in matrix.splitlines() if l.startswith("|")]
        self.assertEqual(list(map(len, tables)), [12]*3 + [6]*3)
        for row in tables[2::3]:
            self.assertFalse(any(x.strip() for x in row))

    def test_commands(self):
        core = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        ref = (SKILL / "references/approvals.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/USER-GUIDE.md").read_text(encoding="utf-8")
        for command in ("workflow", "workflow preview", "workflow apply", "approval matrix",
                        "approvals", "approvals overdue", "approvals mine", "approval history",
                        "hold points", "inspection request", "release check", "closure check"):
            self.assertIn(f"`mb {command}`", core)
            self.assertIn(f"| `mb {command}` |", ref)
            self.assertEqual(guide.count(f"| `mb {command}` |"), 2)

    def test_hold_aliases_across_reviews(self):
        from tools.risks import hold_point
        for point in ('H','HP','Hold',' Hold  Point ','Bekleme noktası','BEKLEME NOKTASI'):
            self.assertTrue(hold_point({'Point type':point}))
            row=dict(step('X'),point=point,action='inspect')
            self.assertEqual(assess([row])['X'],'awaiting release')
            row['decision']=decision('X',action='inspect')
            self.assertEqual(assess([row])['X'],'pending')
            row.update(action='release',decision=decision('X'))
            self.assertEqual(assess([row])['X'],'documented')

    def test_placeholder_evidence(self):
        for marker in ('-', 'TBD', 'Pending','Bekleniyor','BEKLENİYOR','—','Onay bekliyor'):
            self.assertEqual(assess([step('X',decision=decision('X',reference=marker))])['X'],'unverified')
            self.assertEqual(assess([dict(id='X',applies=False,exclusion_ref=marker)])['X'],'unverified')

    def test_exclusion_does_not_waive_ancestors(self):
        a=step('A')
        b=dict(id='B',after=['A'],applies=False,exclusion_ref='Scope 7')
        c=step('C',after=['B'],decision=decision('C'))
        self.assertEqual(assess([c,b,a])['C'],'predecessor pending')
        a['decision']=decision('A')
        self.assertEqual(assess([c,b,a])['C'],'documented')
