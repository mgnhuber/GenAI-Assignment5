from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date, datetime, time
from zoneinfo import ZoneInfo
from zoneinfo import ZoneInfoNotFoundError


@dataclass(frozen=True)
class ScheduleWindow:
    timezone: str
    start: time
    end: time


def parse_clock(value: str) -> time:
    return datetime.strptime(value, "%H:%M").time()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Calculate the overlap between business-hour windows in multiple time zones."
    )
    parser.add_argument(
        "--date",
        required=True,
        help="Calendar date to evaluate, in YYYY-MM-DD format.",
    )
    parser.add_argument(
        "--tz",
        action="append",
        nargs=3,
        metavar=("TIMEZONE", "START", "END"),
        required=True,
        help="One schedule window as timezone start end, for example: --tz America/New_York 09:00 17:00",
    )
    return parser.parse_args()


def load_windows(raw_windows: list[list[str]]) -> list[ScheduleWindow]:
    if len(raw_windows) != 2:
        raise ValueError(
            f"Expected exactly 2 schedule windows, got {len(raw_windows)}."
        )

    windows: list[ScheduleWindow] = []
    for timezone_name, start_text, end_text in raw_windows:
        start = parse_clock(start_text)
        end = parse_clock(end_text)
        if start >= end:
            raise ValueError(
                f"Expected start time earlier than end time for {timezone_name}, got {start_text}-{end_text}."
            )
        windows.append(ScheduleWindow(timezone=timezone_name, start=start, end=end))
    return windows


def to_utc_range(target_date: date, window: ScheduleWindow) -> tuple[datetime, datetime]:
    tz = ZoneInfo(window.timezone)
    local_start = datetime.combine(target_date, window.start, tzinfo=tz)
    local_end = datetime.combine(target_date, window.end, tzinfo=tz)
    return local_start.astimezone(ZoneInfo("UTC")), local_end.astimezone(ZoneInfo("UTC"))


def format_dt(value: datetime) -> str:
    return value.strftime("%Y-%m-%d %H:%M %Z")


def render_in_timezone(value: datetime, timezone_name: str) -> str:
    return format_dt(value.astimezone(ZoneInfo(timezone_name)))


def main() -> int:
    try:
        args = parse_args()
        target_date = date.fromisoformat(args.date)
        windows = load_windows(args.tz)
        utc_windows = [to_utc_range(target_date, window) for window in windows]
    except ValueError as exc:
        print(f"Input error: {exc}")
        return 1
    except ZoneInfoNotFoundError as exc:
        print(f"Timezone error: {exc}")
        return 1

    overlap_start = max(start for start, _ in utc_windows)
    overlap_end = min(end for _, end in utc_windows)

    if overlap_start >= overlap_end:
        print("No overlapping business hours found.")
        return 0

    duration = overlap_end - overlap_start
    first_tz = windows[0].timezone
    second_tz = windows[1].timezone
    print(f"Overlap start: {format_dt(overlap_start)}")
    print(f"Overlap end:   {format_dt(overlap_end)}")
    print(f"Duration:      {duration}")
    print(f"In {first_tz}: {render_in_timezone(overlap_start, first_tz)} to {render_in_timezone(overlap_end, first_tz)}")
    print(f"In {second_tz}: {render_in_timezone(overlap_start, second_tz)} to {render_in_timezone(overlap_end, second_tz)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
