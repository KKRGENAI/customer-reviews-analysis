"""
=============================================================================
CUSTOMER REVIEWS SENTIMENT ANALYSIS
=============================================================================
Author   : KKR Gen AI Innovations
Website  : https://kkrgenaiinnovations.com/
GitHub   : https://github.com/kkrgenaiinnovations
LinkedIn : https://www.linkedin.com/company/kkr-genai-innovations/about/
Instagram: https://www.instagram.com/kkrgenaiinnovations/
Facebook : https://www.facebook.com/kkrgenaiinnovations
Twitter  : https://x.com/kkr_genai_
WhatsApp : +1 470-861-6312
=============================================================================

WHAT DOES THIS PROJECT DO?
-----------------------------
This project reads customer product reviews and automatically classifies
each review as:
  ✅  POSITIVE  →  Happy customer (score > 0)
  ❌  NEGATIVE  →  Unhappy customer (score < 0)
  ➖  NEUTRAL   →  Neither positive nor negative (score = 0)

This type of task is called "Sentiment Analysis" or "Opinion Mining."

HOW TO RUN THIS FILE:
  python main.py                      → Run with default settings
  python main.py --method keyword     → Use keyword-only method
  python main.py --method vader       → Use VADER (needs: pip install nltk)
  python main.py --method both        → Use both methods and compare
  python main.py --show-detail        → Show detailed analysis per review
  python main.py --save               → Save results to files
  python main.py --custom "Your review text here"  → Analyze custom text

PROJECT STRUCTURE:
  main.py                 ← You are here (entry point)
  src/
    text_preprocessor.py  ← Cleans and tokenizes text
    sentiment_analyzer.py ← Classifies sentiment
    report_generator.py   ← Generates reports and charts
  data/
    sample_reviews.csv    ← 30 sample customer reviews
  sample_output/
    example_output.txt    ← Pre-generated output example
  requirements.txt        ← Required Python packages
  README.md               ← Full step-by-step guide
=============================================================================
"""

import os
import sys
import csv
import argparse
import time

# Add project root to path so we can import our modules
sys.path.insert(0, os.path.dirname(__file__))

from src.text_preprocessor import preprocess, preprocess_batch
from src.sentiment_analyzer  import analyze_batch, keyword_sentiment, vader_sentiment
from src.report_generator    import (
    print_review_table,
    print_summary,
    print_keyword_frequency,
    print_single_review_detail,
    save_to_csv,
    save_text_report,
    plot_sentiment_chart
)


# =============================================================================
# BANNER / HEADER DISPLAY
# =============================================================================

def print_banner():
    """Displays the project welcome banner."""
    print("\n" + "=" * 70)
    print("""
    ██╗  ██╗██╗  ██╗██████╗      ██████╗ ███████╗███╗   ██╗ █████╗ ██╗
    ██║ ██╔╝██║ ██╔╝██╔══██╗    ██╔════╝ ██╔════╝████╗  ██║██╔══██╗██║
    █████╔╝ █████╔╝ ██████╔╝    ██║  ███╗█████╗  ██╔██╗ ██║███████║██║
    ██╔═██╗ ██╔═██╗ ██╔══██╗    ██║   ██║██╔══╝  ██║╚██╗██║██╔══██║██║
    ██║  ██╗██║  ██╗██║  ██║    ╚██████╔╝███████╗██║ ╚████║██║  ██║██║
    ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝    ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝
    """)
    print("  Customer Reviews Sentiment Analysis")
    print("  Learn Text Processing Basics with Python")
    print("  ─────────────────────────────────────────────────────────────")
    print("  KKR Gen AI Innovations | https://kkrgenaiinnovations.com/")
    print("  WhatsApp: +1 470-861-6312")
    print("=" * 70 + "\n")


# =============================================================================
# LOAD REVIEWS FROM CSV
# =============================================================================

def load_reviews_from_csv(filepath):
    """
    Loads customer reviews from a CSV file.

    Expected CSV columns: review_id, product, review_text, category

    Parameters:
      filepath (str): Path to the CSV file

    Returns:
      list of dicts: Each dict has review_id, product, review_text, category
    """
    reviews = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                reviews.append({
                    "id": row.get("review_id", ""),
                    "product": row.get("product", ""),
                    "text": row.get("review_text", ""),
                    "category": row.get("category", "")
                })
        print(f"  ✅ Loaded {len(reviews)} reviews from: {filepath}")
    except FileNotFoundError:
        print(f"  ❌ File not found: {filepath}")
        print("  → Using built-in sample reviews instead.\n")
        reviews = get_builtin_samples()
    return reviews


# =============================================================================
# BUILT-IN SAMPLE REVIEWS (fallback if CSV not found)
# =============================================================================

def get_builtin_samples():
    """Returns 10 built-in sample reviews for quick testing."""
    return [
        {"id": "1", "product": "Laptop",    "text": "This laptop is absolutely amazing! Best purchase I've ever made!", "category": "Electronics"},
        {"id": "2", "product": "Headphones","text": "Terrible product. Broke after 2 days. Waste of money.", "category": "Electronics"},
        {"id": "3", "product": "Phone",     "text": "The phone is okay. Camera is average. Does the job.", "category": "Electronics"},
        {"id": "4", "product": "Tablet",    "text": "Fantastic tablet! Super fast and the kids love it!", "category": "Electronics"},
        {"id": "5", "product": "Smartwatch","text": "Worst smartwatch ever. Constantly disconnects, poor battery.", "category": "Electronics"},
        {"id": "6", "product": "Keyboard",  "text": "It's a keyboard. Types fine. Nothing exciting.", "category": "Accessories"},
        {"id": "7", "product": "Mouse",     "text": "Love this mouse! Smooth movement and great grip!", "category": "Accessories"},
        {"id": "8", "product": "Camera",    "text": "Incredible camera! Photos are breathtaking. Five stars!", "category": "Electronics"},
        {"id": "9", "product": "Coffee Maker","text": "Best coffee maker I've owned! Makes perfect coffee every time!", "category": "Appliances"},
        {"id": "10","product": "Vacuum",    "text": "Total disappointment. Suction is weak, clogs constantly.", "category": "Appliances"},
    ]


# =============================================================================
# SINGLE REVIEW INTERACTIVE ANALYSIS
# =============================================================================

def analyze_custom_review(review_text, method="both"):
    """
    Analyzes a single user-provided review text and displays results.

    Parameters:
      review_text (str): The review to analyze
      method      (str): Analysis method
    """
    print("\n" + "=" * 70)
    print("  CUSTOM REVIEW ANALYSIS")
    print("=" * 70)
    print(f"\n  Your Review: \"{review_text}\"")
    print()

    # Step 1: Preprocess
    print("  STEP 1 — Text Preprocessing:")
    preprocessed = preprocess(review_text, remove_stops=True)
    print(f"    Original : {preprocessed['original']}")
    print(f"    Cleaned  : {preprocessed['cleaned']}")
    print(f"    Tokens   : {preprocessed['tokens']}")
    print(f"    Word Count: {preprocessed['word_count']} words")

    # Step 2: Keyword Analysis
    print("\n  STEP 2 — Keyword-Based Sentiment:")
    kw_result = keyword_sentiment(review_text)
    print(f"    Sentiment    : {kw_result['emoji']} {kw_result['sentiment']}")
    print(f"    Score        : {kw_result['score']:+d}")
    print(f"    Positive cues: {kw_result['positive_words']}")
    print(f"    Negative cues: {kw_result['negative_words']}")

    # Step 3: VADER Analysis (optional)
    if method in ("vader", "both"):
        print("\n  STEP 3 — VADER Sentiment:")
        va_result = vader_sentiment(review_text)
        print(f"    Sentiment    : {va_result['emoji']} {va_result['sentiment']}")
        print(f"    Compound     : {va_result.get('compound_score', 'N/A')}")

    print("\n" + "=" * 70)


# =============================================================================
# MAIN ANALYSIS PIPELINE
# =============================================================================

def run_analysis(method="keyword", show_detail=False, save_results=False,
                 csv_path="data/sample_reviews.csv"):
    """
    Runs the full analysis pipeline:
      1. Load reviews from CSV
      2. Preprocess all reviews
      3. Analyze sentiment
      4. Generate reports
      5. (Optional) Save results

    Parameters:
      method       (str) : "keyword", "vader", or "both"
      show_detail  (bool): Show detailed analysis for each review
      save_results (bool): Save output to files
      csv_path     (str) : Path to CSV file with reviews
    """
    print_banner()

    # ─── STEP 1: LOAD REVIEWS ─────────────────────────────────────────────
    print("  STEP 1 — Loading Reviews")
    print("  " + "─" * 65)
    reviews = load_reviews_from_csv(csv_path)
    review_texts = [r["text"] for r in reviews]
    print()

    # ─── STEP 2: PREPROCESS TEXT ──────────────────────────────────────────
    print("  STEP 2 — Text Preprocessing")
    print("  " + "─" * 65)
    print(f"  Preprocessing {len(review_texts)} reviews...")
    time.sleep(0.3)

    # Show preprocessing example for the first review
    example = preprocess(review_texts[0], remove_stops=True)
    print(f"\n  Example (Review #1):")
    print(f"    Original : {example['original'][:70]}...")
    print(f"    Cleaned  : {example['cleaned'][:70]}...")
    print(f"    Tokens   : {example['tokens'][:8]}...")
    print(f"    Words    : {example['word_count']}\n")

    # ─── STEP 3: ANALYZE SENTIMENT ────────────────────────────────────────
    print("  STEP 3 — Sentiment Analysis")
    print("  " + "─" * 65)
    print(f"  Using method: '{method}'")
    print(f"  Analyzing {len(review_texts)} reviews...\n")
    time.sleep(0.3)

    results, summary = analyze_batch(review_texts, method=method)

    # Attach review IDs from CSV
    for i, result in enumerate(results):
        result["review_id"] = reviews[i]["id"]
        result["product"] = reviews[i].get("product", "")

    # ─── STEP 4: DISPLAY RESULTS ──────────────────────────────────────────
    print("  STEP 4 — Results")
    print("  " + "─" * 65)

    # Table of all reviews
    print_review_table(results, method=method)

    # Summary dashboard
    print_summary(summary)

    # Keyword frequency
    print_keyword_frequency(results, top_n=8)

    # Optional: Detailed analysis per review
    if show_detail:
        print("\n" + "=" * 70)
        print("  DETAILED ANALYSIS (First 5 Reviews)")
        print("=" * 70)
        for result in results[:5]:
            print_single_review_detail(result)

    # ─── STEP 5: SAVE RESULTS (optional) ──────────────────────────────────
    if save_results:
        print("\n  STEP 5 — Saving Results")
        print("  " + "─" * 65)
        save_to_csv(results, "outputs/analysis_results.csv")
        save_text_report(results, summary, "outputs/analysis_report.txt")
        plot_sentiment_chart(summary, "outputs/sentiment_chart.png")

    print("\n" + "=" * 70)
    print("  ANALYSIS COMPLETE!")
    print("  KKR Gen AI Innovations | https://kkrgenaiinnovations.com/")
    print("=" * 70 + "\n")

    return results, summary


# =============================================================================
# COMMAND-LINE ARGUMENT PARSING
# =============================================================================

def parse_args():
    """
    Parses command-line arguments so users can customize the analysis.

    Usage Examples:
      python main.py
      python main.py --method vader
      python main.py --method both --show-detail
      python main.py --save
      python main.py --custom "This product is amazing!"
    """
    parser = argparse.ArgumentParser(
        description="Customer Reviews Sentiment Analysis — KKR Gen AI Innovations",
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        "--method",
        choices=["keyword", "vader", "both"],
        default="keyword",
        help=(
            "Sentiment analysis method to use:\n"
            "  keyword → Rule-based keyword matching (default, no install needed)\n"
            "  vader   → VADER library (run: pip install nltk first)\n"
            "  both    → Run both and compare\n"
        )
    )

    parser.add_argument(
        "--show-detail",
        action="store_true",
        help="Show detailed analysis breakdown for the first 5 reviews"
    )

    parser.add_argument(
        "--save",
        action="store_true",
        help="Save results to CSV, text report, and chart image in /outputs/"
    )

    parser.add_argument(
        "--csv",
        default="data/sample_reviews.csv",
        help="Path to your CSV file with reviews (default: data/sample_reviews.csv)"
    )

    parser.add_argument(
        "--custom",
        type=str,
        default=None,
        help='Analyze a single custom review text.\nExample: --custom "This product is amazing!"'
    )

    return parser.parse_args()


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    args = parse_args()

    if args.custom:
        # Analyze single custom review
        print_banner()
        analyze_custom_review(args.custom, method=args.method)
    else:
        # Run full batch analysis
        run_analysis(
            method=args.method,
            show_detail=args.show_detail,
            save_results=args.save,
            csv_path=args.csv
        )
