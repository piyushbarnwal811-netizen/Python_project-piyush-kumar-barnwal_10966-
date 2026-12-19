"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 4 - File Handling & Introduction to NumPy
Question Number: 4.1 - Multi-File Log Analyzer & Report Generator
"""

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

SAMPLE_LOGS = [
    "2026-12-19 08:00:01 [INFO] Server startup completed on port 8080",
    "2026-12-19 08:02:14 [INFO] Database connection pool initialized successfully",
    "2026-12-19 08:05:33 [INFO] User login successful for account user101",
    "2026-12-19 08:08:47 [WARNING] Memory usage reached 76 percent on node app-1",
    "2026-12-19 08:11:05 [INFO] Scheduled cache refresh started for catalog",
    "2026-12-19 08:11:08 [INFO] Scheduled cache refresh completed in 3 seconds",
    "2026-12-19 08:14:22 [ERROR] Failed to connect to payment gateway timeout",
    "2026-12-19 08:14:30 [WARNING] Retrying payment gateway request attempt 1",
    "2026-12-19 08:14:45 [INFO] Payment gateway request succeeded on retry",
    "2026-12-19 08:18:19 [INFO] Report export request received from user204",
    "2026-12-19 08:21:02 [WARNING] Slow database query detected taking 2400 ms",
    "2026-12-19 08:25:11 [ERROR] Unhandled database timeout during order update",
    "2026-12-19 08:27:40 [INFO] Order update queue flushed successfully",
    "2026-12-19 08:30:00 [INFO] Health check passed for all active services",
    "2026-12-19 08:33:52 [WARNING] Disk usage reached 82 percent on backup volume",
    "2026-12-19 08:36:17 [INFO] Backup rotation completed freeing 14 GB space",
    "2026-12-19 08:39:44 [ERROR] Invalid authentication token from client IP 10.0.4.21",
    "2026-12-19 08:42:08 [WARNING] Rate limit threshold approaching for client IP 10.0.4.21",
    "2026-12-19 08:45:19 [INFO] User logout completed for account user101",
    "2026-12-19 08:49:03 [INFO] API gateway request completed with status 200",
    "2026-12-19 08:52:28 [ERROR] Email notification service failed to respond",
    "2026-12-19 08:55:10 [WARNING] Email notification queued for delayed retry",
    "2026-12-19 08:57:36 [INFO] Session cleanup removed 18 expired tokens",
    "2026-12-19 08:59:59 [INFO] Hourly server diagnostics report generated successfully",
]

STOPWORDS = {"on", "to", "in", "for", "from", "with", "all", "and", "the", "of"}


def generate_sample_log(filepath: Path) -> None:
    """Create sample server.log file using write mode ('w')."""
    with open(filepath, mode="w", encoding="utf-8") as log_file:
        for line in SAMPLE_LOGS:
            log_file.write(line + "\n")


def analyze_log_file(filepath: Path) -> dict:
    """Parse server.log using read mode ('r') and compute counts and top words."""
    severity_counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
    word_counts: Counter[str] = Counter()
    total_lines = 0
    total_words = 0
    total_chars = 0

    with open(filepath, mode="r", encoding="utf-8") as log_file:
        for line in log_file:
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())

            level_match = re.search(r"\[(INFO|WARNING|ERROR)\]", line)
            if level_match:
                severity_counts[level_match.group(1)] += 1

            # Extract message body after the severity tag for word frequency
            parts = line.split("] ", maxsplit=1)
            message = parts[1] if len(parts) > 1 else line
            tokens = re.findall(r"[a-zA-Z]{2,}", message.lower())
            meaningful_tokens = [tok for tok in tokens if tok not in STOPWORDS]
            word_counts.update(meaningful_tokens)

    return {
        "total_lines": total_lines,
        "total_words": total_words,
        "total_chars": total_chars,
        "severity_counts": dict(severity_counts),
        "top_words": word_counts.most_common(5),
    }


def write_report(filepath: Path, stats: dict, source_name: str) -> None:
    """Write a formatted analysis summary to report.txt using write mode ('w')."""
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "=" * 58,
        "           SERVER LOG ANALYSIS REPORT",
        "=" * 58,
        f"Source File     : {source_name}",
        f"Generated On    : {generated_at}",
        "-" * 58,
        "GENERAL METRICS",
        f"  Total Lines      : {stats['total_lines']}",
        f"  Total Words      : {stats['total_words']}",
        f"  Total Characters : {stats['total_chars']}",
        "-" * 58,
        "SEVERITY BREAKDOWN",
        f"  INFO             : {stats['severity_counts'].get('INFO', 0)}",
        f"  WARNING          : {stats['severity_counts'].get('WARNING', 0)}",
        f"  ERROR            : {stats['severity_counts'].get('ERROR', 0)}",
        "-" * 58,
        "TOP 5 MOST FREQUENT WORDS (MESSAGE BODY)",
    ]
    for rank, (word, count) in enumerate(stats["top_words"], start=1):
        lines.append(f"  {rank}. {word:<18} -> {count} occurrences")
    lines.append("=" * 58)

    with open(filepath, mode="w", encoding="utf-8") as report_file:
        report_file.write("\n".join(lines) + "\n")


def append_audit_log(filepath: Path, stats: dict) -> None:
    """Append execution timestamp metadata to audit.txt using append mode ('a')."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{timestamp}] Analyzed server.log | Lines={stats['total_lines']} | "
        f"INFO={stats['severity_counts'].get('INFO', 0)}, "
        f"WARNING={stats['severity_counts'].get('WARNING', 0)}, "
        f"ERROR={stats['severity_counts'].get('ERROR', 0)} | "
        f"Report written to report.txt\n"
    )
    with open(filepath, mode="a", encoding="utf-8") as audit_file:
        audit_file.write(entry)


def main() -> None:
    """Generate sample log, analyze it, write report.txt, and append to audit.txt."""
    generate_sample_log(LOG_FILE)
    stats = analyze_log_file(LOG_FILE)
    write_report(REPORT_FILE, stats, LOG_FILE.name)
    append_audit_log(AUDIT_FILE, stats)

    # Display generated report on console
    with open(REPORT_FILE, mode="r", encoding="utf-8") as report_file:
        print(report_file.read())
    print(f"Files generated in: {BASE_DIR}")
    print(f"  - {LOG_FILE.name}")
    print(f"  - {REPORT_FILE.name}")
    print(f"  - {AUDIT_FILE.name} (appended)")


if __name__ == "__main__":
    main()
