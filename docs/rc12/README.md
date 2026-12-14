# GDN Phase One — RC12 release results

14 December 2026 · OC Labs · Apache-2.0 developer preview

**Same verification. Less unnecessary work when fingerprinting files.**

RC12 is derived from the original public RC11 archive, not the private research builds. It calculates canonical paths once and reuses a per-call buffer when hashing regular files. The canonical encoding, SHA-256 checks, executable-bit handling, nonregular-file rejection and verification/review gates are preserved.

## Results

| Workload | RC11 median CPU (ms) | RC12 median CPU (ms) | CPU reduction |
| --- | ---: | ---: | ---: |
| One small file | 0.0795 | 0.0669 | 15.87% |
| 32 small files | 1.2701 | 0.8410 | 33.79% |
| 256 small files | 9.9634 | 6.2133 | 37.64% |
| 64 mixed files | 4.0603 | 3.3428 | 17.67% |
| Four large files | 3.1262 | 3.0586 | 2.16% |

7,824 timed digest calls matched the baseline digest. Five deterministic workloads, 24 alternating pairs per workload, warmed files, median process CPU, Python 3.13.5, non-root Linux, one logical CPU. These are hashing microbenchmarks, not whole-engine savings or measured energy savings.

The complete scripted repair showed no demonstrated improvement: median process and child CPU was 15.70785 s for RC11 and 15.76822 s for RC12 (+0.38%); median elapsed time was 18.56495 s and 18.63741 s (+0.39%). All 12 matched runs passed configured checks with matching candidate digests. Initial review-summary extraction selected the wrong fields; separate matched controls confirmed rejection of the first patch and acceptance of the corrected patch in both versions. The shared test host was running other regression work.

RC12 passed 276 original tests plus ten new integrity tests (286 total). RC11 had a transient detached-worker exit failure in one of 249 controller tests; it passed separately on retry, and the other 27 acceptance/isolation/evaluator tests passed. Internal results only; no live inference, independent certification, or production qualification.

## Inspect the change

[Engine-only patch](tree-digest.patch) shows the complete runtime optimisation. It applies to the checksum-verified RC11 source, not this landing-page repository. It is not the entire RC12 packaging patch and does not change version metadata. Use a reviewed, disposable non-root Linux VM with loopback-only networking and externally enforced limits. See [SECURITY.md](../../SECURITY.md).

## Distribution status

The [RC12 developer preview](https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/tag/v0.4.5rc12) is published. The release workflow rebuilt both assets, checked their exact SHA-256 digests, and published the source ZIP, wheel and checksums. GitHub's returned asset digests match the tested packages. RC11 remains available for rollback and its pinned Quickstart 1.1. No private research code is included.

SHA-256:
- Original RC11 source: `0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5`
- Candidate RC12 source ZIP: `2900ac8b1ceea1030f7e70d649438ca377a609a196f63e008cdafa4fff6e2563`
- Candidate RC12 wheel: `70d51314493ccf2cc69d64c64e9dcb7072be2f57f983948bd888351f1edd3581`

RC11 remains available for comparison and rollback. The limited preview safety guidance is unchanged.
