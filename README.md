# Muse Setup Kit — Duet add-on

The Claude Duet platform pack for the
[Muse Setup Kit](https://github.com/GreenJeans/muse-setup-kit),
kept in its own repo per the maintainer's direction (the Duet
profile is an add-on, not part of kit main).

**Kit pin: v0.20** (`be24fbbb`). The overlay was rehearsed in
part at v0.13-rc3 (kit runs 22–23) and changed since; treat
the pin as the version the files were extracted against, not
a rehearsal claim.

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
against kit v0.20 the same day: every kit path the overlay
names exists at the pin (the `kit/` paths are install
targets), the module-05 doctor reference is already
handled as outside-profile, and the profile audit figure
was recomputed (33,200). The pack's own README carries the
rehearsal status — rehearsed in part at v0.13-rc3, changed
since; a fresh rehearsal at the v0.20 pin is the remaining
gate before offering this as current.
