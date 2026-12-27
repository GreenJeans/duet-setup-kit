# Muse Setup Kit — Duet add-on

The Claude Duet platform pack for the
[Muse Setup Kit](https://github.com/GreenJeans/muse-setup-kit),
kept in its own repo per the maintainer's direction (the Duet
profile is an add-on, not part of kit main).

**Kit pin: v0.23** (`6f9bf3aff1c2250bdeb7f12397bbdb840fa55c05`),
the kit's Community Edition and final public release. The kit's
repository is archived at that tag. The overlay was rehearsed in
part at v0.13-rc3 (rc-branch runs 22–23) and changed since; treat
the pin as the release the files were checked against, not a
rehearsal claim.

## What it adds on Duet, and what it leaves to Duet

Duet already has a brief, a memory format, and an ask-first gate,
so this pack installs only what Duet lacks: module 06's vetting log
and monthly grants inventory, module 09's bucket register and
monthly spend check, and module 10's deadlines register, surfaced
by two routines that read a generated Claude Doc. Module 00 comes
along lean, as reference text and the files the others need. The
kit's rules reach Duet only as lines the user adopts in their own
words: a front door line and five rules, listed in the overlay.

## What's here

- `platforms/duet/WIZARD.md` — the overlay on the kit wizard
  for the `duet` profile (modules 00, 06, 09, 10).
- `platforms/duet/skill/SKILL.md` — the thin bootstrap skill:
  asks for a release, clones the kit and this pack, checks the
  kit against `upstream.lock`, hands over to the wizard + overlay.
- `platforms/duet/README.md` — the pack's own status notes.
- `manifest-profile.yaml` — the `duet` profile block to merge
  into the kit wizard's `manifest.yaml` when installing from
  a checkout that carries this pack.
- `upstream.lock` — the kit release this pack was checked
  against (tag and full commit) and the sha256 of every kit file
  the profile reads or installs.
- `tools/check_lock.py` — checks a kit checkout against the lock
  (`python3 -I tools/check_lock.py --lock upstream.lock --kit
  <checkout>`); `--write --tag <tag>` regenerates the lock when
  the maintainer re-pins.
- `tools/tests/` — tests for the lock tool and for the overlay
  text the rc test installs taught (routine prompts, test fires,
  git wording, the rules list). CI runs them weekly and on every
  push, with the lock checked against a fresh kit clone.

## Status

Extracted from the kit's `claude/project-thread-6wnjxn` rc
branch (tip `13c1b25b`) on 2026-12-02, drift-checked against
kit v0.20 and v0.22, and re-pinned to v0.23 on 2026-12-27.

The v0.23 check found the module changes since v0.22 and mapped
them in the overlay: module 00's numbered register (its state
directory is `kit/state/`), per-workstream `tickets.md`, the
injected-file budgets line, and the goal-loop skill (not
installed on Duet, where skills are the user's own to add);
module 06's credential inventory and shell gate files; and module
09's coordination-cost ledger and caps file. Ground rules 1 to 9
and questions Q1 to Q8 are unchanged. The audit figure was
recomputed (46,000: modules 39,656 from the kit's directory.json
at the pin, plus the overlay and skill at 6,380 words). The figure
is the agent's reading, as the kit computes it; the lean module 00
shortens what is walked through with the user, not what is read.

**Open gate:** a live install at the v0.23 pin, run fresh in a
test channel (the rc3 test install is uninstalled first). Until
then this pack is not offered as current.

**Next (v0.2):** a Duet memory check, modeled on the kit's
`memory-audit` skills for Grok and Gemini: it reads the hosting
chat's memory and the kit files and reports, never edits.
Account memory stays out of scope; the platform owns it.

License: MIT (see `LICENSE`). Kit text is not copied here: the
skill fetches it from the kit's own repository at the pin, under
the kit's own MIT license.
