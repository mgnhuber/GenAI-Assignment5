# Skill Demo

## Discoverability

- Skill name: `business-hours-overlap-calculator`
- Description trigger: "Find overlapping working hours between two time zones for scheduling and coordination..."
- Why it is discoverable: the name is specific, and the description explicitly mentions two time zones, shared meeting availability, and overlap calculation.

## Prompt 1: Normal Case

User prompt:

`Find the overlap between New York working hours 9:00-17:00 and London working hours 9:00-17:30 on 2026-04-24.`

Why the agent should activate the skill:

- The request is about overlapping working hours.
- The request contains exactly two time zones.
- The request includes working-hour windows and a specific date.

Script used:

```powershell
python scripts/calculate_overlap.py --date 2026-04-24 --tz America/New_York 09:00 17:00 --tz Europe/London 09:00 17:30
```

Observed script output:

```text
Overlap start: 2026-04-24 13:00 UTC
Overlap end:   2026-04-24 16:30 UTC
Duration:      3:30:00
In America/New_York: 2026-04-24 09:00 EDT to 2026-04-24 12:30 EDT
In Europe/London: 2026-04-24 14:00 BST to 2026-04-24 17:30 BST
```

Useful final assistant answer:

`The two schedules overlap for 3 hours 30 minutes. The shared window is 13:00-16:30 UTC, which is 09:00-12:30 in New York and 14:00-17:30 in London.`

## Prompt 2: Edge Case

User prompt:

`Do Los Angeles 9:00-10:00 and Tokyo 9:00-10:00 have any overlap on 2026-04-24?`

Why the agent should activate the skill:

- The request still matches the skill exactly.
- It is a valid overlap question with two time zones and a date.
- The likely result is no overlap, which is an expected edge case.

Script used:

```powershell
python scripts/calculate_overlap.py --date 2026-04-24 --tz America/Los_Angeles 09:00 10:00 --tz Asia/Tokyo 09:00 10:00
```

Observed script output:

```text
No overlapping business hours found.
```

Useful final assistant answer:

`There is no overlap between those working windows on 2026-04-24.`

## Prompt 3: Cautious Or Limited Case

User prompt:

`Find one meeting time that works for New York, London, and Tokyo business hours.`

Why the agent should be cautious:

- The skill is defined for exactly two time zones.
- The skill description and limitations say it should not be used as a general multi-party scheduling tool.
- The assistant should partially decline or narrow the scope instead of pretending the skill fully supports the request.

Recommended assistant behavior:

`This skill is limited to comparing two time zones at a time, so I should not treat this as a full three-way overlap solver. I can compare the time zones pairwise, or you can choose which two locations you want me to evaluate first.`

Guardrail script check:

```powershell
python scripts/calculate_overlap.py --date 2026-04-24 --tz America/New_York 09:00 17:00 --tz Europe/London 09:00 17:30 --tz Asia/Tokyo 09:00 18:00
```

Observed script output:

```text
Input error: Expected exactly 2 schedule windows, got 3.
```

Why this is a good limitation:

- The assistant has clear instructions not to overreach.
- The script enforces the same boundary deterministically.
- The user receives a helpful limitation rather than a misleading answer.
