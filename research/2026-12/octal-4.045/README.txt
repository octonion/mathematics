OCTAL 4.045: DYADIC RENORMALIZATION AND RARE COVERAGE
Research bundle, 3 December 2026

START HERE
Read octal_4045_renormalization_research.pdf (8 pages). Its LaTeX source is
included. No eventual-periodicity or rare-extinction theorem is claimed.
The finite candidate recurrence and earlier coverage obstructions were
already established in the user's November 26 research notes. This bundle
investigates the second floor decomposition and additional certificates.

DEPENDENCIES
The exact scan and prefix verifier use a C++17 compiler (tested with g++).
All Python verification scripts need Python 3.10+ and its standard library.
No SAT/SMT solver is needed to verify any positive certificate.

VERIFY THE INCLUDED PREFIX AND CERTIFICATES
From this extracted directory:

  g++ -O3 -std=c++17 verify_scan.cpp -o verify_scan
  ./verify_scan scan_1048576.u16
  python3 verify_diagnostics.py
  python3 theory_runs/verify_theory_certificates.py

The first command independently checks every full SG equation through
1,048,576. It checks the initial range directly, covers every smaller value
by an explicit legal split, and excludes the proposed output from all
options using the character split and every rare anchor. It does not assume
rare extinction. It also checks the two witness-radius maxima, the maximum
signed occupancy, and the regeneration masks.

The second verifier reconstructs the high-anchor demand count and its sharp
3316 cutoff within the finite range, and checks the witness-radius example
and the regeneration certificate.

The third verifier recomputes its exact starting prefix and checks all
positive synthetic histories without trusting their solver output. The
strongest history has 64 consecutive valid full SG recurrences, followed
by a rare mex. It is ARTIFICIAL: 994 earlier equations fail, and 82 temporal
exclusions crossing its boundary with the true prefix fail. Its 97,848 valid
temporal exclusions are internal to the artificial block. This is an
obstruction to the stated local induction hypotheses, not to periodicity.

REGENERATE THE NUMERICAL PREFIX
  g++ -O3 -std=c++17 scan_4045.cpp -o scan_4045
  ./scan_4045 1048576 regenerated
  cmp scan_1048576.u16 regenerated.u16

The supplied binary is exactly 1,048,577 unsigned 16-bit entries g(0)..g(2^20)
in little-endian order. The scanner writes native uint16_t order, so the
binary comparison assumes a little-endian host. Both verifiers read the
supplied little-endian format explicitly. The JSON scan summary includes
the rare anchors, per-target witness records, dyadic-range statistics and
value frequencies. explore_prefix.py optionally regenerates a short direct
prefix and the rare/common tap matching data in prefix_analysis.json.

FINITE RESULTS
* 33 positive rare indices; last at 497; largest raw value 84.
* Maximum smaller-endpoint witness radius: 2115.
* Maximum radius for required rare targets below 64: 294.
* Maximum A(n)-B(n): 16, at n=631006.
* 570 consecutive raw values below 64 at 922081..922650, then g(922651)=64.
* All 17,165 required high-rare demands have a high common anchor <=3316;
  a high-anchor cutoff of 2115 misses 32 demands.
Every range statement is finite. No listed cutoff is asserted to work
forever. The new scan is far shorter than published computations; it is
for structural diagnostics and independent certification.

FILES
scan_4045.cpp                 Exact sparse-character scan; no extinction assumption.
verify_scan.cpp               Independent full-prefix and metric verifier.
verify_diagnostics.py         Independent high-anchor and witness checks.
explore_prefix.py             Direct small-prefix computation and tap matching.
scan_1048576.u16              Complete exact binary prefix.
scan_1048576.json             Scan summary and witness records.
prefix_analysis.json         Direct short prefix, rare dictionary and all 99 taps.
regeneration_certificate.json One witness for every low-block residue at 922651.
theory_runs/                  Three positive finite histories and their verifier.
diagnostics/                 Occupancy and high-anchor diagnostics.
inconclusive_searches/       Metadata from three timed-out alphabet searches;
                            no positive or negative conclusion follows from them.
SHA256SUMS                   Integrity hashes for every other included file.

The optional search metadata is retained to make the limitations explicit.
The positive SAT-generated histories are delivered as full labels plus
independent executable certificates; the solver is not part of the proof.

MATHEMATICAL SOURCES
Achim Flammenkamp, Sprague-Grundy Values of Octal Games:
  https://wwwhomes.uni-bielefeld.de/achim/octal.html
  https://wwwhomes.uni-bielefeld.de/achim/nim/sparse_4.045
J. P. Grossman, Searching for periodicity in Officers (2017):
  https://library.slmath.org/books/Book70/files/1016.pdf
E. T. G. Schlebusch, Grundy's Game (2015), Chapter 11:
  https://math.leidenuniv.nl/scripties/MasterSchlebusch.pdf

The note distinguishes established starting facts, the deductions proved
here, exact finite observations, and open proof obligations. No claim of
bibliographic novelty is made.
