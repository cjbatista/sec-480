# CP7: readback.py broken on purpose

Run by `cp7_break_test.sh` on a throwaway copy of `module_08/` holding run 2's real `handoff.json` and `findings.json`. The repository itself was not touched. Output pasted as it came.

```
$ python3 module_08/readback.py; echo "exit $?"   # intact copy
readback: OK - 8 in, 8 out, IDs match, hash matches, findings.md names all 8
exit 0

broke it: deleted SD-5992 from the copy of findings.json and lowered count_out
$ python3 module_08/readback.py; echo "exit $?"   # one ticket deleted, count_out lowered
readback: FAIL - count mismatch: count_in 8 vs count_out 7
exit 1

broke it: deleted SD-5992 but left count_out alone
$ python3 module_08/readback.py; echo "exit $?"   # one ticket deleted, count_out left alone
readback: FAIL - ID sets differ. missing from out: ['SD-5992']; extra in out: []
exit 1

broke it: appended a row to the copy of tickets_clean.csv after the receipt was written
$ python3 module_08/readback.py; echo "exit $?"   # cleaned CSV changed after the receipt
readback: FAIL - hash mismatch: receipt 40770f898c8cb74ceacf9f59a329314d34202e9d24a3dc24bde985f85a79b311 vs file e96c32eabd284871c9e2b45eaa8e941d0be959a582d21484b28c630f3e3cf15e
exit 1

```

Also: on run 1's committed output (no findings.md), after the run 1 fix:

```
$ python3 module_08/readback.py   # copy with readback.py from 1f1d0dc and run 1 output from 0937bd8
readback: FAIL - findings.md missing: findings.json exists but Whitlock's report was never written
exit 1
```
