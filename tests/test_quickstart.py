"""Run from the repository root with python3 -m unittest discover -s tests."""

import contextlib
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import quickstart as qs


class QuickstartTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.zip = self.work / qs.SOURCE
        with zipfile.ZipFile(self.zip, "w") as archive:
            archive.writestr(f"gdn-standalone-{qs.VERSION}/README.md", "fixture")
        digest = hashlib.sha256(self.zip.read_bytes()).hexdigest()
        self.enterContext(patch.object(qs, "DIGEST", digest))
        self.output = self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def invoke(self, action, *flags):
        args = ["quickstart.py", action, "--archive", str(self.zip), *flags]
        with patch.object(sys, "argv", args):
            qs.main()

    def test_verify_only(self):
        self.invoke("verify")
        self.assertEqual(list(self.work.iterdir()), [self.zip])

    def test_missing_zip(self):
        self.zip.unlink()
        with self.assertRaisesRegex(qs.Stopped, "Download"):
            self.invoke("verify")

    def test_changed_zip_stops_before_extraction(self):
        self.zip.write_bytes(self.zip.read_bytes() + b"changed")
        with self.assertRaisesRegex(qs.Stopped, "checksum mismatch"):
            self.invoke("setup", "--work-dir", str(self.work))
        self.assertEqual(list(self.work.iterdir()), [self.zip])

    def test_setup_uses_new_directories(self):
        for _ in range(2):
            self.invoke("setup", "--work-dir", str(self.work))
        self.assertEqual(len(list(self.work.glob("gdn-*/gdn-standalone-*/README.md"))), 2)

    def test_demo_requires_full_consent_flag(self):
        for flags in ([], ["--t"], ["--trust"]):
            with self.subTest(flags=flags), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as caught:
                    self.invoke("demo", "--work-dir", str(self.work), *flags)
                self.assertEqual(caught.exception.code, 2)
        self.assertEqual(list(self.work.iterdir()), [self.zip])

    def test_failed_engine(self):
        for output, reason in [(b"", "exit -9"), (b"broken", "exit -9"), (b"[]", "exit -9"),
                               (b'{"status":"BLOCKED","blockers":["Git missing"]}', "Git missing"),
                               (b'{"status":"INTERRUPTED_UNCERTAIN"}', "Reconcile")]:
            proc = subprocess.CompletedProcess([], -9, stdout=output)
            with self.subTest(output=output), patch.object(subprocess, "run", return_value=proc):
                with self.assertRaisesRegex(qs.Stopped, reason):
                    qs.run_engine(self.work, "demo")

    def demo_fixture(self):
        bundle = self.work / "stage-02"
        record = bundle / "execution" / "manifest.json"
        record.parent.mkdir(parents=True)
        result = dict(status="CHECKS_PASSED", attempt=2, demonstration="SCRIPTED_NOT_AI",
                      publication_authorized=False, human_review_required=True,
                      inference_performed=False, candidate_sha256=qs.CANDIDATE,
                      bundle=str(bundle), bundle_sha256="a"*64)
        attempts = []
        for number, verdict, digest in [(1, "REJECT", "b"*64), (2, "ACCEPT", qs.CANDIDATE)]:
            checks = [dict(status="PASS", id=name, artifact_sha256=digest)
                      for name in ("remainder", "controls")]
            review = dict(disposition=verdict, candidate_sha256=digest, findings=[])
            attempts.append(dict(number=number, checks=checks, review=review, candidate_sha256=digest))
        record.write_text(json.dumps(dict(candidate_sha256=qs.CANDIDATE, attempts=attempts)))
        return result, record

    def test_both_verdicts_displayed(self):
        result, _ = self.demo_fixture()
        qs.show_result(result, self.work)
        self.assertIn("Review REJECT", self.output.getvalue())
        self.assertIn("Review ACCEPT", self.output.getvalue())

    def test_unexpected_result_cannot_print_success(self):
        result, _ = self.demo_fixture()
        for field in ("publication_authorized", "inference_performed", "human_review_required"):
            with self.subTest(field=field), self.assertRaises(qs.Stopped):
                qs.show_result({**result, field: not result[field]}, self.work)
        self.assertNotIn("CHECKS_PASSED", self.output.getvalue())

    def test_mismatched_review_or_check_stops(self):
        result, record = self.demo_fixture()
        for field, value in [("disposition", "ACCEPT"), ("candidate_sha256", "a"*64)]:
            manifest = json.loads(record.read_text())
            manifest["attempts"][0]["review"][field] = value
            original = record.read_text()
            record.write_text(json.dumps(manifest))
            with self.subTest(field=field), self.assertRaises(qs.Stopped):
                qs.show_result(result, self.work)
            record.write_text(original)
        manifest = json.loads(record.read_text())
        manifest["attempts"][1]["checks"][0]["status"] = "FAIL"
        record.write_text(json.dumps(manifest))
        with self.assertRaises(qs.Stopped):
            qs.show_result(result, self.work)
        self.assertNotIn("CHECKS_PASSED", self.output.getvalue())


if __name__ == "__main__":
    unittest.main()
