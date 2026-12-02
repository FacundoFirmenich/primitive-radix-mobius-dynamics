# Global obligation: fixed curves and simultaneous arithmetic

This is an exact research-certificate package, not a manuscript.

Read [RESULTS_ES.md](RESULTS_ES.md) for the Spanish proof register, scope,
dependencies and remaining global obligation. The complete proofs are in
`polynomial/`, `quadratic/` and `coupled/`; their exact controls and original
run manifests are preserved beside them. Independent mathematical reviews
bind the reviewed source by SHA-256.

## Replay

Requirements: Python 3 and SymPy. The recorded versions are in
`RUN_MANIFEST.json` and the four route manifests. No network is used by
the checker.

From this directory:

```bash
python3 -B verify.py --output /tmp/rc33_global_obligation_verification.json
```

From the public companion repository:

```bash
make global-obligation-verify
```

The checker verifies every frozen input hash, the four route manifests,
and the exact declared controls. Replayed results are written to a
temporary directory and compared with the recorded results. The source
package remains unchanged.

## Scope

- Every fixed algebraic projective curve contains finitely many primitive
  normal candidates, under the explicitly stated crossed gcds, four
  divisibilities and bilateral cage. This is a written theorem using
  classical heights and Weil reciprocity, not an inference from tests.
- All critical polynomial auxiliaries obtained from the specified four
  ideal powers are tautological, for every multiplicity vector.
- The complete binary splitting matrix has Smith defect dividing 3 or 5,
  complementary prime-support laws, and uniform triple-product growth.
- The specified adjugate dual does not produce a valid descent on the
  authentic binary control.

Global finiteness, global uniqueness and exact minimum bases are not
claimed. There is no new all-height census, new core or Lean proof.
The imported bound MIN1>=284 and unchanged MIN5 interval have pinned
provenance and were not re-enumerated here.

`INPUT_MANIFEST.json` binds all frozen package inputs. Root-level
`VERIFICATION.json`, `RUN_MANIFEST.json` and `VERIFY_LOG.txt` are the
generated replay records; their output hashes are recorded in the root
run manifest. The archive checksum is kept outside the archive to avoid
a self-referential digest.
