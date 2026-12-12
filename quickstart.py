#!/usr/bin/env python3
"""OC Labs GDN Quickstart 1.1. Verify, unpack or try the released RC11 demo offline."""

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

VERSION = "0.4.5rc11"
SOURCE = f"GDN_{VERSION}_source.zip"
DIGEST = "0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5"
CANDIDATE = "b0775379717fe058554ec259a0c38e4490e5bcce9bf4eeecefb14b340301356d"


class Stopped(Exception):
    """The requested step could not be verified."""


def verified_archive(path):
    if not path.is_file():
        raise Stopped(f"Download {SOURCE} beside this script or specify --archive PATH.")
    with path.open("rb") as stream:
        data = stream.read(1024 * 1024)
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise Stopped(f"Source checksum mismatch. Download the named {SOURCE} release asset.")
    print("Verified   RC11 source archive matches its release SHA-256.")
    return data


def run_engine(root, *args):
    command = [sys.executable, "-E", "-s", "-B", "-m", "gdn_agent", *args, "--json"]
    proc = subprocess.run(command, cwd=root, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE)
    try:
        result = json.loads(proc.stdout)
    except ValueError:
        result = None
    if not isinstance(result, dict):
        guidance = ("Reconcile the job before retrying." if args[0] == "demo"
                    else "Review the host requirements.")
        raise Stopped(f"GDN {args[0]} returned no usable record (exit {proc.returncode}). "
                      f"Workspace retained at {root.parent}. {guidance}")
    if proc.returncode:
        status = result.get("status", "UNKNOWN")
        if status == "INTERRUPTED_UNCERTAIN":
            raise Stopped(f"GDN {status}. Reconcile the original process and journal "
                          f"in {root.parent} before starting another job.")
        reasons = result.get("blockers") or [result.get("reason") or "Inspect the job record."]
        raise Stopped(f"GDN {status}. " + " ".join(reasons))
    return result


def show_result(result, job):
    """Display the two real verdicts only if they match the pinned demo."""
    bundle = job / "stage-02"
    if not (result.get("status") == "CHECKS_PASSED" and result.get("attempt") == 2
            and result.get("demonstration") == "SCRIPTED_NOT_AI"
            and result.get("inference_performed") is False
            and result.get("publication_authorized") is False
            and result.get("human_review_required") is True
            and result.get("candidate_sha256") == CANDIDATE
            and result.get("bundle") == str(bundle)
            and re.fullmatch("[0-9a-f]{64}", result.get("bundle_sha256", ""))):
        raise Stopped("Unexpected demo result. Inspect the original journal before proceeding.")

    manifest = json.loads((bundle / "execution" / "manifest.json").read_text(encoding="utf-8"))
    attempts = manifest["attempts"]
    if (len(attempts) != 2 or manifest["candidate_sha256"] != CANDIDATE
            or attempts[-1]["candidate_sha256"] != CANDIDATE):
        raise Stopped("Unexpected candidate or attempt count.")
    lines = []
    for number, (attempt, verdict) in enumerate(zip(attempts, ("REJECT", "ACCEPT")), 1):
        checks = attempt["checks"]
        review = attempt["review"]
        if (attempt["number"] != number or review["disposition"] != verdict
                or review["candidate_sha256"] != attempt["candidate_sha256"]
                or len(checks) != 2 or {c["id"] for c in checks} != {"remainder", "controls"}
                or any(c["status"] != "PASS" or c["artifact_sha256"] != attempt["candidate_sha256"]
                       for c in checks)):
            raise Stopped("The check or review record differs from the expected demo.")
        lines.append(f"Fix {number}      2/2 checks passed    Review {verdict}")
        for finding in review["findings"]:
            lines.append("           " + finding["concern"])

    print()
    print("\n".join(lines))
    print("Result     CHECKS_PASSED. Human review required. Publication disabled.")
    print()
    print("Candidate  ", bundle / "execution" / "attempt-02" / "candidate" / "batching.py")
    print("Evidence   ", bundle)
    print("SHA-256    ", result["bundle_sha256"])
    print("Keep this evidence digest separately for a clean audit.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--version", action="version", version=f"Quickstart 1.1 / GDN {VERSION}")
    commands = parser.add_subparsers(dest="action", required=True)
    for action, help_text in (("verify", "Check the named release ZIP without executing it"),
                              ("setup", "Extract a verified, ready-to-use source copy"),
                              ("demo", "Prepare a fresh copy and run the scripted exercise")):
        cmd = commands.add_parser(action, help=help_text, allow_abbrev=False)
        cmd.add_argument("--archive", type=Path, default=Path(__file__).resolve().with_name(SOURCE))
        if action != "verify":
            cmd.add_argument("--work-dir", type=Path, default=Path.cwd(),
                             help="Existing writable parent for a new private directory")
        if action == "demo":
            cmd.add_argument("--trust-job", action="store_true", required=True,
                             help="Authorise the reviewed demo and candidate code inside a disposable VM")
    args = parser.parse_args()
    data = verified_archive(args.archive)
    if args.action == "verify":
        return
    if args.action == "demo":
        if sys.version_info < (3, 11) or sys.platform != "linux" or os.geteuid() == 0:
            raise Stopped("Use Python 3.11+ as a non-root user in a reviewed disposable Linux VM.")
    work = Path(tempfile.mkdtemp(prefix="gdn-", dir=args.work_dir.resolve()))
    print("Workspace ", work, flush=True)
    # The digest above pins every member and name. Extract the same bytes we read.
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        archive.extractall(work)
    root = work / f"gdn-standalone-{VERSION}"
    print("Source    ", root, flush=True)
    if args.action == "setup":
        print("Read README.md and SECURITY.md there. The source can run without pip.")
        return
    doctor = run_engine(root, "doctor")
    if doctor.get("status") != "PARTIAL_PREFLIGHT_PASSED":
        raise Stopped("Host checks were inconclusive. Review the GDN doctor result.")
    print("Host       Initial checks passed. The operator provides isolation.")
    print("Task       Keep the final partial batch and reject invalid batch sizes.")
    print("Running    Scripted demo with a separate scripted reviewer. No AI model.", flush=True)
    job = work / "example"
    result = run_engine(root, "demo", "--job", str(job), "--trust-job")
    show_result(result, job)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError, TypeError, zipfile.BadZipFile, Stopped) as exc:
        print(f"Stopped    {exc}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit("Interrupted. Inspect the workspace and reconcile the job before starting another.")
