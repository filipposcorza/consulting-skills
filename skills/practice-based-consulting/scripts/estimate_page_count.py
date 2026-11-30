#!/usr/bin/env python3
"""
Estimate the number of A5 pages a Markdown text will occupy.

Assumptions:
- A5 page: 148 × 210 mm
- Font size: 11pt, single spacing
- Characters per page (with spaces): ~1800 (generous) to ~2500 (dense)
- Adjustable via command‑line arguments.

Usage:
    python3 estimate_page_count.py <path/to/file.md>
    python3 estimate_page_count.py --text \"raw text here\"
    python3 estimate_page_count.py --chars-per-page 2000 <file>

Output:
    Characters (with spaces): X
    Words: Y
    Lines: Z
    Pages (dense): A
    Pages (generous): B
"""

import sys
import re
import argparse

def count_text(text):
    chars = len(text)
    words = len(re.findall(r'\b\w+\b', text))
    lines = text.count('\n') + 1
    return chars, words, lines

def estimate_pages(chars, chars_per_page_low=2500, chars_per_page_high=1800):
    pages_low = chars / chars_per_page_low
    pages_high = chars / chars_per_page_high
    return pages_low, pages_high

def main():
    parser = argparse.ArgumentParser(description='Estimate A5 page count for Markdown text.')
    parser.add_argument('file', nargs='?', help='Path to Markdown file')
    parser.add_argument('--text', help='Raw text string')
    parser.add_argument('--chars-per-page-low', type=int, default=2500,
                        help='Characters per page (dense layout)')
    parser.add_argument('--chars-per-page-high', type=int, default=1800,
                        help='Characters per page (generous layout)')
    args = parser.parse_args()

    if args.text:
        content = args.text
    elif args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print(f'Error reading file: {e}', file=sys.stderr)
            sys.exit(1)
    else:
        # Read from stdin
        content = sys.stdin.read()

    chars, words, lines = count_text(content)
    pages_low, pages_high = estimate_pages(chars,
                                           args.chars_per_page_low,
                                           args.chars_per_page_high)

    print(f'Characters (with spaces): {chars}')
    print(f'Words: {words}')
    print(f'Lines: {lines}')
    print(f'Pages (dense, {args.chars_per_page_low} chars/page): {pages_low:.2f}')
    print(f'Pages (generous, {args.chars_per_page_high} chars/page): {pages_high:.2f}')
    print(f'Approximately {int(round(pages_low))}-{int(round(pages_high))} pages.')

if __name__ == '__main__':
    main()