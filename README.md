# Text Cleaner

## 概要 / Overview


Text Cleanerは、テキストの行末の空白や連続する空行を整理するPython製コマンドラインツールです。  
重複した行の削除や空行の削除にも対応しています。

Text Cleaner is a Python command-line tool that cleans trailing whitespace and repeated blank lines.  
It also supports removing duplicate lines and empty lines.

## 機能 / Features

- 行末の空白を削除 / Remove trailing whitespace
- 連続する空行を整理 / Remove repeated blank lines
- 重複した行を削除 / Remove duplicate lines
- 空行をすべて削除 / Remove all empty lines
- 標準入力と標準出力に対応 / Supports standard input and output

## インストール / Installation

```bash
$ git clone git@github.com:riiita44/text-cleaner.git
$ cd text-cleaner
$ chmod +x text_cleaner test.bash
```

## 使用方法 / Usage

### 通常のテキスト整理 / Basic Text Cleaning

```bash
$ echo "Hello   " | ./text_cleaner
Hello
```

### 重複行の削除/ Remove Duplicate Lines

```bash
$ printf "Apple\nBanana\nApple\n" | ./text_cleaner -r
Apple
Banana
```

### 空行の削除 / Remove Empty Lines

```bash
$ printf "Apple\n\nBanana\n" | ./text_cleaner -e
Apple
Banana
```

### 重複行と空行の同時削除/ Remove Duplicate and Empty Lines

```bash
$ printf "Apple\n\nBanana\nApple\n" | ./text_cleaner -r -e
Apple
Banana
```

### ヘルプ / Help

```bash
$ ./text_cleaner -h
```

## オプション / Options

| オプション / Option | 説明 / Description |
|---|---|
| `-r` | 重複した行を削除する / Remove duplicate lines |
| `-e` | 空行をすべて削除する / Remove all empty lines |
| `-h` | ヘルプを表示する / Show help |

## テスト / Tests

```bash
$ ./test.bash
```

## ライセンス / License

- MIT License
- Copyright (c) 2026 RYOTA OKANO

## 作者 / Author

Created by RYOTA OKANO

## 開発環境 / Development Environment

- OS: Ubuntu 24.04
- Language: Python 3
- Version Control: Git