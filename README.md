# GPT Guide

This repository contains the GPT-5.5 prompting guide and a Codex skill for translating English Markdown articles into Chinese-English bilingual articles while preserving the original formatting.

## Files

- `GPT-5.5 prompting guide.md`: English source article.
- `GPT-5.5 prompting guide-zh.md`: Chinese-English bilingual version.
- `skills/translate-bilingual-article/`: Codex skill for format-preserving bilingual translation.

## Install the Skill

Copy the skill folder into your Codex skills directory:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/translate-bilingual-article "${CODEX_HOME:-$HOME/.codex}/skills/"
```

Restart Codex or refresh the session if your environment requires it.

## Use the Skill

Invoke the skill when you want to translate an English Markdown article into a bilingual Chinese-English version:

```text
Use $translate-bilingual-article to translate this English Markdown article into a bilingual Chinese-English version while preserving its format.
```

Example request:

```text
Use $translate-bilingual-article on GPT-5.5 prompting guide.md and write the result to GPT-5.5 prompting guide-zh.md.
```

The skill keeps the English source visible, inserts Simplified Chinese translations next to the matching Markdown blocks, and preserves headings, lists, links, code fences, tables, and block order.

## Validate a Translation

After generating a bilingual Markdown file, run:

```bash
python3 skills/translate-bilingual-article/scripts/check_bilingual_markdown.py \
  "GPT-5.5 prompting guide.md" \
  "GPT-5.5 prompting guide-zh.md"
```

The checker confirms that the original English lines remain present in order and that basic Markdown structures such as code fences and tables are still well formed.
