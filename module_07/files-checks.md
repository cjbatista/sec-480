# Act 3: checking the claims with commands

Run in `course/module_07/evidence/cjbatista/`. Each command tests a claim either mode made, with its real output underneath.

## Claim: the cause was a permission change by jortega-admin, Modify to Read

```bash
grep -n WRITE_DAC audit.log
```
```
5:Wed 13:32:40 fs04 4670 jortega-admin WRITE_DAC \\fs04\marketing\shared old=(MARKETING-RW:M) new=(MARKETING-RW:R)
6:Wed 13:33:02 fs04 4670 jortega-admin WRITE_DAC \\fs04\marketing\shared commit
```
Confirmed. Event 4670 is a permission change. `jortega-admin` changed `MARKETING-RW` from `:M` (Modify) to `:R` (Read) at 13:32:40, committed at 13:33:02. This is the cause.

## Claim: the change is CHG-9659 and it dropped Marketing to read only

```bash
cat change-tickets.csv
```
```
ticket,time,who,login,what,from,to,why
CHG-9659,13:32,Jo Ortega,jortega-admin,Marketing shared X: drive on fs04,Marketing team can edit,Marketing team can only read,permissions cleanup after audit finding
```
Confirmed. The only change that day, CHG-9659, by `jortega-admin` at 13:32, "Marketing team can edit" to "can only read" on fs04. Lines up with the WRITE_DAC event above.

## Claim: the writes started failing after the change

```bash
grep -n ACCESS_DENIED audit.log
```
```
8:Wed 13:43:31 fs04 4656 tellison WRITE_DATA \\fs04\marketing\shared\budget.xlsx result=ACCESS_DENIED
21:Wed 15:00:55 fs04 4656 lbrandt WRITE_DATA \\fs04\marketing\shared\filing.docx result=ACCESS_DENIED
```
Confirmed. Both denied writes (event 4656) are after the 13:32 change, never before. tellison at 13:43, lbrandt at 15:00.

## The thing that looks guilty: avscan-ronin

The antivirus scanner touched the share minutes before the trouble and looks like the suspect. Both AI modes raised it. It did not do it.

```bash
grep -n avscan-ronin audit.log
```
```
2:Wed 13:21:12 fs04 4663 avscan-ronin READ_DATA \\fs04\marketing\shared
3:Wed 13:21:14 fs04 4663 avscan-ronin READ_DATA \\fs04\marketing\shared\archive
```
Ruled out on two specifics from the log:
1. **Event number.** Both avscan-ronin lines are event **4663, READ_DATA**. A permission change is event **4670, WRITE_DAC**, and the only 4670 lines are jortega-admin's at 13:32 and 13:33. The scanner never changed a permission, it only read.
2. **Timing.** The scanner ran at **13:21**, eleven minutes **before** the 13:32 change, and nothing broke at 13:21. The first denied write is 13:43, after the change, not after the scan.

It flagged one item for review, but a flag is not a change. The scanner is a distraction.
