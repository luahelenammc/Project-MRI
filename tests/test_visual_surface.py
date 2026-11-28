from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "web" / "index.html").read_text(encoding="utf-8")


class VisualSurfaceContractTest(unittest.TestCase):
    def test_case_trail_keeps_evidence_authority_and_review_distinct(self) -> None:
        self.assertIn('"Case trail"', HTML)
        self.assertIn('label for="case-select"', HTML)
        self.assertIn('aria-label="Evidence to portable output path"', HTML)
        self.assertIn("evidence-linked authority candidates", HTML.lower())
        self.assertIn("No typed object is directly linked", HTML)
        self.assertIn("does not infer causal relationships", HTML)
        self.assertIn("mutation_applied: ${esc(String(review.mutation_applied))}", HTML)

    def test_findings_are_grouped_without_relabeling_them_as_verdicts(self) -> None:
        self.assertIn("Object.groupBy", HTML)
        self.assertIn("rows.reduce", HTML)
        self.assertIn("Grouped by diagnostic family", HTML)
        self.assertIn("not verdicts", HTML)

    def test_authority_map_uses_only_shared_keys_and_does_not_claim_supersession(self) -> None:
        self.assertIn("item.kind === \"decision\" && item.object_key", HTML)
        self.assertIn("items.length > 1", HTML)
        self.assertIn('(a.date || "").localeCompare(b.date || "")', HTML)
        self.assertIn("does not assert that one record supersedes another", HTML)
        self.assertIn("No repeated decision keys are present", HTML)

    def test_before_after_comparison_reports_each_field_change_explicitly(self) -> None:
        self.assertIn("Before / after comparison", HTML)
        self.assertIn('same ? "Unchanged" : "Changed"', HTML)
        self.assertIn("not a model benchmark", HTML)

    def test_projection_controls_have_keyboard_focus_and_portable_exports(self) -> None:
        self.assertIn(":focus-visible", HTML)
        self.assertIn('data-jump="Export"', HTML)
        self.assertIn('href="/api/report.md"', HTML)
        self.assertIn('href="/api/scan"', HTML)


if __name__ == "__main__":
    unittest.main()
