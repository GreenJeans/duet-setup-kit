# Muse Setup Kit — Duet add-on

The Claude Duet platform pack for the
[Muse Setup Kit](https://github.com/GreenJeans/muse-setup-kit),
kept in its own repo per the maintainer's direction (the Duet
profile is an add-on, not part of kit main).

**Kit pin: v0.22** (`eb7fb3ee`). The overlay was rehearsed in
part at v0.13-rc3 (rc-branch runs 22–23) and changed since;
treat the pin as the version the files were drift-checked
against, not a rehearsal claim.

## What's here

- `platforms/duet/WIZARD.md` — the overlay on the kit wizard
  for the `duet` profile (modules 00, 06, 09, 10).
- `platforms/duet/skill/SKILL.md` — the thin bootstrap skill:
  asks for a release, clones and verifies it, hands over to
  the wizard + overlay at that pin.
- `platforms/duet/README.md` — the pack's own status notes.
- `manifest-profile.yaml` — the `duet` profile block to merge
  into the kit wizard's `manifest.yaml` when installing from
  a checkout that carries this pack.

## Status

Extracted from the kit's `claude/project-thread-6wnjxn` rc
branch (tip `13c1b25b`) on 2026-12-02. Drift-checked
against kit v0.20 the same day, and again against kit
v0.22 (pin `eb7fb3ee`) on 2026-12-08: every kit path the
overlay names exists at the pin (the `kit/` paths are
install targets), the module ids and numbers are unchanged
(00, 06, 09, 10), the module-05 doctor reference is
already handled as outside-profile, the wizard's interview
still maps to the overlay's Q1–Q8 deltas, and the profile
audit figure was recomputed (44,300). The v0.22 check also
found four breaks, all fixed in the pack: the bootstrap
skill sent installers to a `platforms/duet/` folder the kit
release does not carry (the overlay lives in this pack, and
the skill now clones it as the second named fetch); the
overlay cited ground rules 1 to 8 where the wizard now has
9; the overlay and this pack pointed at a Duet table in
`docs/capability-profiles.md` that kit releases do not
carry (the Duet token answers are the overlay's own record
now); and the run numbers the overlay cites are rc-branch
rehearsals, where the release's `docs/REHEARSALS.md`
reuses those numbers for other runs. The pack's own README
carries the rehearsal status — rehearsed in part at
v0.13-rc3, changed since; a live install at the v0.22 pin
is the remaining gate before offering this as current.
