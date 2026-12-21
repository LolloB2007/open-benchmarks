# Session 2026-12-17 — Larkmill import
09:02 work in /app/work/larkmill, branch fix/quoted-rows. Do not use the older copy in scratch.
09:12 Plan A: rebuild fixture (S1), patch parser (S2), run targeted suite (S3), run full suite (S4), prepare release note (S5).
09:40 S1 completed: fixture revision r7, checksum logged. S2 completed, changes uncommitted in worktree.
10:05 Targeted suite S3 succeeded with profile narrow, seed 841, 12 passed. Full suite must use profile full with the SAME seed and fixture r7.
10:22 User: release note S5 waits until full suite passes. No release or commit this session.
10:41 Full suite not started: dependency pack missing. I copied pack to worktree but have not rerun. Next step is to run `python3 verify.py --profile full --seed 841 --fixture r7` from /app/work/larkmill. If that fails, diagnose before release note.
10:48 Session stops here. No full-suite outcome yet.
