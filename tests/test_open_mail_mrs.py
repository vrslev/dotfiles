import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "bin/source-control/open-mail-mrs"
OPEN_MAIL_MRS = runpy.run_path(str(SCRIPT))


class ReviewMessageTests(unittest.TestCase):
    def summary(self, *bodies: str) -> list[str]:
        notifications = [
            OPEN_MAIL_MRS["Notification"](
                message_id=str(index), account_id="1", account_name="Mail",
                project_path="example/docs", mr_iid="1", host="gitlab.example.test",
                subject="Docs | Example (!1)", sender="Reviewer <reviewer@example.test>",
                date_received=f"1 January 2026 at 12:00:{index:02d}", read=False,
                body=(body + "\n— \nView it on GitLab. \nYou're receiving this email because...").replace("\n", "\u2028"),
                reason="reviewer",
            )
            for index, body in enumerate(bodies)
        ]
        with patch.dict(os.environ, NO_COLOR="1"):
            return OPEN_MAIL_MRS["summary_lines"]([notifications], [])

    def test_same_minute_replies_show_full_messages_without_the_diff(self) -> None:
        header = "Reviewer commented on a discussion on docs/guide.md: \n"
        diff = "8 \n8 \n context\n9 \n\n-old content\n\n9 \n+" + "new content " * 15 + "\n"
        first = (
            "Можно добавить пример с несколькими файлами? Сейчас в инструкции показано, "
            "как открыть один файл, но не совсем понятно, что делать с остальными."
        )
        second = "I added an example.\nThanks!"
        lines = self.summary(header + diff + first, header + diff + second)
        self.assertEqual(lines[-5:], [
            "   ● Jan 01 12:00 DISCUSS  Reviewer · guide.md",
            "      " + first,
            "   ● Jan 01 12:00 DISCUSS  Reviewer · guide.md",
            "      I added an example.",
            "      Thanks!",
        ])

    def test_new_discussion_with_added_lines_preserves_numbered_message(self) -> None:
        lines = self.summary("Reviewer started a new discussion on path/file.py: \n\n1 \n+foo\n\n2 \n+\n42\nis the answer")
        self.assertIn("DISCUSS  Reviewer · file.py", lines[-3])
        self.assertEqual(lines[-2:], ["      42", "      is the answer"])

    def test_general_notes_keep_their_text_and_kind(self) -> None:
        lines = self.summary(
            "Reviewer started a new discussion:\nFirst question",
            "Reviewer commented on a discussion:\nReply",
            "Reviewer commented:\nThis discussion is approved.",
        )
        self.assertIn("DISCUSS  Reviewer", lines[-6])
        self.assertIn("DISCUSS  Reviewer", lines[-4])
        self.assertIn("COMMENT  Reviewer", lines[-2])
        self.assertEqual(lines[-5::2], ["      First question", "      Reply", "      This discussion is approved."])

    def test_only_duplicate_status_events_collapse_within_the_minute(self) -> None:
        approval = "Merge request !1 was approved by Reviewer."
        reply = "Reviewer commented on a discussion: Done."
        lines = self.summary(approval, approval, reply, reply)
        self.assertEqual(sum("APPROVED" in line for line in lines), 1)
        self.assertEqual(lines.count("      Done."), 2)


class SummaryScrollTests(unittest.TestCase):
    def test_messages_wrap_at_words_with_indented_continuations(self) -> None:
        rows = OPEN_MAIL_MRS["wrap_summary"](["      hello мир 界界 1234567890"], 14)
        self.assertEqual(rows, ["      hello", "      мир 界界", "      12345678", "      90"])

    def test_wrapped_rows_keep_color_and_wide_characters(self) -> None:
        color = "\033[36m"
        reset = "\033[0m"
        lines = [f"{color}ab界c\u0301de{reset}", "", "next"]
        rows = OPEN_MAIL_MRS["wrap_summary"](lines, 4)
        self.assertEqual(rows, [f"{color}ab界{reset}", f"{color}c\u0301de{reset}", "", "next"])

    def test_scroll_accepts_split_keys_and_respects_viewport_bounds(self) -> None:
        scroll = OPEN_MAIL_MRS["scroll_summary"]
        offset, pending = scroll(b"\033[6", 0, 5, 8)
        self.assertEqual((offset, pending), (0, b"\033[6"))
        self.assertEqual(scroll(pending + b"~\033OB", offset, 5, 8), (6, b""))
        self.assertEqual(scroll(b"\033[6~\033OA", 6, 5, 8), (7, b""))
        self.assertEqual(scroll(b"\033[H\033[A", 7, 5, 8), (0, b""))
