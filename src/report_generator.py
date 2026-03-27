"""
=============================================================================
REPORT GENERATOR MODULE
=============================================================================
Purpose : Generate formatted reports and ASCII charts from analysis results
Author  : KKR Gen AI Innovations
Website : https://kkrgenaiinnovations.com/
=============================================================================

This module turns raw analysis data into readable, well-formatted reports
that are easy to understand even for beginners.

Key features:
  1. Console-based ASCII bar charts (no library needed)
  2. Detailed per-review output with color indicators
  3. Summary statistics table
  4. Optional matplotlib charts (if matplotlib is installed)
  5. Save results to CSV and text files
"""

import os
import csv
from datetime import datetime
from collections import Counter


# =============================================================================
# HELPER: ASCII BAR CHART (no external libraries needed)
# =============================================================================

def ascii_bar(value, max_value, bar_length=30, fill_char="█"):
    """
    Creates a text-based horizontal bar chart.

    Example:
      ascii_bar(7, 10, bar_length=20)
      Output: "██████████████░░░░░░  (7/10)"

    Parameters:
      value      (int/float): The value to represent
      max_value  (int/float): The maximum possible value
      bar_length (int)      : How long the bar should be (in characters)
      fill_char  (str)      : Character to use for the filled portion

    Returns:
      str: ASCII bar string
    """
    if max_value == 0:
        filled = 0
    else:
        filled = int((value / max_value) * bar_length)

    empty = bar_length - filled
    bar = fill_char * filled + "░" * empty
    return bar


# =============================================================================
# FUNCTION 1: PRINT REVIEW ANALYSIS TABLE
# =============================================================================

def print_review_table(results, method="keyword"):
    """
    Prints a formatted table of all review analysis results.

    Example Output:
      ┌────┬──────────────────────────────────────┬───────────┬───────┐
      │ #  │ Review (Preview)                     │ Sentiment │ Score │
      ├────┼──────────────────────────────────────┼───────────┼───────┤
      │  1 │ This laptop is absolutely amazing... │  POSITIVE │    +4 │
      │  2 │ Terrible product. Broke after 2...   │  NEGATIVE │    -3 │
      └────┴──────────────────────────────────────┴───────────┴───────┘
    """
    print("\n" + "=" * 70)
    print("  INDIVIDUAL REVIEW ANALYSIS RESULTS")
    print("=" * 70)

    # Table header
    print(f"\n{'ID':>3}  {'Sentiment':<12}  {'Score':>6}  {'Review Preview'}")
    print("-" * 70)

    emoji_map = {"POSITIVE": "✅", "NEGATIVE": "❌", "NEUTRAL": "➖"}

    for result in results:
        review_id = result.get("review_id", "?")
        sentiment = result.get("final_sentiment", "NEUTRAL")
        emoji = emoji_map.get(sentiment, "  ")

        # Get score if available
        if method == "vader" and "vader_analysis" in result:
            score_val = result["vader_analysis"].get("compound_score", 0)
            score_str = f"{score_val:+.3f}"
        elif "keyword_analysis" in result:
            score_val = result["keyword_analysis"].get("score", 0)
            score_str = f"{score_val:+d}"
        else:
            score_str = "  N/A"

        # Truncate review preview to 40 characters
        text = result.get("text", "")
        preview = (text[:40] + "...") if len(text) > 40 else text

        print(f"{review_id:>3}.  {emoji} {sentiment:<10}  {score_str:>6}  {preview}")

    print("-" * 70)


# =============================================================================
# FUNCTION 2: PRINT SUMMARY STATISTICS
# =============================================================================

def print_summary(summary, title="ANALYSIS SUMMARY"):
    """
    Prints a summary dashboard with counts, percentages, and ASCII bar charts.

    Example Output:
      ============================================================
        ANALYSIS SUMMARY
      ============================================================
       Total Reviews Analyzed : 30

       Sentiment Breakdown:
        ✅  POSITIVE  :  14 reviews  (46.7%)  ██████████████░░░░░░░░░░░░░░░░
        ❌  NEGATIVE  :  10 reviews  (33.3%)  ██████████░░░░░░░░░░░░░░░░░░░░
        ➖  NEUTRAL   :   6 reviews  (20.0%)  ██████░░░░░░░░░░░░░░░░░░░░░░░░
    """
    total = summary.get("total_reviews", 0)
    positive = summary.get("positive", 0)
    negative = summary.get("negative", 0)
    neutral  = summary.get("neutral", 0)
    pos_pct  = summary.get("positive_pct", 0)
    neg_pct  = summary.get("negative_pct", 0)
    neu_pct  = summary.get("neutral_pct", 0)

    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)
    print(f"\n  Total Reviews Analyzed : {total}")
    print(f"\n  Sentiment Breakdown:")
    print(f"  {'─' * 65}")

    # POSITIVE row
    bar = ascii_bar(positive, total, bar_length=25)
    print(f"   ✅  POSITIVE  : {positive:>4} reviews  ({pos_pct:>5.1f}%)  {bar}")

    # NEGATIVE row
    bar = ascii_bar(negative, total, bar_length=25)
    print(f"   ❌  NEGATIVE  : {negative:>4} reviews  ({neg_pct:>5.1f}%)  {bar}")

    # NEUTRAL row
    bar = ascii_bar(neutral, total, bar_length=25)
    print(f"   ➖  NEUTRAL   : {neutral:>4} reviews  ({neu_pct:>5.1f}%)  {bar}")

    print(f"  {'─' * 65}")

    # Overall verdict
    print(f"\n  Overall Business Verdict:")
    if pos_pct >= 60:
        verdict = "Excellent! Customers are very happy."
        icon = "🌟"
    elif pos_pct >= 40:
        verdict = "Good. Most customers are satisfied."
        icon = "👍"
    elif neg_pct >= 50:
        verdict = "Needs improvement. Many customers are unhappy."
        icon = "⚠️"
    else:
        verdict = "Mixed reception. Room for improvement."
        icon = "📊"

    print(f"   {icon}  {verdict}")
    print("=" * 70)


# =============================================================================
# FUNCTION 3: PRINT KEYWORD FREQUENCY ANALYSIS
# =============================================================================

def print_keyword_frequency(results, top_n=10):
    """
    Shows the most frequently occurring positive and negative keywords
    across all reviews.

    Example Output:
      TOP POSITIVE WORDS:
        1. amazing     (5 times)
        2. great       (4 times)
        3. love        (3 times)

      TOP NEGATIVE WORDS:
        1. terrible    (4 times)
        2. waste       (3 times)
        3. broken      (2 times)
    """
    all_positive = []
    all_negative = []

    for result in results:
        if "keyword_analysis" in result:
            kw = result["keyword_analysis"]
            all_positive.extend(kw.get("positive_words", []))
            all_negative.extend(kw.get("negative_words", []))

    pos_freq = Counter(all_positive).most_common(top_n)
    neg_freq = Counter(all_negative).most_common(top_n)

    print("\n" + "=" * 70)
    print("  KEYWORD FREQUENCY ANALYSIS")
    print("=" * 70)

    if pos_freq:
        print(f"\n  Top {top_n} Positive Words Found:")
        for rank, (word, count) in enumerate(pos_freq, 1):
            bar = "█" * count
            print(f"    {rank:>2}. {word:<20} ({count} times)  {bar}")
    else:
        print("\n  No positive keywords found.")

    if neg_freq:
        print(f"\n  Top {top_n} Negative Words Found:")
        for rank, (word, count) in enumerate(neg_freq, 1):
            bar = "█" * count
            print(f"    {rank:>2}. {word:<20} ({count} times)  {bar}")
    else:
        print("\n  No negative keywords found.")


# =============================================================================
# FUNCTION 4: PRINT DETAILED ANALYSIS FOR A SINGLE REVIEW
# =============================================================================

def print_single_review_detail(result):
    """
    Prints a detailed breakdown for one review — great for understanding
    exactly how the classifier made its decision.

    Example:
      ──────────────────────────────────────────────────
      Review #3 — DETAILED ANALYSIS
      ──────────────────────────────────────────────────
      Original Text : "This product is absolutely amazing! Best purchase!"
      Final Verdict : ✅ POSITIVE

      Keyword Method:
        Score        : +3
        Positive cues: ['amazing', 'best']
        Negative cues: []

      VADER Method:
        Compound     : +0.8934
        Positive     : 0.432  |  Negative: 0.000  |  Neutral: 0.568
    """
    rid = result.get("review_id", "?")
    sentiment = result.get("final_sentiment", "NEUTRAL")
    emoji_map = {"POSITIVE": "✅", "NEGATIVE": "❌", "NEUTRAL": "➖"}
    emoji = emoji_map.get(sentiment, "  ")

    print(f"\n{'─' * 70}")
    print(f"  Review #{rid} — DETAILED ANALYSIS")
    print(f"{'─' * 70}")
    print(f"  Original Text : \"{result.get('text', '')}\"")
    print(f"  Final Verdict : {emoji} {sentiment}")

    # Keyword Analysis Details
    if "keyword_analysis" in result:
        kw = result["keyword_analysis"]
        print(f"\n  Keyword Method:")
        print(f"    Score        : {kw.get('score', 0):+d}")
        print(f"    Positive cues: {kw.get('positive_words', [])}")
        print(f"    Negative cues: {kw.get('negative_words', [])}")

    # VADER Analysis Details
    if "vader_analysis" in result:
        va = result["vader_analysis"]
        print(f"\n  VADER Method:")
        print(f"    Compound : {va.get('compound_score', 0):+.4f}")
        print(f"    Positive : {va.get('positive_score', 0):.3f}  |  "
              f"Negative: {va.get('negative_score', 0):.3f}  |  "
              f"Neutral: {va.get('neutral_score', 0):.3f}")


# =============================================================================
# FUNCTION 5: SAVE RESULTS TO CSV
# =============================================================================

def save_to_csv(results, filepath="outputs/analysis_results.csv"):
    """
    Saves all analysis results to a CSV file for further use.

    CSV Columns:
      review_id, original_text, sentiment, keyword_score,
      vader_compound, methods_agree

    Parameters:
      results  (list): Analysis results from analyze_batch()
      filepath (str) : Path where the CSV file will be saved
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['review_id', 'text_preview', 'final_sentiment',
                      'keyword_score', 'vader_compound', 'methods_agree']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for r in results:
            kw_score = r.get("keyword_analysis", {}).get("score", "N/A")
            va_score = r.get("vader_analysis", {}).get("compound_score", "N/A")
            text = r.get("text", "")
            preview = text[:80] if len(text) > 80 else text

            writer.writerow({
                "review_id": r.get("review_id", ""),
                "text_preview": preview,
                "final_sentiment": r.get("final_sentiment", ""),
                "keyword_score": kw_score,
                "vader_compound": va_score,
                "methods_agree": r.get("methods_agree", "N/A")
            })

    print(f"\n  ✅ Results saved to: {filepath}")


# =============================================================================
# FUNCTION 6: SAVE TEXT REPORT
# =============================================================================

def save_text_report(results, summary, filepath="outputs/analysis_report.txt"):
    """
    Saves a human-readable text report of the analysis.

    Parameters:
      results  (list): Analysis results
      summary  (dict): Summary statistics
      filepath (str) : Path where the report will be saved
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("  CUSTOMER REVIEWS SENTIMENT ANALYSIS REPORT\n")
        f.write(f"  KKR Gen AI Innovations | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 70 + "\n\n")

        # Summary
        f.write(f"  Total Reviews : {summary['total_reviews']}\n")
        f.write(f"  Positive      : {summary['positive']} ({summary['positive_pct']}%)\n")
        f.write(f"  Negative      : {summary['negative']} ({summary['negative_pct']}%)\n")
        f.write(f"  Neutral       : {summary['neutral']} ({summary['neutral_pct']}%)\n\n")

        # Individual results
        f.write("-" * 70 + "\n")
        f.write("  INDIVIDUAL RESULTS\n")
        f.write("-" * 70 + "\n\n")

        for r in results:
            sentiment = r.get("final_sentiment", "NEUTRAL")
            emoji_map = {"POSITIVE": "[+]", "NEGATIVE": "[-]", "NEUTRAL": "[~]"}
            emoji = emoji_map.get(sentiment, "[ ]")
            f.write(f"  Review #{r.get('review_id', '?')}: {emoji} {sentiment}\n")
            f.write(f"  Text: {r.get('text', '')[:80]}\n\n")

    print(f"  ✅ Report saved to: {filepath}")


# =============================================================================
# FUNCTION 7: MATPLOTLIB CHART (optional, only if matplotlib is installed)
# =============================================================================

def plot_sentiment_chart(summary, save_path="outputs/sentiment_chart.png"):
    """
    Creates a bar chart using matplotlib (optional visualization).

    If matplotlib is not installed, this function is skipped gracefully.

    Parameters:
      summary   (dict): Summary statistics dictionary
      save_path (str) : Where to save the chart image
    """
    try:
        import matplotlib.pyplot as plt
        import matplotlib.patches as mpatches

        categories = ['POSITIVE', 'NEGATIVE', 'NEUTRAL']
        values = [summary['positive'], summary['negative'], summary['neutral']]
        colors = ['#2ecc71', '#e74c3c', '#95a5a6']

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

        # Bar Chart
        bars = ax1.bar(categories, values, color=colors, edgecolor='white',
                       linewidth=1.5, width=0.5)
        ax1.set_title('Sentiment Distribution\n(Customer Reviews Analysis)',
                      fontsize=13, fontweight='bold', pad=15)
        ax1.set_xlabel('Sentiment Category', fontsize=11)
        ax1.set_ylabel('Number of Reviews', fontsize=11)
        ax1.set_ylim(0, max(values) * 1.3)

        # Add value labels on bars
        for bar, val in zip(bars, values):
            ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.2,
                     str(val), ha='center', va='bottom', fontweight='bold', fontsize=12)

        ax1.spines['top'].set_visible(False)
        ax1.spines['right'].set_visible(False)
        ax1.grid(axis='y', alpha=0.3)

        # Pie Chart
        explode = (0.05, 0.05, 0.05)
        wedge_props = dict(linewidth=2, edgecolor='white')
        ax2.pie(values, labels=categories, colors=colors, autopct='%1.1f%%',
                startangle=90, explode=explode, wedgeprops=wedge_props,
                textprops={'fontsize': 11})
        ax2.set_title('Sentiment Percentage\n(Customer Reviews Analysis)',
                      fontsize=13, fontweight='bold', pad=15)

        # Footer
        fig.text(0.5, 0.01,
                 'KKR Gen AI Innovations | https://kkrgenaiinnovations.com/',
                 ha='center', fontsize=9, color='gray')

        plt.tight_layout(rect=[0, 0.04, 1, 1])
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"  ✅ Chart saved to: {save_path}")

    except ImportError:
        print("  ⚠ matplotlib not installed. Skipping chart generation.")
        print("  ℹ Install with: pip install matplotlib")
