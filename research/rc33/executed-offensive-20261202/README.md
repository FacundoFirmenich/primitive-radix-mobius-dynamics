# Executed offensive: binary uniqueness and minimum bases

This checkpoint contains completed computations and new mathematical
reductions. **Global binary uniqueness, exact MIN1 and exact MIN5 remain open.**

- [Complete Spanish report](RESULTS_ES.md)
- [Independent algebraic review](ROOT_REVIEW_CLOSURE_ES.md)
- [Route ledger and remaining obligations](ROUTE_LEDGER_ES.md)
- [Pinned imported provenance](IMPORTED_PROVENANCE.json)
- [Integration verification receipt](VERIFICATION.json)
- [Computation audit manifest](RUN_MANIFEST.json)
- [Complete frozen evidence package](EVIDENCE.zip)

The new unrestricted base exclusion is 207..260. Together with the imported
canonical prefix through 206, it yields MIN1 >= 261. The independent bounded
denominator scan over bases 261..20260 does not exclude those bases globally.

The complete `binary`, `ternary` and `min1` directories are preserved in
`EVIDENCE.zip`; selected proofs, manifests and sources are also exposed as
ordinary files for review. The verification command extracts the complete
package into a temporary directory, verifies every file and checks that
the exposed copies match the archive.

The factor atlases cover precisely their recorded factor domains, at all
heights within each such domain. They are not exhaustive censuses up to a
common global height.

## Verification

From the repository root:

```bash
make executed-offensive-verify
```

Requires Python 3, a C++17 compiler and GMP development libraries. The fast
verification checks source and record integrity, exact witnesses, all 54
final interval cores, and the specified independent controls. It does not
rerun the large factor censuses or reconstruct all discarded interval cells.
The original complete-run commands and source hashes are retained in the
three execution manifests.

Full mathematical manuscript sources are not included. Imported historical
claims retain their private pinned provenance and are explicitly marked as
not rerun in this checkpoint.
