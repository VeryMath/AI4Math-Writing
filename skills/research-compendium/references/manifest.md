# Numeric bundle format

Use [the Euler manifest](../examples/euler/manifest.json) as a starting point.
Each directory contains a regular `manifest.json` plus precisely the listed
files. Put generated results outside this directory. A manifest is evidence
about an intended run. Review the code, data rights and command separately.

| Field | Content |
| --- | --- |
| schema, revision | Integer 1 and a stable bundle revision. Pin source commits separately in file provenance. |
| environment | Required versions, supported platforms, actual test version, seeds, solver options and hardware as applicable. Include an environment lock when needed. |
| command | Nonempty argument list run from the bundle directory. Paths are relative. The auditor never executes it. |
| files | Map from portable relative file paths to role, source and lowercase SHA-256 over raw bytes. Roles are input, code, environment, evidence and notice. Use `shasum -a 256` or an equivalent SHA-256 utility. |
| claims | Unique IDs, precise statements, evidence paths including input and code, and one or more metric checks per claim. |
| restricted | List of reasons required materials were withheld. An empty list records no known restrictions. Never enter sensitive locations here. |
| limits | Conclusions outside the reviewed scope and known sources of variation. |

Each metric check gives exact rational strings for `expected`, `atol` and
`rtol`. The supplied result must be a JSON object with exactly the declared
metric names and finite numbers. Each must satisfy
`abs(observed-expected) <= atol + rtol * abs(expected)`. Both tolerances are
nonnegative. Use zero for exact arithmetic. Decide floating-point tolerances
from justified error bounds or prior replication data before looking at a rerun.

The auditor rejects ambiguous paths, links, undeclared files, changed hashes,
invalid metadata and mismatched results. Missing files or declared restrictions
give status `restricted` and exit code 2. Hash equality checks consistency
with the supplied manifest. It cannot establish the origin of that manifest,
redistribution rights, absence of private data in file contents, execution
provenance or mathematical validity.
