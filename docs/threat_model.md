# Threat model and scope

The paper's model exposes the locked circuit and allows observed input/output behavior while treating the input-dependent memory as inaccessible. Section IV-A(2) puts the memory in a trusted facility and leaves its security and overhead outside the paper's evaluation. This implementation models the memory as ordinary synthesizable logic. Its parameter values and local address rule are recorded in the design. With GOOD_INIT, each gate's two keys equal its own first input. Synthesis can propagate that relation and simplify the activated implementation. [GateLock, Sec. IV-A(2) and Fig. 2](https://doi.org/10.1109/TVLSI.2023.3340350)

| Replaced gates | External open-core key bits | Logical LUT content bits |
| ---: | ---: | ---: |
| 8 | 16 | 32 |
| 16 | 32 | 64 |
| 32 | 64 | 128 |
| 64 | 128 | 256 |

Each distributed LUT has two two-bit rows. At G replacements, the known-address table model therefore has at most 2^(4G) unconstrained assignments. The external open core has a separate 2G-bit vector, and a fixed-key experiment pertains only to an input-independent assignment to that vector. Corruption under four test patterns describes this workload. Positive corruption for those patterns supplies no full-space proof. Local gate truth-table constraints also do not settle benchmark-level behavior, since downstream logic can mask a gate's output. [GateLock, Sec. IV-A and Table IV](https://doi.org/10.1109/TVLSI.2023.3340350)

Table II is a fixed teaching example. Every key/input combination is enumerated in the unit test, and the paper's chosen sequence 01, 10, 11 leaves survivor masks 0011, 0010, 0000 with key 00 in mask bit 0. No solver-selected sequence or benchmark-wide key recovery is reported. The Yosys SAT calls prove equivalence of given designs under shared symbolic inputs. [GateLock, Table II](https://doi.org/10.1109/TVLSI.2023.3340350)

