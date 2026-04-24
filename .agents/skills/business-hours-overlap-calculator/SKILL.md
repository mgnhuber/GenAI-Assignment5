---
name: business-hours-overlap-calculator
description: Find overlapping working hours between two time zones for scheduling and coordination. Use when Codex needs to compare business-hour windows for two people, teams, or offices in different time zones, identify shared meeting availability, or calculate the overlap between two workday schedules on a specific date or weekday.
---

# Business Hours Overlap Calculator

Use this skill to determine the shared working-time window between exactly two time zones.
The bundled Python script is the core of the workflow and should be used for the deterministic calculation whenever Python is available.

## When To Use The Skill

- Use this skill when the task is to find when two people or offices are both working.
- Use this skill when the user gives two time zones and two working-hour ranges and wants the overlap.
- Use this skill when planning meetings, handoffs, support coverage, or collaboration windows across two regions.
- Use this skill when the result should be a concrete overlapping time block, or a statement that no overlap exists.

## When Not To Use The Skill

- Do not use this skill for more than two time zones unless the user explicitly wants pairwise comparison only.
- Do not use this skill for full calendar scheduling, recurring meeting optimization, or availability that depends on holidays, PTO, or custom exceptions.
- Do not use this skill when the task is only to convert one time from one zone to another.
- Do not use this skill if the user needs legal, payroll, or labor-policy guidance rather than time-window overlap.

## Expected Inputs

- Time zone for participant A, using an IANA time zone such as `America/New_York`.
- Working start and end time for participant A, such as `09:00` to `17:00`.
- Time zone for participant B, using an IANA time zone such as `Europe/London`.
- Working start and end time for participant B.
- The date to evaluate, or a clearly stated weekday context if the task is framed around a typical workday.
- Optional preferred output zone if the user wants the final answer shown in one specific time zone.

## Step-By-Step Instructions

1. Confirm there are exactly two time zones and a working-hour window for each one.
2. Normalize all times into a consistent 24-hour format such as `HH:MM`.
3. Confirm which date should be used for the comparison, because daylight saving offsets can change by date.
4. Run `scripts/calculate_overlap.py` with the date and both `--tz` entries so the script performs the timezone conversion and overlap calculation.
5. Let the script convert both local working-hour windows into UTC ranges and compute the overlap deterministically.
6. Read the script output and check whether it reports an overlap or no overlap.
7. If overlap exists, present the overlap start, overlap end, and duration clearly.
8. If no overlap exists, say so explicitly.
9. Present the result in a user-friendly way, ideally in UTC and at least one local time zone relevant to the user.

## Expected Output Format

- Provide a short summary sentence stating whether overlap exists.
- If overlap exists, include:
  - overlap start time
  - overlap end time
  - overlap duration
  - the time zone used for the final display
- If helpful, show the same overlap in both local time zones.
- If no overlap exists, explicitly say `No overlapping working hours found.`

Example structure:

```powershell
Overlap found.
Start: 2026-04-24 13:00 UTC
End:   2026-04-24 16:00 UTC
Duration: 3:00:00
```

## Important Limitations And Checks

- This skill is designed for exactly two time zones, not a general multi-party scheduling problem.
- Check that each time zone is valid and preferably expressed as an IANA zone name.
- Check that each start time is earlier than its corresponding end time.
- Assume each working window stays within a single calendar day unless the user explicitly asks for overnight shifts.
- Be careful around daylight saving time transitions; always use the requested date when computing offsets.
- If the user gives ambiguous abbreviations such as `EST` or `IST`, clarify or map them cautiously before calculating.
- If only one person's hours are given, do not guess the other schedule unless the user already established a default.
- For deterministic calculation, use the bundled Python script at `scripts/calculate_overlap.py` as the primary computation step.

## Script

Run:

```powershell
python scripts/calculate_overlap.py --date 2026-04-24 --tz America/New_York 09:00 17:00 --tz Europe/London 09:00 17:30
```

If Python is unavailable in the environment, follow the same logic manually: convert both windows to UTC, intersect them, and report the result.

## Reference

Read `references/usage-notes.md` for quick reminders about assumptions and overlap handling.
