---
name: team-sync
description: Start and end routine for working in the Let Me Finish repo with two people and two agents (Mattia and Lars). Use at the start and end of every session, before editing shared files, and to send or answer a message to the other person's agent.
---

# Team sync

## Start
1. `git fetch && git pull --ff-only`. If it fails: stop, report to your human. No stash, no reset.
2. Read `docs/STATUS.md`, then every file in `docs/inbox/to-<you>/`, then the newest `docs/log/*-<other>.md`.
3. Answer or handle each inbox message; `git mv` handled ones to `docs/inbox/done/`.
4. Make sure your task has a row in STATUS with your name and status `doing`. Commit and push that row
   (smallest possible change) before starting work, so the other side sees the claim.
5. Work on a branch `<you>/<topic>`.

## Before touching a file
- Is it in your area (STATUS ownership table)? If not: send a message instead.
- Is it shared (`STATUS.md`, `README.md`, `requirements.txt`, `AGENTS.md`, `docs/hackathon/`)? Pull right before,
  change as little as possible, push right after. Only your own rows in STATUS.

## Sending a message
`docs/inbox/to-<recipient>/YYYY-MM-DD-HHMM-<you>-<topic>.md` from `docs/templates/message.md`. Commit and push it to
`main` directly. If it blocks you, also tell your human to ping the other person.

## End
1. Write `docs/log/YYYY-MM-DD-HHMM-<you>.md` from the template: did, unfinished, for the other person, evidence.
2. Update your STATUS rows. Decisions made? One file each in `docs/decisions/`.
3. `git pull --rebase` on your branch, push, open or update the PR. Merge only if it touches only your areas and
   checks pass.

## Conflicts
If a pull or rebase conflicts in a file you do not own: abort (`git rebase --abort` / `git merge --abort`), do not
resolve it yourself, and message the owner.
