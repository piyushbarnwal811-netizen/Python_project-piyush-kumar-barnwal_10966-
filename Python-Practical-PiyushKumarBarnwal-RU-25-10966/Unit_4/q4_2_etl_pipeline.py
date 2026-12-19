"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 4 - File Handling & Introduction to NumPy
Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)
"""

from collections import defaultdict
import csv
from datetime import datetime
import html
import json
from pathlib import Path
from statistics import mean
import xml.etree.ElementTree as ET

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "students.csv"
JSON_FILE = BASE_DIR / "cleaned_students.json"
XML_FILE = BASE_DIR / "cleaned_students.xml"
HTML_FILE = BASE_DIR / "students_report.html"

SCORE_THRESHOLD = 75.0

SAMPLE_RECORDS = [
    ("S101", "Piyush Kumar Barnwal", "CSE", 91.5, "Active"),
    ("S102", "Ananya Sharma", "CSE", 88.0, "Active"),
    ("S103", "Rohan Verma", "ECE", 64.5, "Active"),
    ("S104", "Priya Nair", "IT", 94.0, "Active"),
    ("S105", "Karan Patel", "ME", 58.0, "Probation"),
    ("S106", "Sneha Gupta", "CSE", 79.5, "Active"),
    ("S107", "Aditya Joshi", "ECE", 82.0, "Active"),
    ("S108", "Meera Reddy", "IT", 76.0, "Active"),
    ("S109", "Vikram Singh", "ME", 71.0, "Active"),
    ("S110", "Neha Kapoor", "CSE", 85.5, "Active"),
    ("S111", "Siddharth Rao", "ECE", 90.0, "Active"),
    ("S112", "Divya Menon", "IT", 69.0, "Active"),
    ("S113", "Arjun Malhotra", "ME", 77.5, "Active"),
    ("S114", "Kavya Iyer", "CSE", 95.5, "Active"),
    ("S115", "Harsh Tiwari", "ECE", 74.0, "Active"),
]


def create_sample_csv(filepath: Path) -> None:
    """Create sample students.csv with 15 records."""
    with open(filepath, mode="w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(SAMPLE_RECORDS)


def extract_records(filepath: Path) -> list[dict]:
    """Read CSV records and clean/cast numeric fields."""
    records: list[dict] = []
    with open(filepath, mode="r", newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            cleaned = {
                "ID": row["ID"].strip().upper(),
                "Name": row["Name"].strip(),
                "Branch": row["Branch"].strip().upper(),
                "Score": round(float(row["Score"].strip()), 2),
                "Status": row["Status"].strip().title(),
            }
            records.append(cleaned)
    return records


def compute_summary_stats(records: list[dict]) -> dict:
    """Compute overall and branch-wise summary statistics."""
    scores = [r["Score"] for r in records]
    grouped: dict[str, list[float]] = defaultdict(list)
    for r in records:
        grouped[r["Branch"]].append(r["Score"])

    branch_summary = {}
    for branch, vals in sorted(grouped.items()):
        branch_summary[branch] = {
            "count": len(vals),
            "mean": round(mean(vals), 2),
            "min": round(min(vals), 2),
            "max": round(max(vals), 2),
        }

    return {
        "total_records": len(records),
        "overall_mean": round(mean(scores), 2),
        "overall_min": round(min(scores), 2),
        "overall_max": round(max(scores), 2),
        "count_per_branch": {b: s["count"] for b, s in branch_summary.items()},
        "branch_statistics": branch_summary,
    }


def export_json(filepath: Path, summary: dict, filtered: list[dict], threshold: float) -> None:
    """Export summary statistics and filtered records to a formatted JSON file."""
    payload = {
        "metadata": {
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "filter_threshold": threshold,
            "filtered_count": len(filtered),
        },
        "summary_statistics": summary,
        "filtered_records": filtered,
    }
    with open(filepath, mode="w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=4)


def export_xml(filepath: Path, summary: dict, filtered: list[dict], threshold: float) -> None:
    """Export summary and filtered records to a structured XML file."""
    root = ET.Element("StudentETLReport", attrib={"threshold": str(threshold)})

    meta_el = ET.SubElement(root, "Summary")
    ET.SubElement(meta_el, "TotalRecords").text = str(summary["total_records"])
    ET.SubElement(meta_el, "FilteredCount").text = str(len(filtered))
    ET.SubElement(meta_el, "OverallMean").text = str(summary["overall_mean"])
    ET.SubElement(meta_el, "OverallMin").text = str(summary["overall_min"])
    ET.SubElement(meta_el, "OverallMax").text = str(summary["overall_max"])

    branches_el = ET.SubElement(meta_el, "BranchStatistics")
    for branch, stats in summary["branch_statistics"].items():
        ET.SubElement(
            branches_el,
            "Branch",
            attrib={
                "name": branch,
                "count": str(stats["count"]),
                "mean": str(stats["mean"]),
                "min": str(stats["min"]),
                "max": str(stats["max"]),
            },
        )

    students_el = ET.SubElement(root, "FilteredStudents")
    for rec in filtered:
        st_el = ET.SubElement(students_el, "Student", attrib={"id": rec["ID"]})
        ET.SubElement(st_el, "Name").text = rec["Name"]
        ET.SubElement(st_el, "Branch").text = rec["Branch"]
        ET.SubElement(st_el, "Score").text = f"{rec['Score']:.2f}"
        ET.SubElement(st_el, "Status").text = rec["Status"]

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(filepath, encoding="utf-8", xml_declaration=True)


def export_html(filepath: Path, summary: dict, filtered: list[dict], threshold: float) -> None:
    """Export a clean, styled HTML report containing summary cards and filtered table."""
    branch_rows = "\n".join(
        f"<tr><td>{html.escape(b)}</td><td>{s['count']}</td>"
        f"<td>{s['mean']:.2f}</td><td>{s['min']:.2f}</td><td>{s['max']:.2f}</td></tr>"
        for b, s in summary["branch_statistics"].items()
    )
    student_rows = "\n".join(
        f"<tr><td>{html.escape(r['ID'])}</td><td>{html.escape(r['Name'])}</td>"
        f"<td>{html.escape(r['Branch'])}</td><td><strong>{r['Score']:.2f}</strong></td>"
        f"<td><span class='badge'>{html.escape(r['Status'])}</span></td></tr>"
        for r in filtered
    )

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Student ETL Report</title>
  <style>
    body {{ font-family: 'Segoe UI', Arial, sans-serif; margin: 2rem; background: #f5f7fb; color: #1f2937; }}
    h1 {{ color: #1e3a8a; margin-bottom: 0.25rem; }}
    .meta {{ color: #4b5563; margin-bottom: 1.5rem; font-size: 0.95rem; }}
    .cards {{ display: flex; gap: 1rem; flex-wrap: wrap; margin-bottom: 1.5rem; }}
    .card {{ background: #ffffff; border-radius: 10px; padding: 1rem 1.25rem; box-shadow: 0 2px 8px rgba(0,0,0,0.06); min-width: 150px; }}
    .card .label {{ font-size: 0.8rem; color: #6b7280; text-transform: uppercase; letter-spacing: 0.04em; }}
    .card .value {{ font-size: 1.5rem; font-weight: 700; color: #1e40af; margin-top: 0.25rem; }}
    table {{ width: 100%; border-collapse: collapse; background: #ffffff; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.06); margin-bottom: 2rem; }}
    th, td {{ padding: 0.75rem 1rem; text-align: left; border-bottom: 1px solid #e5e7eb; }}
    th {{ background: #1e3a8a; color: #ffffff; font-weight: 600; }}
    tr:nth-child(even) td {{ background: #f9fafb; }}
    .badge {{ background: #dcfce7; color: #166534; padding: 0.2rem 0.6rem; border-radius: 999px; font-size: 0.82rem; font-weight: 600; }}
  </style>
</head>
<body>
  <h1>Structured Data ETL Report</h1>
  <p class="meta">Author: Piyush Kumar Barnwal (RU-25-10966) &bull; Filter Threshold: Score &ge; {threshold:.1f} &bull; Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>

  <div class="cards">
    <div class="card"><div class="label">Total Records</div><div class="value">{summary['total_records']}</div></div>
    <div class="card"><div class="label">Filtered (&ge; {threshold:.0f})</div><div class="value">{len(filtered)}</div></div>
    <div class="card"><div class="label">Overall Mean</div><div class="value">{summary['overall_mean']:.2f}</div></div>
    <div class="card"><div class="label">Min / Max</div><div class="value">{summary['overall_min']:.1f} / {summary['overall_max']:.1f}</div></div>
  </div>

  <h2>Branch-Wise Summary Statistics</h2>
  <table>
    <thead><tr><th>Branch</th><th>Count</th><th>Mean Score</th><th>Min</th><th>Max</th></tr></thead>
    <tbody>
      {branch_rows}
    </tbody>
  </table>

  <h2>Filtered Students (Score &ge; {threshold:.1f})</h2>
  <table>
    <thead><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr></thead>
    <tbody>
      {student_rows}
    </tbody>
  </table>
</body>
</html>
"""
    with open(filepath, mode="w", encoding="utf-8") as fh:
        fh.write(doc)


def main() -> None:
    """Run the full CSV -> JSON, XML & HTML ETL pipeline."""
    create_sample_csv(CSV_FILE)
    records = extract_records(CSV_FILE)
    summary = compute_summary_stats(records)
    filtered = sorted(
        [r for r in records if r["Score"] >= SCORE_THRESHOLD],
        key=lambda r: r["Score"],
        reverse=True,
    )

    export_json(JSON_FILE, summary, filtered, SCORE_THRESHOLD)
    export_xml(XML_FILE, summary, filtered, SCORE_THRESHOLD)
    export_html(HTML_FILE, summary, filtered, SCORE_THRESHOLD)

    print("=" * 60)
    print("        STRUCTURED DATA ETL PIPELINE SUMMARY (Q4.2)")
    print("=" * 60)
    print(f"Total Records Loaded     : {summary['total_records']}")
    print(f"Filtered (Score >= {SCORE_THRESHOLD:.1f}) : {len(filtered)}")
    print(f"Overall Mean / Min / Max : {summary['overall_mean']} / {summary['overall_min']} / {summary['overall_max']}")
    print("\nBranch-Wise Statistics:")
    for branch, s in summary["branch_statistics"].items():
        print(
            f"  {branch:<5} -> Count={s['count']}, Mean={s['mean']:.2f}, "
            f"Min={s['min']:.2f}, Max={s['max']:.2f}"
        )
    print("\nExported Files:")
    for path in (CSV_FILE, JSON_FILE, XML_FILE, HTML_FILE):
        print(f"  - {path.name}")
    print("=" * 60)


if __name__ == "__main__":
    main()
