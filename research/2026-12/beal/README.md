# Conditional Beal audit

The [research note](conditional-audit.md) treats Yiran Yao’s numerical abc reduction and its limits. The original chat reported an independent search. The original executable was unavailable. The Python and C++ sources here were reconstructed directly from section 2 of [Yao’s manuscript](https://hexagonmath.org/2612.00786v1).

From this directory, on a platform with Python 3, SymPy, and a C++17 compiler supporting unsigned 128-bit integers, run

```sh
python3 bounds.py > boxes.txt
c++ -std=c++17 -O3 search.cpp -o search
./search < boxes.txt > results.txt
diff -u expected.txt results.txt
```

The generator checks 2,548 reduced signatures. The search enumerates 1,464,290,732 base pairs in 117 nonempty boxes and flags 44 exact hits, all imprimitive. The output lists every hit, including its sign choice. The bounds use the classical signature exclusions stated in section 2.1. This finite replay verifies the search inside the conditional bound. Beal’s conjecture remains open.
