#!/usr/bin/env python3
"""
md-toc-gen — Generate a Table of Contents from a Markdown file.

Reads a Markdown file (or stdin), extracts headings (# to ######),
and prints a nested bullet list suitable for use as a Table of Contents.

Usage:
    python3 md_toc_gen.py README.md
    cat README.md | python3 md_toc_gen.py
    python3 md_toc_gen.py README.md --max-depth 3 --skip-top

Zero dependencies. Single file.
"""

import re
import sys


def extract_headings(lines, max_depth=6, skip_top=False):
    """Extract heading level, text, and line number from markdown lines.
    Skips headings inside fenced code blocks."""
    heading_pat = re.compile(r'^(#{1,6})\s+(.+)$')
    headings = []
    in_code_block = False
    for lineno, line in enumerate(lines, 1):
        stripped = line.rstrip('\n').rstrip('\r')
        # Toggle fenced code blocks (``` or ~~~)
        if re.match(r'^(`{3,}|~{3,})\s*', stripped):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        m = heading_pat.match(stripped)
        if not m:
            continue
        level = len(m.group(1))
        if level > max_depth:
            continue
        text = m.group(2).strip()
        # Strip inline formatting for readability
        text = re.sub(r'`([^`]+)`', r'\1', text)
        text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
        text = re.sub(r'\*(.+?)\*', r'\1', text)
        # Skip top-level title (first # heading) if --skip-top
        if skip_top and level == 1:
            continue
        headings.append((level, text, lineno))
    return headings


def slugify(text):
    """Convert heading text to a GitHub-style anchor."""
    slug = text.lower().strip()
    # Replace non-alphanumeric with hyphens
    slug = re.sub(r'[^a-z0-9\u4e00-\u9fff\- ]', '', slug)
    slug = slug.replace(' ', '-')
    slug = re.sub(r'-+', '-', slug)
    slug = slug.strip('-')
    return slug


def format_toc(headings):
    """Format extracted headings as a nested bullet TOC."""
    lines = []
    for level, text, lineno in headings:
        indent = '  ' * (level - 1)
        anchor = slugify(text)
        lines.append(f'{indent}- [{text}](#{anchor})')
    return lines


def main():
    max_depth = 6
    skip_top = False
    write_mode = False
    append_to_file = False

    args = [a for a in sys.argv[1:] if a]
    files = []
    i = 0
    while i < len(args):
        if args[i] == '--max-depth' and i + 1 < len(args):
            max_depth = int(args[i + 1])
            i += 2
        elif args[i] == '--skip-top':
            skip_top = True
            i += 1
        elif args[i] == '--write':
            write_mode = True
            i += 1
        elif args[i] == '--append':
            write_mode = True
            append_to_file = True
            i += 1
        elif args[i].startswith('-'):
            print(f'Unknown option: {args[i]}', file=sys.stderr)
            sys.exit(1)
        else:
            files.append(args[i])
            i += 1

    if files:
        for fpath in files:
            try:
                with open(fpath, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
            except FileNotFoundError:
                print(f'File not found: {fpath}', file=sys.stderr)
                sys.exit(1)
            headings = extract_headings(lines, max_depth, skip_top)
            toc = format_toc(headings)
            if not toc:
                print(f'No headings found in {fpath}', file=sys.stderr)
                sys.exit(1)

            output = '\n'.join(toc) + '\n'

            if write_mode:
                marker = '<!-- TOC -->'
                if append_to_file:
                    with open(fpath, 'a', encoding='utf-8') as f:
                        f.write('\n## Table of Contents\n\n')
                        f.write(output)
                    print(f'Appended TOC to {fpath}')
                else:
                    content = ''.join(lines)
                    if marker in content:
                        parts = content.split(marker, 2)
                        if len(parts) >= 3:
                            content = (parts[0] + marker + '\n' + output + marker + parts[2])
                        else:
                            content = parts[0] + marker + '\n' + output + marker
                    else:
                        idx = content.find('\n', content.find('# '))
                        if idx == -1:
                            idx = content.find('\n')
                        if idx != -1:
                            content = content[:idx+1] + '\n' + output + content[idx+1:]
                        else:
                            content = content + '\n' + output
                    with open(fpath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f'Wrote TOC to {fpath}')
            else:
                print(output, end='')
    else:
        lines = sys.stdin.readlines()
        if not lines:
            print('No input', file=sys.stderr)
            sys.exit(1)
        headings = extract_headings(lines, max_depth, skip_top)
        toc = format_toc(headings)
        if not toc:
            print('No headings found', file=sys.stderr)
            sys.exit(1)
        print('\n'.join(toc))


if __name__ == '__main__':
    main()
