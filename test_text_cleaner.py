# SPDX-FileCopyrightText: 2026 RYOTA OKANO
# SPDX-License-Identifier: MIT

import unittest
import subprocess


class TestTextCleaner(unittest.TestCase):

    def test_basic_cleaning(self):
        """行末の空白と連続する空行を整理する"""
        result = subprocess.run(
            ["./text_cleaner"],
            input="Hello   \n\n\nPython   \n",
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Hello\n\nPython\n")

    def test_remove_duplicates(self):
        """重複した行を削除する"""
        result = subprocess.run(
            ["./text_cleaner", "-r"],
            input="Apple\nBanana\nApple\n",
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Apple\nBanana\n")

    def test_remove_empty(self):
        """空行をすべて削除する"""
        result = subprocess.run(
            ["./text_cleaner", "-e"],
            input="Apple\n\nBanana\n",
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Apple\nBanana\n")

    def test_help(self):
        """ヘルプを表示する"""
        result = subprocess.run(
            ["./text_cleaner", "-h"],
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("usage:", result.stdout)

    def test_empty_input(self):
        """空入力の場合、何も出力しない"""
        result = subprocess.run(
            ["./text_cleaner"],
            input="",
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")

    def test_whitespace_only(self):
        """空白だけの入力を整理する"""
        result = subprocess.run(
            ["./text_cleaner"],
            input="   \n\t\n",
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")

    def test_combined_options(self):
        """重複行削除と空行削除を同時に実行する"""
        result = subprocess.run(
            ["./text_cleaner", "-r", "-e"],
            input="Apple\n\nBanana\nApple\n",
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Apple\nBanana\n")

    def test_no_trailing_newline(self):
        """末尾に改行がない入力を処理する"""
        result = subprocess.run(
            ["./text_cleaner"],
            input="Hello",
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Hello\n")

    def test_trailing_tab(self):
        """行末のタブを削除する"""
        result = subprocess.run(
            ["./text_cleaner"],
            input="Hello\t \nPython\t\n",
            text=True,
            capture_output=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Hello\nPython\n")

    def test_invalid_option(self):
        """不正なオプションを指定した場合の処理"""
        result = subprocess.run(
            ["./text_cleaner", "--invalid"],
            input="Hello\n",
            text=True,
            capture_output=True
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertNotEqual(result.stderr, "")
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()