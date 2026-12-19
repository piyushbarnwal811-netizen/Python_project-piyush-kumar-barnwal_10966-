"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
Question Number: 5.2 - Multi-Chart Student Performance Report
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_CSV = BASE_DIR / "student_performance.csv"
BAR_CHART = BASE_DIR / "subject_averages_bar.png"
PIE_CHART = BASE_DIR / "grade_distribution_pie.png"
HIST_CHART = BASE_DIR / "percentage_histogram.png"

SUBJECTS = ["Python", "Data Structures", "DBMS", "Mathematics", "Computer Networks"]


def build_student_dataframe() -> pd.DataFrame:
    """Create a realistic DataFrame of 25 students across 5 subjects."""
    rng = np.random.default_rng(seed=42)
    names = [
        "Piyush Kumar", "Ananya Sharma", "Rohan Verma", "Priya Nair", "Karan Patel",
        "Sneha Gupta", "Aditya Joshi", "Meera Reddy", "Vikram Singh", "Neha Kapoor",
        "Siddharth Rao", "Divya Menon", "Arjun Malhotra", "Kavya Iyer", "Harsh Tiwari",
        "Ritu Agarwal", "Manish Yadav", "Pooja Deshmukh", "Nikhil Jain", "Shreya Bose",
        "Varun Kulkarni", "Tanvi Bhatt", "Aman Sinha", "Ishita Das", "Devansh Mishra",
    ]
    # Base ability ensures realistic spread across A/B/C/D/F grades
    ability = np.linspace(92, 42, len(names))
    rng.shuffle(ability)

    data = {"Student_ID": [f"ST{101 + i}" for i in range(len(names))], "Name": names}
    subject_offsets = {"Python": 4, "Data Structures": -2, "DBMS": 2, "Mathematics": -3, "Computer Networks": 1}

    for subject in SUBJECTS:
        scores = np.clip(
            np.round(ability + subject_offsets[subject] + rng.normal(0, 7, len(names)), 1),
            28,
            99,
        )
        data[subject] = scores

    df = pd.DataFrame(data)
    df["Total"] = df[SUBJECTS].sum(axis=1).round(1)
    df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(assign_grade)
    return df


def assign_grade(pct: float) -> str:
    """Map overall percentage to letter grade A/B/C/D/F."""
    if pct >= 85:
        return "A"
    if pct >= 70:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 45:
        return "D"
    return "F"


def save_subject_bar_chart(subject_avgs: pd.Series, overall_avg: float) -> None:
    """(a) Save colored bar chart of average marks per subject with value labels."""
    colors = ["#2563eb", "#0891b2", "#0d9488", "#7c3aed", "#ea580c"]
    fig, ax = plt.subplots(figsize=(9.5, 5.8))
    bars = ax.bar(subject_avgs.index, subject_avgs.values, color=colors, edgecolor="#1f2937", linewidth=0.8, width=0.62)

    ax.axhline(overall_avg, color="#dc2626", linestyle="--", linewidth=1.6, label=f"Class Mean ({overall_avg:.1f}%)")
    for bar, val in zip(bars, subject_avgs.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.5,
            f"{val:.1f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color="#111827",
            bbox={"boxstyle": "round,pad=0.18", "facecolor": "white", "edgecolor": "none", "alpha": 0.85},
            zorder=5,
        )

    ax.set_title("Average Marks per Subject (25 Students)", fontsize=14, fontweight="bold", pad=14)
    ax.set_xlabel("Subject", fontsize=11, labelpad=8)
    ax.set_ylabel("Average Marks (out of 100)", fontsize=11, labelpad=8)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle=":", alpha=0.65)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", frameon=True)
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    fig.savefig(BAR_CHART, dpi=300)
    plt.close(fig)


def save_grade_pie_chart(df: pd.DataFrame) -> None:
    """(b) Save pie chart showing grade distribution with exploded top slice."""
    grade_order = ["A", "B", "C", "D", "F"]
    counts = df["Grade"].value_counts().reindex(grade_order, fill_value=0)
    counts = counts[counts > 0]

    palette = {"A": "#16a34a", "B": "#2563eb", "C": "#f59e0b", "D": "#f97316", "F": "#dc2626"}
    colors = [palette[g] for g in counts.index]
    top_idx = int(np.argmax(counts.values))
    explode = [0.09 if i == top_idx else 0.0 for i in range(len(counts))]

    fig, ax = plt.subplots(figsize=(8.4, 6.2))
    wedges, texts, autotexts = ax.pie(
        counts.values,
        labels=[f"Grade {g} ({c})" for g, c in zip(counts.index, counts.values)],
        autopct="%1.1f%%",
        startangle=140,
        explode=explode,
        colors=colors,
        shadow=False,
        labeldistance=1.10,
        wedgeprops={"edgecolor": "white", "linewidth": 2.0},
        textprops={"fontsize": 10.5},
    )
    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontweight("bold")

    ax.set_title("Student Grade Distribution (Percentage Share)", fontsize=14, fontweight="bold", pad=16)
    ax.legend(wedges, [f"Grade {g}: {c} students" for g, c in zip(counts.index, counts.values)], title="Grades", loc="lower left", bbox_to_anchor=(-0.15, -0.05))
    ax.axis("equal")
    plt.tight_layout()
    fig.savefig(PIE_CHART, dpi=300)
    plt.close(fig)


def save_percentage_histogram(df: pd.DataFrame) -> None:
    """(c) Save histogram showing the distribution of overall percentages."""
    mean_pct = df["Percentage"].mean()
    median_pct = df["Percentage"].median()

    fig, ax = plt.subplots(figsize=(9.2, 5.6))
    ax.hist(
        df["Percentage"],
        bins=8,
        color="#3b82f6",
        edgecolor="#1e3a8a",
        alpha=0.82,
        linewidth=1.1,
        label="Student Count",
    )
    ax.axvline(mean_pct, color="#dc2626", linestyle="--", linewidth=2, label=f"Mean: {mean_pct:.1f}%")
    ax.axvline(median_pct, color="#059669", linestyle="-.", linewidth=2, label=f"Median: {median_pct:.1f}%")

    ax.set_title("Distribution of Overall Student Percentages", fontsize=14, fontweight="bold", pad=14)
    ax.set_xlabel("Overall Percentage (%)", fontsize=11, labelpad=8)
    ax.set_ylabel("Number of Students", fontsize=11, labelpad=8)
    ax.grid(axis="y", linestyle=":", alpha=0.65)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", frameon=True)
    plt.tight_layout()
    fig.savefig(HIST_CHART, dpi=300)
    plt.close(fig)


def main() -> None:
    """Compute student analytics, export CSV, and save 3 high-DPI charts."""
    plt.style.use("seaborn-v0_8-whitegrid")

    df = build_student_dataframe()
    df.to_csv(DATA_CSV, index=False)

    subject_avgs = df[SUBJECTS].mean().round(2)
    overall_avg = float(df["Percentage"].mean())

    save_subject_bar_chart(subject_avgs, overall_avg)
    save_grade_pie_chart(df)
    save_percentage_histogram(df)

    print("=" * 64)
    print("      MULTI-CHART STUDENT PERFORMANCE REPORT SUMMARY (Q5.2)")
    print("=" * 64)
    print(f"Total Students Analyzed : {len(df)}")
    print(f"Overall Class Average   : {overall_avg:.2f}%")
    print("\nSubject-Wise Averages:")
    for subj, avg in subject_avgs.items():
        print(f"  - {subj:<20}: {avg:.2f}")
    print("\nGrade Counts:")
    for grade, count in df["Grade"].value_counts().sort_index().items():
        print(f"  - Grade {grade}: {count} student(s)")
    print("\nSaved Output Files:")
    for path in (DATA_CSV, BAR_CHART, PIE_CHART, HIST_CHART):
        print(f"  - {path.name}")
    print("=" * 64)


if __name__ == "__main__":
    main()
