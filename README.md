# Assignment 5: Business Hours Overlap Calculator Skill

## Video Overview
https://youtu.be/CHogg78gQjs

## What The Skill Does

This project includes a Codex-style project-level skill named `business-hours-overlap-calculator`.
The skill helps an agent find overlapping working hours between two time zones.
It is designed for scheduling tasks such as identifying shared meeting windows between two people, teams, or offices.

The skill lives in:

- `.agents/skills/business-hours-overlap-calculator/`

Its main components are:

- `SKILL.md` for the skill instructions and triggering description
- `scripts/calculate_overlap.py` for the deterministic overlap calculation
- `references/usage-notes.md` and `references/demo-usage.md` for supporting guidance and examples

## Why I Chose It

I chose this skill because it is narrow, practical, and a good fit for the assignment requirements.
It has a clear use case, a clear boundary, and a deterministic core that should be handled by code rather than prose.

This was a strong choice because:

- the task is easy for an agent to recognize from natural language requests
- the calculation depends on time zone conversion and date-specific offsets
- a Python script can reliably handle the structured part of the task
- the skill can demonstrate both successful use and appropriate limitation

## How To Use It

The skill is intended to activate when a request asks for overlapping working hours between two time zones.

Examples of prompts that should trigger it:

- "Find the overlap between New York 9:00-17:00 and London 9:00-17:30 on 2026-04-24."
- "When are San Francisco and Berlin both working on Monday if each works 9 to 5 local time?"
- "What shared business hours do these two offices have?"

The agent should use the skill when the request includes:

- exactly two time zones
- a working-hour range for each one
- a date or enough context to determine the date being evaluated

The main skill file is:

- [SKILL.md](C:/Users/mgnhu/OneDrive/Documents/Johns%20Hopkins/Generative%20AI/Assignment5/.agents/skills/business-hours-overlap-calculator/SKILL.md)

## What The Script Does

The Python script is:

- [calculate_overlap.py](C:/Users/mgnhu/OneDrive/Documents/Johns%20Hopkins/Generative%20AI/Assignment5/.agents/skills/business-hours-overlap-calculator/scripts/calculate_overlap.py)

This script is the core deterministic part of the workflow.
It is not decorative. The skill depends on it to perform the actual overlap calculation.

The script:

- parses the date and two time-zone schedule windows
- validates that exactly two schedules were provided
- validates that start time is earlier than end time
- converts each local schedule into UTC
- computes the overlap interval
- reports either the overlap window and duration or that no overlap exists
- prints the overlap in UTC and in both local time zones

Example command:

```powershell
& "C:\Users\mgnhu\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" ".agents\skills\business-hours-overlap-calculator\scripts\calculate_overlap.py" --date 2026-04-24 --tz America/New_York 09:00 17:00 --tz Europe/London 09:00 17:30
```

Example output:

```text
Overlap start: 2026-04-24 13:00 UTC
Overlap end:   2026-04-24 16:30 UTC
Duration:      3:30:00
In America/New_York: 2026-04-24 09:00 EDT to 2026-04-24 12:30 EDT
In Europe/London: 2026-04-24 14:00 BST to 2026-04-24 17:30 BST
```

## What Worked Well

Several parts of this project worked well:

- The skill name and description are specific enough to make the skill discoverable.
- The problem scope is clear, so the agent can tell when to use the skill and when not to use it.
- The Python script handles the structured computation reliably.
- The script and the skill instructions align with each other.
- The demo covered a normal case, an edge case, and a cautious case.
- The cautious case is enforced both in prose and in code, which helps prevent overreach.

## What Limitations Remain

There are still some limitations:

- The skill is intentionally limited to exactly two time zones.
- It does not handle holidays, PTO, custom recurring schedules, or calendar integration.
- It assumes each work window stays within one day and does not yet support overnight shifts.
- It depends on valid IANA time zone names for best results.
- Ambiguous abbreviations such as `EST` or `IST` may still require clarification.
- It does not solve general multi-party scheduling.

These limitations are acceptable for this assignment because the goal was to build a focused skill with a meaningful script, not a full scheduling system.
