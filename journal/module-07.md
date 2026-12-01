# Technical journal, module 7: two ways in

## 1. My prediction against what turned out to be true

I thought it was a permissions issue because users could still open files but could not save. That told me they still had access to view the files, but something was stopping them from making changes, which points at write permission. I was not completely sure, but permissions seemed like the most obvious place to start. Once I checked the audit log on `fs04` and found the Modify-to-Read change at `audit.log:5` (CHG-9659), I was glad my prediction was right.

## 2. The claim I almost believed

At first, the chat output's claim, `Jo's chat message "done" at 13:33 is the only confirmation that the change was finished.`, sounded believable because the message made it seem completed. But I wanted actual evidence that the change went through, not just a person's word, so I checked the audit log. `audit.log:6` records `jortega-admin WRITE_DAC \\fs04\marketing\shared commit` at 13:33:02, showing there was another confirmation.

## 3. The thing that looked guilty

The scanner looked suspicious at first because it read the same share. When I compared the timestamps, I saw that the scanner read it at 13:21 (`audit.log:2`), before the permissions changed at 13:32 (`audit.log:5`). The timing was the biggest factor in ruling out the scanner because the activity did not line up with when the scan was running. This made it less likely that the scanner was responsible for the event. Neither AI blamed it as the cause; both treated it as a distraction.

## 4. Where the state lived

The biggest difference was that I had to manually give chat mode all five evidence files, while files mode could access them directly from the repository. For future investigations, I would probably start with files mode, because it saves time and can check the actual files instead of relying on information I have to paste in myself.

## 5. The handoff I trust least

I would have a person review the ticket response before it is sent to Lena and compare it against the original finding. I would also use a checklist to make sure the important details, like CHG-9659, the account name, the timestamp, and the permission change, are all included, so nothing important gets dropped between the finding and the reply.

## 6. What I would tell Whitlock about using AI on tickets like this

I would tell Whitlock that AI is useful for taking the first look at a ticket and finding possible causes, but you should never assume everything it says is correct. In my investigation, both AIs found the right cause, but I still had to check the audit logs myself to catch missing details and make sure the evidence actually supported their answers.
