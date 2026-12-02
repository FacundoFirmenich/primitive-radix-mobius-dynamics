# Structural global audit — RC3.3, 2 December 2026

This directory contains new exact proofs, their finite arithmetic controls,
a complete new factor-domain census, and a scoped import of the current
minimum-base frontier. It is a computational research companion, not a
manuscript release.

## Read first

- [Complete Spanish result and scope record](RESULTS_ES.md).
- [Geometric proofs and complete dual D,Q atlas](geometry/SYMMETRIC_GEOMETRY_AND_DUAL_ATLAS_ES.md).
- [Independent geometric review](dynamics/CROSS_REVIEW_GEOMETRY_ES.md).
- [Local densities, reciprocity, finite-prime obstruction and heuristic audit](density/DENSITY_AND_RECIPROCITY_ES.md).
- [Uniform prime-power graph restrictions](dynamics/PRIME_POWER_GRAPH_ES.md).
- [Prime-power exclusion for both known CRT fibers](dynamics/KNOWN_FIBERS_POWER_OBSTRUCTION_ES.md).
- [Elimination of the two specified cofactor mutations](MUTATION_OBSTRUCTION_ES.md).
- [Source and imported-frontier provenance](SOURCE_PROVENANCE.json).
- [Return record for the sister research branches](RETURN_SISTER_BRANCHES_ES.md).

The central geometric theorem proves finiteness on every fixed rational
projective line in the normal factor2 and factor3 chambers. It requires the
stated coprimality and the normal, bilaterally comparable archimedean cage.
It does not prove finiteness across all lines. The bound5120, six factor
charts and D,Q enumerator are binary results only.

## Reproduce the new evidence

Use Python3 with SymPy and mpmath, and g++ with C++17 support. Exact versions
used are recorded in the manifests. From any working directory:

```bash
python3 -B /absolute/path/to/structural-global-20261202/verify.py --output /tmp/rc33-structural-replay.json
```

From the repository root, `make structural-global-verify` writes its replay
report under `outputs/reports/structural-global-20261202/`.

The verifier checks every frozen input hash before and after execution and
uses temporary copies for scripts that write files. It fully replays:

- the D,Q factor box151, the independent box21 divisor-pair oracle, and the
  complete authentic factor fiber337,63;
- 22 direct prime-power residue domains containing13,907,158 residues;
- the stated287 small four-gate tuples, exact symbolic volume primitive and
  separately labeled numerical quadrature/model controls;
- 1,388 inverse-branch targets and16,948 branches in bases4,8,9,25;
- both known five-state witnesses, their exact power-residue obstructions,
  and the complete exceptional domain for the two specified mutations.

Historical minimum-base prefixes and previous large factor censuses are
imported, not replayed. No new Lean build, remote CI run, complete repository
reproduction, global height census, global uniqueness, or exact minimum
base is claimed. Universal results have written proofs; finite controls
are not their substitute.

`INPUT_MANIFEST.json` seals all frozen files. `RUN_MANIFEST.json`,
`VERIFICATION.json` and `VERIFY_LOG.txt` record this integration replay;
the three route-specific manifests preserve their original executions.
