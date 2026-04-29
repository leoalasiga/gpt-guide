---
name: translate-bilingual-article
description: Translate English Markdown articles into Chinese-English bilingual editions while preserving the original structure and Markdown formatting. Use when the user asks to translate a high-quality English article, guide, essay, newsletter, documentation page, or Markdown file into a bilingual Chinese/English version without changing the original format, headings, lists, links, code fences, tables, or block structure.
---

# Translate Bilingual Article

## Goal

Create a bilingual Markdown article by keeping the English source visible and inserting faithful Chinese translations next to the corresponding source blocks.

Default output order: English first, Chinese second.

## Workflow

1. Read the full source before translating. Identify Markdown blocks: headings, paragraphs, list items, blockquotes, tables, code fences, frontmatter, images, and links.
2. Preserve the original English content, Markdown markers, and block order unless the user explicitly asks for a Chinese-only version.
3. Insert the Chinese translation immediately after the source block, mirroring the Markdown shape of that block.
4. Translate meaning, tone, and argument flow faithfully. Prefer clear Chinese over word-for-word calques, but do not add new claims, examples, sections, explanations, or commentary.
5. Run `scripts/check_bilingual_markdown.py <original.md> <bilingual.md>` when working with files. Fix any reported structure issues before finalizing.

## Formatting Rules

- Headings: preserve the original heading marker and English heading text, then append the Chinese translation on the same heading line so the section tree does not double. If the heading is a product name or proper title that should remain untouched, keep it as-is and add a short Chinese subtitle or translated description below.
- Paragraphs: keep the original paragraph, add one translated paragraph below it.
- Lists: keep each original list item, add the translated list item directly below it using the same list marker style.
- Numbered lists: preserve the original numbers unless the surrounding document uses automatic `1.` numbering throughout.
- Blockquotes: keep the `>` marker and mirror the quote structure in the translation.
- Tables: keep the original table, then add a translated table below it with the same column count and alignment row.
- Links: preserve the URL. Translate visible link text only when it is natural-language text.
- Images: keep image URLs and paths unchanged. Translate alt text only if it is meaningful prose.
- Inline code, API names, variable names, command flags, model names, product names, and file paths: keep them unchanged.
- Code fences: keep executable code, commands, config, JSON, YAML, and logs unchanged. For prose prompt examples inside code fences, keep the original fenced block, then add a second fenced block containing the Chinese translation.
- Frontmatter: preserve machine-readable metadata exactly unless the user asks to localize it.

## Translation Style

- Use natural, publication-quality Simplified Chinese.
- Keep technical terms precise. Retain common English terms in parentheses on first use when helpful, for example `检索预算（retrieval budget）`.
- Keep the author's stance and rhythm. Do not make neutral text more promotional, casual, or dramatic.
- Prefer concise Chinese sentence structure. Split overly long English sentences when it improves readability without changing meaning.
- Preserve intentional emphasis, warnings, and contrast markers such as **bold**, italics, and inline code.

## Quality Check

Before finalizing, verify:

- Every English source block is still present in the same order. Headings may contain appended Chinese text after the preserved English heading.
- The bilingual output can be read block by block without losing context.
- Markdown rendering will not break because of unclosed code fences, malformed tables, or broken links.
- No Chinese translation was inserted inside executable code, commands, structured data, URLs, or file paths.
- The final answer contains only the translated artifact or the file paths changed, unless the user asks for commentary.
