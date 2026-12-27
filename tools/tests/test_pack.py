"""Tests for the Duet pack: the lock tool and the overlay's text.

    python3 -I -m unittest discover -s tools/tests -v

With KIT_CHECKOUT set to a kit checkout at the lock's tag, the real
lock is checked against it too (CI does this).
"""
import os
import re
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_lock  # noqa: E402

WIZARD = os.path.join(ROOT, "platforms", "duet", "WIZARD.md")
SKILL = os.path.join(ROOT, "platforms", "duet", "skill", "SKILL.md")
LOCK = os.path.join(ROOT, "upstream.lock")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def git(repo, *args):
    subprocess.run(["git", "-C", repo, *args], check=True,
                   capture_output=True)


def fake_kit(tmp):
    """A tiny git repo holding every COVERED path."""
    for rel in check_lock.COVERED:
        target = os.path.join(tmp, rel)
        if rel.endswith((".md", ".yaml")):
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w") as f:
                f.write(rel + "\n")
        else:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "MODULE.md"), "w") as f:
                f.write(rel + "\n")
    git(tmp, "init", "-q")
    git(tmp, "-c", "user.email=t@example.invalid", "-c", "user.name=t",
        "add", "-A")
    git(tmp, "-c", "user.email=t@example.invalid", "-c", "user.name=t",
        "commit", "-q", "-m", "fake kit")


class LockTool(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.kit = os.path.join(self.tmp.name, "kit")
        os.makedirs(self.kit)
        fake_kit(self.kit)
        self.lock = os.path.join(self.tmp.name, "upstream.lock")
        check_lock.write_lock(self.lock, self.kit, "v0.0-test")

    def tearDown(self):
        self.tmp.cleanup()

    def test_fresh_lock_passes(self):
        _, problems = check_lock.check(self.lock, self.kit)
        self.assertEqual(problems, [])

    def test_changed_file_is_reported(self):
        with open(os.path.join(self.kit, "wizard", "SKILL.md"), "a") as f:
            f.write("tampered\n")
        _, problems = check_lock.check(self.lock, self.kit)
        self.assertIn("changed: wizard/SKILL.md", problems)

    def test_missing_and_extra_files_are_reported(self):
        os.remove(os.path.join(self.kit, "UNINSTALL.md"))
        extra = os.path.join(self.kit, "modules", "06-security-pack",
                             "new.md")
        with open(extra, "w") as f:
            f.write("new\n")
        _, problems = check_lock.check(self.lock, self.kit)
        self.assertIn("missing: UNINSTALL.md", problems)
        self.assertIn("not in lock: modules/06-security-pack/new.md",
                      problems)

    def test_wrong_commit_is_reported(self):
        git(self.kit, "-c", "user.email=t@example.invalid",
            "-c", "user.name=t", "commit", "-q", "--allow-empty",
            "-m", "later")
        _, problems = check_lock.check(self.lock, self.kit)
        self.assertTrue(any(p.startswith("commit:") for p in problems))

    def test_cli_exit_codes(self):
        self.assertEqual(check_lock.main(["--lock", self.lock,
                                          "--kit", self.kit]), 0)
        with open(os.path.join(self.kit, "UPGRADING.md"), "a") as f:
            f.write("x\n")
        self.assertEqual(check_lock.main(["--lock", self.lock,
                                          "--kit", self.kit]), 1)


class RealLock(unittest.TestCase):
    def test_lock_is_well_formed(self):
        meta, files = check_lock.read_lock(LOCK)
        self.assertRegex(meta["commit"], r"^[0-9a-f]{40}$")
        self.assertTrue(files)
        for rel in check_lock.COVERED:
            self.assertTrue(any(f == rel or f.startswith(rel + "/")
                                for f in files), rel)

    @unittest.skipUnless(os.environ.get("KIT_CHECKOUT"),
                         "set KIT_CHECKOUT to check the real lock")
    def test_lock_matches_kit_checkout(self):
        _, problems = check_lock.check(LOCK, os.environ["KIT_CHECKOUT"])
        self.assertEqual(problems, [])

    def test_docs_name_the_locked_pin(self):
        meta, _ = check_lock.read_lock(LOCK)
        for path in (WIZARD, os.path.join(ROOT, "README.md"),
                     os.path.join(ROOT, "manifest-profile.yaml")):
            text = read(path)
            self.assertIn(meta["tag"], text, path)
        self.assertIn(meta["commit"], read(WIZARD))


class OverlayText(unittest.TestCase):
    """Lessons from the rc test installs, kept as checks."""

    def setUp(self):
        self.wizard = read(WIZARD)
        self.skill = read(SKILL)

    def test_routines_read_the_state_doc_only(self):
        self.assertIn("Read the Claude Doc <doc id> (the kit state doc)",
                      self.wizard)
        self.assertIn("and nothing else of the kit", self.wizard)

    def test_nothing_due_is_one_line(self):
        self.assertIn("post only\n  this one line", self.wizard)

    def test_spend_check_is_due_only_on_its_date(self):
        self.assertIn("If today\n  is on or after the doc's next "
                      "spend-check date", self.wizard)

    def test_test_fire_carries_no_extra_text(self):
        self.assertIn("no extra text", self.wizard)
        self.assertIn("no extra text", self.skill)

    def test_no_main_chat_routine_owner(self):
        text = (self.wizard + self.skill).lower()
        self.assertNotRegex(text, r"main chat (creates|owns) (the )?routines")

    def test_skill_checks_the_lock(self):
        self.assertIn("tools/check_lock.py", self.skill)
        self.assertIn("lock: ok", self.skill)

    def test_five_rules_and_front_door(self):
        block = self.wizard.split("**The five rules**", 1)[1]
        block = block.split("Not offered", 1)[0]
        self.assertEqual(len(re.findall(r'^   - "', block, re.M)), 5)
        self.assertIn("**The front door**", self.wizard)
        self.assertIn("go in the user's main chat", self.wizard)

    def test_lean_module_00(self):
        self.assertIn("Module 00: lean, as reference text", self.wizard)
        self.assertIn("Not installed: `skills/goal-loop/SKILL.md`",
                      self.wizard)

    def test_git_wording(self):
        self.assertIn("safe.directory", self.skill)
        self.assertNotIn("safe.directory=*`.", self.skill)
        self.assertIn("resolves to", self.wizard)


if __name__ == "__main__":
    unittest.main()
