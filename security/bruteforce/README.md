# Bounded fixed-key brute-force evaluation

This directory implements the mandatory bounded brute-force experiments
from Stage 8 of the GateLock base-paper reproduction.

## Scope

### Small circuits (exhaustive)
- **IDKLL example**: 4 keys × 4 input combinations = 16 evaluations
- **Six locked gates**: 4 keys × 4 inputs each = 96 evaluations total
- **C17**: 16 keys × 32 inputs = 512 evaluations

### Benchmark 16-bit search (bounded)
- **C432 G=8**: 65,536 candidate keys × 20,000 deterministic test vectors
- **C880 G=8**: 65,536 candidate keys × 20,000 deterministic test vectors
- **C1908 G=8**: 65,536 candidate keys × 20,000 deterministic test vectors

### Not in scope
- 32/64/128-bit exhaustive enumeration (computationally infeasible)
- Memory-aware attacks (preserved as historical evidence only)

## Candidate accounting

Every candidate must be classified into exactly one category:
- **Rejected**: Mismatching output found on a test vector (witness recorded)
- **Sampled survivors**: Passed all test vectors but not formally verified
- **Formally rejected**: Failed SAT-based global equivalence check (counterexample recorded)
- **Proven equivalent**: Passed formal global equivalence check against oracle
- **Timed out**: Not evaluated within the runtime budget

Categories must sum to the total key space (e.g. 65,536 for 16-bit).

## Running

```powershell
# Full evaluation (small + 3 benchmarks)
& $GateLockPy security/bruteforce/gl_bruteforce.py --run-id bf-01

# Benchmarks only
& $GateLockPy security/bruteforce/gl_bruteforce.py --run-id bf-01 --skip-small

# Single benchmark
& $GateLockPy security/bruteforce/gl_bruteforce.py --run-id bf-01 --benchmark c432

# Custom timeout per case
& $GateLockPy security/bruteforce/gl_bruteforce.py --run-id bf-01 --timeout 600
```

Results are written to `results/bruteforce/<run-id>/`.
