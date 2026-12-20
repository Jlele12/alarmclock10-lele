#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review (u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5).

The entry text is fixed: no network, no randomness, every run writes the
same bytes so both graded runs match exactly.
"""
import pathlib

LINE = (
'''
Alarm clock review: five stars, rings on time every single day, and has successfully ended every dream I have ever had since 2019.
'''
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
