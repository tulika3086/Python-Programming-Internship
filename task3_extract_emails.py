#!/usr/bin/env python3
"""Extract email addresses from a text file and save them to emails.txt"""
import re
import sys

EMAIL_RE = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')


def extract(src='source.txt', out='emails.txt'):
    try:
        with open(src, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print('Source file not found:', src)
        return
    emails = sorted(set(EMAIL_RE.findall(text)))
    if not emails:
        print('No emails found in', src)
        return
    with open(out, 'w', encoding='utf-8') as f:
        for e in emails:
            f.write(e + '\n')
    print(f'Found {len(emails)} email(s). Saved to {out}')


if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else 'source.txt'
    out = sys.argv[2] if len(sys.argv) > 2 else 'emails.txt'
    extract(src, out)
