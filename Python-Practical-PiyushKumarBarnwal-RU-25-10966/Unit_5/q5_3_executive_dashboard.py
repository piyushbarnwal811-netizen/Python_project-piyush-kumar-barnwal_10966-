"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
Question Number: 5.3 - Executive Business Analytics Dashboard
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DASHBOARD_PNG = BASE_DIR / "dashboard.png"
DATASET_CSV = BASE_DIR / "business_metrics_12m.csv"


def build_datasets() -> tuple[pd.DataFrame, pd.Series, np.ndarray]:
    """Create 12-month financial metrics, category sales, and order values."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = np.array([120, 128, 145, 140, 160, 172, 168, 185, 194, 210, 232, 250], dtype=float)
    expenses = np.array([88, 92, 98, 97, 108, 114, 116, 122, 126, 134, 146, 152], dtype=float)
    ad_spend = np.array([12, 14, 18, 16, 22, 25, 24, 28, 30, 34, 39, 43], dtype=float)
    profit = revenue - expenses

    monthly_df = pd.DataFrame(
        {
            "Month": months,
            "Revenue_K": revenue,
            "Expenses_K": expenses,
            "Profit_K": profit,
            "Ad_Spend_K": ad_spend,
        }
    )

    category_sales = pd.Series(
        {
            "Electronics": 640,
            "Apparel": 420,
            "Home & Kitchen": 360,
            "Sports": 275,
            "Books": 195,
            "Accessories": 214,
        }
    )

    rng = np.random.default_rng(seed=2026)
    order_values = np.clip(rng.normal(loc=2450, scale=780, size=350), 400, 5200)
    return monthly_df, category_sales, order_values


def create_dashboard(
    monthly_df: pd.DataFrame, category_sales: pd.Series, order_values: np.ndarray
) -> None:
    """Render a 2x2 executive dashboard using fig, axes = plt.subplots()."""
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(14, 9.5), facecolor="#f8fafc")
    fig.suptitle(
        "Executive Business Analytics Dashboard (FY 2026)",
        fontsize=18,
        fontweight="bold",
        color="#0f172a",
        y=0.98,
    )

    # Panel 1: Line Plot (Monthly Revenue vs Expenses)
    ax1 = axes[0, 0]
    ax1.plot(
        monthly_df["Month"],
        monthly_df["Revenue_K"],
        marker="o",
        linewidth=2.5,
        color="#2563eb",
        label="Revenue",
    )
    ax1.plot(
        monthly_df["Month"],
        monthly_df["Expenses_K"],
        marker="s",
        linewidth=2.3,
        linestyle="--",
        color="#dc2626",
        label="Expenses",
    )
    ax1.fill_between(
        monthly_df["Month"],
        monthly_df["Expenses_K"],
        monthly_df["Revenue_K"],
        color="#93c5fd",
        alpha=0.25,
        label="Profit Margin",
    )
    ax1.set_title("Monthly Revenue vs. Expenses", fontsize=12.5, fontweight="bold", pad=10)
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Amount (INR Thousands)")
    ax1.yaxis.set_major_formatter(mtick.StrMethodFormatter("{x:,.0f}K"))
    ax1.legend(loc="upper left", frameon=True)
    ax1.grid(True, linestyle=":", alpha=0.65)

    # Panel 2: Scatter Plot (Ad Spend vs Profit) + linear trendline
    ax2 = axes[0, 1]
    scatter = ax2.scatter(
        monthly_df["Ad_Spend_K"],
        monthly_df["Profit_K"],
        c=monthly_df["Revenue_K"],
        cmap="viridis",
        s=110,
        edgecolors="#1f2937",
        linewidths=0.7,
        label="Monthly Data",
        zorder=3,
    )
    slope, intercept = np.polyfit(monthly_df["Ad_Spend_K"], monthly_df["Profit_K"], 1)
    x_line = np.linspace(monthly_df["Ad_Spend_K"].min(), monthly_df["Ad_Spend_K"].max(), 50)
    ax2.plot(
        x_line,
        slope * x_line + intercept,
        color="#ea580c",
        linestyle="--",
        linewidth=2,
        label=f"Trend (slope={slope:.2f})",
    )
    cbar = fig.colorbar(scatter, ax=ax2, pad=0.02)
    cbar.set_label("Revenue (K)", fontsize=9)
    ax2.set_title("Advertising Spend vs. Monthly Profit", fontsize=12.5, fontweight="bold", pad=10)
    ax2.set_xlabel("Ad Spend (INR Thousands)")
    ax2.set_ylabel("Profit (INR Thousands)")
    ax2.xaxis.set_major_formatter(mtick.StrMethodFormatter("{x:,.0f}K"))
    ax2.yaxis.set_major_formatter(mtick.StrMethodFormatter("{x:,.0f}K"))
    ax2.legend(loc="upper left", frameon=True)
    ax2.grid(True, linestyle=":", alpha=0.65)

    # Panel 3: Bar Chart (Category-wise Sales)
    ax3 = axes[1, 0]
    cat_sorted = category_sales.sort_values(ascending=False)
    bar_colors = ["#1d4ed8", "#0284c7", "#0d9488", "#059669", "#7c3aed", "#d97706"]
    bars = ax3.bar(
        cat_sorted.index,
        cat_sorted.values,
        color=bar_colors,
        edgecolor="#1f2937",
        linewidth=0.7,
        width=0.62,
        label="Annual Sales",
    )
    for bar, val in zip(bars, cat_sorted.values):
        ax3.text(
            bar.get_x() + bar.get_width() / 2,
            val + 12,
            f"{val}K",
            ha="center",
            va="bottom",
            fontsize=9.2,
            fontweight="bold",
        )
    ax3.set_title("Category-Wise Annual Sales", fontsize=12.5, fontweight="bold", pad=10)
    ax3.set_xlabel("Product Category")
    ax3.set_ylabel("Sales (INR Thousands)")
    ax3.set_ylim(0, cat_sorted.max() * 1.16)
    ax3.yaxis.set_major_formatter(mtick.StrMethodFormatter("{x:,.0f}K"))
    ax3.tick_params(axis="x", rotation=18)
    ax3.legend(loc="upper right", frameon=True)
    ax3.grid(axis="y", linestyle=":", alpha=0.65)

    # Panel 4: Histogram (Order-Value Distribution)
    ax4 = axes[1, 1]
    mean_order = float(np.mean(order_values))
    ax4.hist(
        order_values,
        bins=16,
        color="#0ea5e9",
        edgecolor="#0c4a6e",
        alpha=0.82,
        linewidth=0.9,
        label="Orders (n=350)",
    )
    ax4.axvline(
        mean_order,
        color="#be123c",
        linestyle="--",
        linewidth=2,
        label=f"Mean Order: Rs. {mean_order:,.0f}",
    )
    ax4.set_title("Customer Order-Value Distribution", fontsize=12.5, fontweight="bold", pad=10)
    ax4.set_xlabel("Order Value (INR)")
    ax4.set_ylabel("Frequency (Orders)")
    ax4.xaxis.set_major_formatter(mtick.StrMethodFormatter("Rs. {x:,.0f}"))
    ax4.legend(loc="upper right", frameon=True)
    ax4.grid(axis="y", linestyle=":", alpha=0.65)

    fig.text(
        0.5,
        0.008,
        "Prepared by: Piyush Kumar Barnwal (RU-25-10966)  |  Unit 5 - Q5.3",
        ha="center",
        fontsize=9.5,
        color="#475569",
    )
    plt.tight_layout(rect=[0, 0.025, 1, 0.94])
    fig.savefig(DASHBOARD_PNG, dpi=300)
    plt.close(fig)


def main() -> None:
    """Build datasets, export CSV, and save the 2x2 executive dashboard."""
    monthly_df, category_sales, order_values = build_datasets()
    monthly_df.to_csv(DATASET_CSV, index=False)
    create_dashboard(monthly_df, category_sales, order_values)

    print("=" * 62)
    print("       EXECUTIVE BUSINESS ANALYTICS DASHBOARD (Q5.3)")
    print("=" * 62)
    print(f"Total Annual Revenue : Rs. {monthly_df['Revenue_K'].sum():,.1f}K")
    print(f"Total Annual Expense : Rs. {monthly_df['Expenses_K'].sum():,.1f}K")
    print(f"Total Annual Profit  : Rs. {monthly_df['Profit_K'].sum():,.1f}K")
    print(f"Top Category         : {category_sales.idxmax()} (Rs. {category_sales.max()}K)")
    print(f"Avg Order Value      : Rs. {np.mean(order_values):,.2f}")
    print("\nSaved Output Files:")
    print(f"  - {DATASET_CSV.name}")
    print(f"  - {DASHBOARD_PNG.name}")
    print("=" * 62)


if __name__ == "__main__":
    main()
