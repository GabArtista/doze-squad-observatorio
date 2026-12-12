import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("analisar_decisao", ROOT / "scripts" / "analisar_decisao.py")
module = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(module)


class DecisionBriefingTests(unittest.TestCase):
    def test_text_is_rendered_as_plain_markdown(self):
        rendered = module.markdown_text("Texto [exemplo]\nlinha")
        self.assertEqual(rendered, r"Texto \[exemplo\] linha")

    def test_fixture_requires_an_object(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "fixture.json"
            path.write_text("[]", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "objeto JSON"):
                module.load_fixture(path)

    def test_report_keeps_fixture_provenance_and_human_boundary(self):
        fixture = module.load_fixture(module.DEFAULT_FIXTURE)
        report = module.build_report("Devemos ampliar o horário?", fixture)
        self.assertEqual(report["evidence_class"], "synthetic_fixture")
        self.assertEqual(report["question"], "Devemos ampliar o horário?")
        self.assertEqual(report["decision_status"], "em aberto")
        self.assertIn("pessoa responsável", report["decision_boundary"])
        self.assertTrue(any("causalidade" in limit for limit in report["limits"]))

    def test_rejects_non_synthetic_fixture(self):
        fixture = json.loads(module.DEFAULT_FIXTURE.read_text(encoding="utf-8"))
        fixture["evidence_class"] = "live_research"
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "fixture.json"
            path.write_text(json.dumps(fixture), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "somente evidence_class=synthetic_fixture"):
                module.load_fixture(path)

    def test_cli_emits_report_and_rejects_blank_question(self):
        script = ROOT / "scripts" / "analisar_decisao.py"
        ok = subprocess.run([sys.executable, str(script), "--question", "Devemos ampliar o horário?"], capture_output=True, text=True, check=False)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("Devemos ampliar o horário?", ok.stdout)
        self.assertIn("fixture sintética", ok.stdout.lower())
        self.assertIn("Em aberto", ok.stdout)
        bad = subprocess.run([sys.executable, str(script), "--question", "  "], capture_output=True, text=True, check=False)
        self.assertEqual(bad.returncode, 2)
        self.assertIn("fala não vazia", bad.stderr)

    def test_open_curiosity_does_not_force_a_recommendation(self):
        fixture = module.load_fixture(module.DEFAULT_FIXTURE)
        turns = module.process_turns(["Quais curiosidades há sobre horário de atendimento?"], fixture)
        self.assertIsNone(turns[0]["report"])
        self.assertIn("Nenhuma recomendação", turns[0]["assistant"])

    def test_conversation_handles_drift_and_resumes_previous_topic(self):
        fixture = module.load_fixture(module.DEFAULT_FIXTURE)
        turns = module.process_turns([
            "Devemos ampliar o horário de atendimento?",
            "E devo contratar uma pessoa para vendas?",
            "Voltando ao horário, devemos testar por quatro semanas?",
        ], fixture)
        self.assertIsNotNone(turns[0]["report"])
        self.assertEqual(turns[1]["topic"], "fora_da_fixture")
        self.assertIsNone(turns[1]["report"])
        self.assertIsNotNone(turns[2]["report"])
        self.assertEqual(turns[2]["report"]["evidence_class"], "synthetic_fixture")
        self.assertNotIn("Retomando", turns[0]["assistant"])
        self.assertIn("Retomando", turns[2]["assistant"])

    def test_followup_can_ask_about_alternative_b(self):
        fixture = module.load_fixture(module.DEFAULT_FIXTURE)
        turns = module.process_turns(["Devemos ampliar o horário de atendimento?", "E a alternativa B?"], fixture)
        self.assertIn("Fazer um teste limitado por quatro semanas", turns[1]["assistant"])
        self.assertIn("não é uma recomendação", turns[1]["assistant"])

    def test_cli_rejects_unrelated_question_without_fake_analysis(self):
        script = ROOT / "scripts" / "analisar_decisao.py"
        result = subprocess.run([sys.executable, str(script), "--question", "Devo contratar uma pessoa?"], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("não há base para uma recomendação", result.stdout)
        self.assertNotIn("Tema:", result.stdout)

    def test_demo_shows_context_shift_and_return(self):
        script = ROOT / "scripts" / "analisar_decisao.py"
        result = subprocess.run([sys.executable, str(script), "--demo"], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Volta 2", result.stdout)
        self.assertIn("Volta 3", result.stdout)
        self.assertIn("Retomando o tema", result.stdout)


if __name__ == "__main__":
    unittest.main()
