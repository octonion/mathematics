# Hofstadter nested sequences as words

The October discussion compared the G, F/M and H recurrences. The original arguments use prefix counts, cancellation in block discrepancies and the canonical Narayana expansion. They concern the classical nested functions, separate from the Q recurrence.

- [Fibonacci floors](fibonacci-floors.md) gives the floor-extraction proof for G and explains the sparse F/M corrections.
- [Word descriptions](prefix-words.md) records the Fibonacci corrections, three-letter substitution and proposed higher-order extensions.
- [Discrepancy proof](prefix-bound.md) derives the strict unit bound for H using a five-step contraction.
- [Signed expansions](signed-expansions.md) records the path and digit forms of the discrepancy.
- [Digit-frequency argument](digit-frequency.md) derives a candidate limiting proportion of about 0.54395666 for the binary correction recorded as [OEIS A082401](https://oeis.org/A082401). The argument uses the cited digit-shift representation and the limiting frequencies of the fixed digits. Finite comparisons check the identities on initial ranges. The digit-density argument has not received independent proof review.

Run `python3 verify.py` to compare the independent recurrences and substitution, test the unit discrepancy without floating point, check the finite digit counts, and print the observed correction rate. No priority claim is made for these representations.
