# Full pseudo-code of the game methods (1.51.12, arm64)

Tool: zword 0.2.4 whole-image sweep, then `tools/zsplit.py`. The output stays on the private analysis machine.

```
zword sweep-prepare libil2cpp.so --store STORE
zword sweep-run BINARY_ID SWEEP_ID --store STORE --all --workers 6
zword sweep-export BINARY_ID --store STORE --output pseudo.tsv --workers 6
python3 -I tools/zsplit.py pseudo.tsv names.tsv game.tsv src
```

Result on 10 cores, a few minutes in total:

- whole library: 194,894 candidate functions, 157,432 complete and 37,462 partial;
- game methods: 12,394 of 12,394 present, in 2,327 classes; 7,756 complete, 4,638 partial.

Spot check: `UnitStatCalculator.Archer.GetBaseAtk` reads the overridden level and multiplies it by a float constant, as the earlier finding says.

Limits: "complete" describes pseudo-code coverage, not correctness. Call arguments are often inferred, and only direct calls get names. Check numbers in the disassembly before publishing them. Having the pseudo-code is not the same as understanding it.
