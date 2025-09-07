import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
import calendar

register_matplotlib_converters()
sns.set(style="whitegrid")

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    parse_dates=["date"],
    index_col="date",
)

# Clean data (remove bottom/top 2.5%)
lower = df["value"].quantile(0.025)
upper = df["value"].quantile(0.975)
df = df[(df["value"] >= lower) & (df["value"] <= upper)]


def draw_line_plot():
    # Draw line plot
    fig, ax = plt.subplots(figsize=(16, 5))
    ax.plot(df.index, df["value"])
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    # Save image and return fig (don't change this part)
    fig.savefig("line_plot.png")
    return fig


def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy()
    df_bar["year"] = df_bar.index.year
    df_bar["month_num"] = df_bar.index.month

    # monthly averages
    monthly_avg = (
        df_bar.groupby(["year", "month_num"])["value"]
        .mean()
        .unstack("month_num")
    )

    # order columns Jan..Dec and rename to month names
    month_numbers = list(range(1, 13))
    monthly_avg = monthly_avg[month_numbers]
    monthly_avg.columns = [calendar.month_name[m] for m in month_numbers]

    # Draw bar plot
    fig = plt.figure(figsize=(12, 8))
    ax = monthly_avg.plot(kind="bar", figsize=(12, 8))
    ax.set_xlabel("Years")
    ax.set_ylabel("Average Page Views")
    ax.legend(title="Months")

    # Tight layout to avoid label cutoff
    plt.tight_layout()

    # Save image and return fig (don't change this part)
    fig = ax.get_figure()
    fig.savefig("bar_plot.png")
    return fig


def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box["year"] = [d.year for d in df_box.date]
    df_box["month"] = [d.strftime("%b") for d in df_box.date]

    # Draw box plots (using Seaborn)
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # Year-wise Box Plot (Trend)
    sns.boxplot(
        x="year",
        y="value",
        data=df_box,
        ax=axes[0]
    )
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Month-wise Box Plot (Seasonality)
    month_abbr_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    sns.boxplot(
        x="month",
        y="value",
        data=df_box,
        order=month_abbr_order,
        ax=axes[1]
    )
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    plt.tight_layout()

    # Save image and return fig (don't change this part)
    fig.savefig("box_plot.png")
    return fig
