from __future__ import annotations

from datetime import date, datetime
from pathlib import Path
from typing import Any
import re
import sys

try:
    from openpyxl import load_workbook
    from openpyxl.utils import get_column_letter
except ImportError:
    print("Missing dependency: openpyxl\nInstall it with: py -m pip install openpyxl")
    sys.exit(1)

# The script is intended to sit in the repository root. It scans data/raw recursively.
ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data" / "raw"
OUTPUT_FILE = ROOT / "workbook_audit.txt"
PREVIEW_ROWS = 15
FIRST_COLUMNS = 14
LAST_COLUMNS = 4
MAX_CELL_LENGTH = 64

DATE_FORMATS = (
    "%b-%Y", "%b %Y", "%B-%Y", "%B %Y", "%Y-%m", "%Y-%m-%d",
    "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y", "%d %B %Y", "%d %b %Y",
)

MONTH_DATE_RE = re.compile(
    r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[ -]\d{4}$",
    re.IGNORECASE,
)


def short_value(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        result = value.isoformat()
    else:
        result = str(value).replace("\n", " ").replace("\r", " ").strip()
    if len(result) > MAX_CELL_LENGTH:
        result = result[: MAX_CELL_LENGTH - 3] + "..."
    return result


def parse_date(value: Any) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if not isinstance(value, str):
        return None
    candidate = value.strip()
    if not candidate:
        return None
    if not (MONTH_DATE_RE.match(candidate) or re.match(r"^\d{1,4}[-/]\d{1,2}[-/]\d{1,4}$", candidate)):
        return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(candidate, fmt).date()
        except ValueError:
            pass
    return None


def selected_columns(max_col: int) -> list[int]:
    # Show all columns for ordinary-width tables. For very wide CPI-style sheets,
    # show the first and last columns so the report remains manageable.
    if max_col <= FIRST_COLUMNS + LAST_COLUMNS:
        return list(range(1, max_col + 1))
    first = list(range(1, FIRST_COLUMNS + 1))
    last = list(range(max(FIRST_COLUMNS + 1, max_col - LAST_COLUMNS + 1), max_col + 1))
    return first + last


def inspect_sheet(ws: Any, lines: list[str]) -> None:
    max_row = ws.max_row or 0
    max_col = ws.max_column or 0
    lines.append(f"  Sheet: {ws.title!r} | visibility: {ws.sheet_state} | reported size: {ws.calculate_dimension()}")
    lines.append(f"  Rows: {max_row:,} | Columns: {max_col:,}")
    if not max_row or not max_col:
        lines.append("  (No populated cells reported.)")
        return

    cols = selected_columns(max_col)
    if max_col > FIRST_COLUMNS + LAST_COLUMNS:
        col_note = (
            f"  Preview columns: A:{get_column_letter(FIRST_COLUMNS)} "
            f"and {get_column_letter(cols[-LAST_COLUMNS])}:{get_column_letter(cols[-1])} "
            f"(middle columns omitted; total columns = {max_col})."
        )
        lines.append(col_note)

    nonempty_rows = 0
    nonempty_cells = 0
    detected_dates: list[date] = []
    first_dates: list[tuple[str, str]] = []
    preview: list[tuple[int, list[tuple[str, str]]]] = []

    for row_num, row in enumerate(ws.iter_rows(), start=1):
        row_has_data = False
        rendered: list[tuple[str, str]] = []
        for col_num, cell in enumerate(row, start=1):
            value = cell.value
            if value is None or (isinstance(value, str) and not value.strip()):
                continue
            row_has_data = True
            nonempty_cells += 1
            dt = parse_date(value)
            if dt is not None:
                detected_dates.append(dt)
                if len(first_dates) < 8:
                    first_dates.append((cell.coordinate, short_value(value)))
            if col_num in cols and row_num <= PREVIEW_ROWS:
                rendered.append((get_column_letter(col_num), short_value(value)))
        if row_has_data:
            nonempty_rows += 1
        if row_num <= PREVIEW_ROWS:
            preview.append((row_num, rendered))

    lines.append(f"  Populated rows: {nonempty_rows:,} | Non-empty cells: {nonempty_cells:,}")
    if detected_dates:
        lines.append(f"  Date-like values detected: earliest {min(detected_dates).isoformat()} | latest {max(detected_dates).isoformat()}")
        if first_dates:
            lines.append("  Examples: " + "; ".join(f"{coord}={value}" for coord, value in first_dates))
    else:
        lines.append("  Date-like values: none confidently recognised (check the preview if dates are stored as text or numeric codes).")

    lines.append(f"  First {PREVIEW_ROWS} rows (non-empty cells only):")
    for row_num, cells in preview:
        if not cells:
            continue
        cell_text = " | ".join(f"{col}={value}" for col, value in cells)
        lines.append(f"    Row {row_num}: {cell_text}")


def main() -> int:
    if not DATA_DIR.exists():
        print(f"Could not find: {DATA_DIR}")
        print("Save this script in the repository root, alongside the data/ folder.")
        return 1

    files = sorted(
        p for p in DATA_DIR.rglob("*.xlsx")
        if not p.name.startswith("~$") and p.is_file()
    )

    lines: list[str] = [
        "EXCEL WORKBOOK STRUCTURE AUDIT",
        f"Repository folder: {ROOT}",
        f"Scanned folder: {DATA_DIR}",
        f"Workbooks found: {len(files)}",
        "Note: this report contains workbook structure and a small cell preview, not full worksheet exports.",
        "=" * 100,
    ]

    if not files:
        lines.append("No .xlsx files found under data/raw.")

    for file_path in files:
        relative = file_path.relative_to(ROOT)
        lines.append("")
        lines.append(f"WORKBOOK: {relative}")
        lines.append(f"File size: {file_path.stat().st_size:,} bytes")
        try:
            # data_only=True reads saved/cached values instead of formula expressions.
            # These source workbooks are expected to be data files rather than formula models.
            wb = load_workbook(file_path, read_only=True, data_only=True)
            lines.append("Worksheets: " + ", ".join(wb.sheetnames))
            for ws in wb.worksheets:
                inspect_sheet(ws, lines)
            wb.close()
        except Exception as exc:
            lines.append(f"ERROR reading workbook: {type(exc).__name__}: {exc}")

        lines.append("-" * 100)

    report = "\n".join(lines) + "\n"
    OUTPUT_FILE.write_text(report, encoding="utf-8")
    print(report)
    print(f"\nSaved report to: {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
