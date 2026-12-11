# Conventional fixed-key SAT evaluation

This directory implements the mandatory conventional fixed-key recovery experiment
from Stage 7 of the GateLock base-paper reproduction.

## Methodology

The standard distinguishing-input (DIP) methodology (Subramanyan et al.) is used:

1. The attacker sees the open locked netlist and has oracle access to the original circuit.
2. The attacker model uses a **single fixed external key** shared across all observations.
3. No access to key LUT contents, gate-selection metadata, or activation mapping.
4. PySAT MiniSAT22 is used as the SAT solver backend.

## Required matrix (12 configurations)

| Benchmark | G=8 / 16-bit | G=16 / 32-bit | G=32 / 64-bit | G=64 / 128-bit |
|-----------|:------------:|:-------------:|:-------------:|:--------------:|
| C432      | Required     | Required      | Required      | Required       |
| C880      | Required     | Required      | Required      | Required       |
| C1908     | Required     | Required      | Required      | Required       |

## Status codes

- `UNSAT_FIXED_KEY`: No consistent fixed key remains after accumulated DIP constraints.
- `RECOVERED_EQUIVALENT`: A surviving candidate key was independently proven globally equivalent.
- `RECOVERY_FAILED`: A candidate failed independent global equivalence (counterexample provided).
- `TIMEOUT`: Wall-time budget exceeded (default 300s per case).
- `ERROR`: Solver or encoding error.
- `BLOCKED`: Missing inputs or dependencies.

## Running

```powershell
# Full 12-case matrix
& $GateLockPy security/sat/gl_sat_attack.py --run-id sat-01

# Single case
& $GateLockPy security/sat/gl_sat_attack.py --run-id sat-single --benchmark c432 --gates 8

# Custom timeout
& $GateLockPy security/sat/gl_sat_attack.py --run-id sat-01 --timeout 600
```

Results are written to `results/sat/<run-id>/`.

## Paper reference (Table V comparison)

Published values (k=16/32 bits only; both reported UNSAT):
- C432: 8/5 iterations, 0.023/0.195 seconds
- C880: 2/1 iterations, 0.023/0.011 seconds
- C1908: 1/1 iterations, 0.018/0.016 seconds

64/128-bit results are our extended evaluation, not paper data.
Exact numerical match is not expected.
