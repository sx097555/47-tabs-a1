#!/usr/bin/env python3
"""Entry for make.fun's "47 Tabs, One Typo" bounty.

Writes one funny line -- the reason an AI agent gives for opening
47 browser tabs to fix a single typo -- to /output/entry.txt.
"""

import os

ENTRY = "The typo was in the word 'public,' and I opened 47 tabs to make sure none of them say 'pubic' — three of them do."

# The gate requires /output/entry.txt to be 1-200 characters of UTF-8
# text, not only white space. Fail loudly here rather than submitting
# an invalid entry.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
