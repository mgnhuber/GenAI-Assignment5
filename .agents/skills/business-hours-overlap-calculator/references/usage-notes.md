# Usage Notes

- Treat the interval as inclusive at the start and exclusive at the end.
- Assume each business-hours window stays within one calendar day.
- Convert all local windows to UTC before intersecting them.
- Reject schedules where the start time is the same as or later than the end time.
