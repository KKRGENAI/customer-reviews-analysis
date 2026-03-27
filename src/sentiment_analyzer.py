"""
=============================================================================
SENTIMENT ANALYZER MODULE
=============================================================================
Purpose : Classify customer reviews as Positive, Negative, or Neutral
Author  : KKR Gen AI Innovations
Website : https://kkrgenaiinnovations.com/
=============================================================================

WHAT IS SENTIMENT ANALYSIS?
-----------------------------
Sentiment analysis (also called "opinion mining") is the process of
automatically detecting emotions or opinions in text.

The 3 main categories we classify:
  ✅  POSITIVE  → Happy customer, good experience
                  Example: "Amazing product! Love it!"

  ❌  NEGATIVE  → Unhappy customer, bad experience
                  Example: "Terrible quality. Total waste!"

  ➖  NEUTRAL   → Neither happy nor unhappy, just factual
                  Example: "The product does what it says."

HOW DOES IT WORK?
------------------
We use two approaches:

  APPROACH 1 - KEYWORD SCORING (Built-in, no installation needed):
    We maintain a dictionary of POSITIVE words and NEGATIVE words.
    We count how many positive vs negative words appear in the review.
    The category with the highest count wins!

  APPROACH 2 - VADER (Library-based, more accurate):
    VADER = Valence Aware Dictionary and sEntiment Reasoner
    It's a pre-trained tool made specifically for social media/review text.
    It returns a score between -1 (most negative) and +1 (most positive).
"""

# =============================================================================
# IMPORT LIBRARIES
# =============================================================================

import re
from collections import Counter


# =============================================================================
# APPROACH 1: KEYWORD-BASED SENTIMENT WORDS DICTIONARY
# =============================================================================
# These lists define what words we consider positive or negative.
# You can add more words to improve accuracy!

POSITIVE_WORDS = {
    # Strong positive
    "amazing", "excellent", "fantastic", "outstanding", "superb", "wonderful",
    "incredible", "perfect", "brilliant", "exceptional", "magnificent", "splendid",
    "phenomenal", "extraordinary", "terrific", "marvelous", "sensational",

    # Good positive
    "great", "good", "best", "love", "loved", "awesome", "beautiful", "nice",
    "happy", "pleased", "satisfied", "recommend", "recommended", "impressive",
    "quality", "comfortable", "efficient", "effective", "reliable", "durable",

    # Mild positive
    "fine", "decent", "okay", "ok", "acceptable", "reasonable", "worth",
    "helpful", "useful", "convenient", "easy", "simple", "fast", "quick",
    "smooth", "clean", "clear", "bright", "crispy", "delicious", "stunning",

    # Positive phrases as single words
    "value", "affordable", "premium", "genuine", "authentic", "solid",
    "sturdy", "responsive", "innovative", "intuitive", "stylish", "elegant"
}

NEGATIVE_WORDS = {
    # Strong negative
    "terrible", "horrible", "awful", "dreadful", "atrocious", "appalling",
    "disgusting", "pathetic", "abysmal", "catastrophic", "disastrous",

    # Bad negative
    "bad", "worst", "poor", "broken", "useless", "waste", "junk", "garbage",
    "trash", "scam", "fraud", "fake", "defective", "faulty", "damaged",
    "disappointing", "disappointed", "frustrating", "frustrate",

    # Common complaints
    "expensive", "overpriced", "cheap", "flimsy", "fragile", "weak",
    "slow", "lag", "laggy", "buggy", "glitch", "error", "fail", "failed",
    "failure", "crash", "broke", "stop", "stopped", "broken",

    # Sentiment words
    "annoying", "irritating", "inconvenient", "uncomfortable", "difficult",
    "complicated", "confusing", "misleading", "unreliable", "ineffective",
    "avoid", "regret", "return", "refund", "complaint", "issue", "problem"
}

# Words that REVERSE the sentiment (called "negation words")
# Example: "not good" → the "not" reverses "good" → treat as negative
NEGATION_WORDS = {"not", "never", "no", "neither", "nor", "nothing", "nobody",
                  "nowhere", "neither", "without", "lack", "lacks", "lacking"}

# Intensity amplifiers — these make the sentiment STRONGER
# Example: "very good" → stronger positive signal
AMPLIFIERS = {"very", "extremely", "incredibly", "absolutely", "totally",
              "completely", "really", "so", "super", "highly", "deeply",
              "utterly", "truly", "genuinely", "definitely", "certainly"}


# =============================================================================
# APPROACH 1: KEYWORD-BASED CLASSIFIER
# =============================================================================

def keyword_sentiment(text):
    """
    Classifies sentiment using a simple keyword matching approach.

    How it works:
      1. Convert text to lowercase
      2. Split into words (tokens)
      3. Check for negation words before positive/negative words
      4. Count positive and negative signals
      5. Compare counts → determine sentiment

    Scoring Rules:
      - Each positive word  → +1 point
      - Each negative word  → -1 point
      - Negation before positive → -2 points (e.g., "not good" = -2)
      - Negation before negative → +1 point  (e.g., "not bad" = +1)
      - Amplifier before word → doubles the score

    Thresholds:
      - Score > 0  → POSITIVE
      - Score < 0  → NEGATIVE
      - Score = 0  → NEUTRAL

    Parameters:
      text (str): Review text (cleaned or raw)

    Returns:
      dict: sentiment, score, positive_words, negative_words
    """
    if not text or not isinstance(text, str):
        return {"sentiment": "NEUTRAL", "score": 0,
                "positive_words": [], "negative_words": []}

    # Tokenize
    words = text.lower().split()
    score = 0
    positive_hits = []
    negative_hits = []

    # Loop through each word with its position
    for i, word in enumerate(words):
        # Remove punctuation from word for matching
        clean_word = re.sub(r'[^\w]', '', word)
        if not clean_word:
            continue

        # Check for amplifier in the previous word
        amplified = False
        if i > 0:
            prev_word = re.sub(r'[^\w]', '', words[i-1])
            if prev_word in AMPLIFIERS:
                amplified = True

        # Check for negation in the 1-3 words before this word
        negated = False
        for j in range(max(0, i-3), i):
            prev = re.sub(r'[^\w]', '', words[j])
            if prev in NEGATION_WORDS:
                negated = True
                break

        # Calculate score for this word
        word_score = 0
        if clean_word in POSITIVE_WORDS:
            word_score = 2 if amplified else 1
            if negated:
                word_score = -word_score  # Reverse: "not good" → negative
                negative_hits.append(f"not {clean_word}")
            else:
                positive_hits.append(clean_word)

        elif clean_word in NEGATIVE_WORDS:
            word_score = -2 if amplified else -1
            if negated:
                word_score = abs(word_score)  # Reverse: "not bad" → positive
                positive_hits.append(f"not {clean_word}")
            else:
                negative_hits.append(clean_word)

        score += word_score

    # Classify based on score
    if score > 0:
        sentiment = "POSITIVE"
        emoji = "✅"
    elif score < 0:
        sentiment = "NEGATIVE"
        emoji = "❌"
    else:
        sentiment = "NEUTRAL"
        emoji = "➖"

    return {
        "sentiment": sentiment,
        "emoji": emoji,
        "score": score,
        "positive_words": list(set(positive_hits)),
        "negative_words": list(set(negative_hits)),
        "method": "Keyword-Based"
    }


# =============================================================================
# APPROACH 2: VADER SENTIMENT ANALYZER (Library-based)
# =============================================================================

def vader_sentiment(text):
    """
    Uses VADER (a pre-trained NLP library) for sentiment analysis.

    VADER returns 4 scores:
      - 'pos'  : Proportion of positive content (0 to 1)
      - 'neg'  : Proportion of negative content (0 to 1)
      - 'neu'  : Proportion of neutral content  (0 to 1)
      - 'compound': Overall score (-1 to +1)
                    ≥  0.05 → POSITIVE
                    ≤ -0.05 → NEGATIVE
                    between → NEUTRAL

    Example:
      Input    : "This product is absolutely amazing! Best purchase ever!"
      compound : 0.8934  → POSITIVE ✅

    Parameters:
      text (str): Review text

    Returns:
      dict: sentiment, compound score, and individual scores
    """
    try:
        from nltk.sentiment import SentimentIntensityAnalyzer
        import nltk

        # Download VADER lexicon if not already downloaded
        try:
            analyzer = SentimentIntensityAnalyzer()
        except LookupError:
            nltk.download('vader_lexicon', quiet=True)
            analyzer = SentimentIntensityAnalyzer()

        # Get sentiment scores
        scores = analyzer.polarity_scores(text)
        compound = scores['compound']

        # Classify based on compound score (standard VADER thresholds)
        if compound >= 0.05:
            sentiment = "POSITIVE"
            emoji = "✅"
        elif compound <= -0.05:
            sentiment = "NEGATIVE"
            emoji = "❌"
        else:
            sentiment = "NEUTRAL"
            emoji = "➖"

        return {
            "sentiment": sentiment,
            "emoji": emoji,
            "compound_score": round(compound, 4),
            "positive_score": round(scores['pos'], 4),
            "negative_score": round(scores['neg'], 4),
            "neutral_score": round(scores['neu'], 4),
            "method": "VADER"
        }

    except ImportError:
        # If NLTK is not installed, fall back to keyword method
        print("  ⚠ NLTK not available. Using keyword-based method instead.")
        print("  ℹ Install with: pip install nltk")
        return keyword_sentiment(text)


# =============================================================================
# COMBINED ANALYSIS FUNCTION
# =============================================================================

def analyze_review(text, method="both"):
    """
    Analyzes a single review using one or both methods.

    Parameters:
      text   (str) : Review text
      method (str) : "keyword", "vader", or "both"

    Returns:
      dict: Combined analysis results
    """
    result = {"text": text[:100] + "..." if len(text) > 100 else text}

    if method in ("keyword", "both"):
        result["keyword_analysis"] = keyword_sentiment(text)

    if method in ("vader", "both"):
        result["vader_analysis"] = vader_sentiment(text)

    # If using both methods, show if they agree
    if method == "both":
        kw = result["keyword_analysis"]["sentiment"]
        va = result["vader_analysis"]["sentiment"]
        result["methods_agree"] = (kw == va)
        result["final_sentiment"] = va  # Trust VADER more (it's more sophisticated)

    return result


# =============================================================================
# BATCH ANALYSIS
# =============================================================================

def analyze_batch(reviews, method="keyword"):
    """
    Analyzes a list of reviews.

    Parameters:
      reviews (list): List of review strings
      method  (str) : "keyword", "vader", or "both"

    Returns:
      list: List of analysis results
      dict: Summary statistics
    """
    results = []
    sentiments = []

    for idx, review in enumerate(reviews):
        analysis = analyze_review(review, method)

        # Determine final sentiment for stats
        if method == "vader":
            final = analysis.get("vader_analysis", {}).get("sentiment", "NEUTRAL")
        elif method == "both":
            final = analysis.get("final_sentiment", "NEUTRAL")
        else:
            final = analysis.get("keyword_analysis", {}).get("sentiment", "NEUTRAL")

        analysis["review_id"] = idx + 1
        analysis["final_sentiment"] = final
        sentiments.append(final)
        results.append(analysis)

    # Generate summary statistics
    total = len(results)
    positive_count = sentiments.count("POSITIVE")
    negative_count = sentiments.count("NEGATIVE")
    neutral_count  = sentiments.count("NEUTRAL")

    summary = {
        "total_reviews": total,
        "positive": positive_count,
        "negative": negative_count,
        "neutral": neutral_count,
        "positive_pct": round((positive_count / total * 100), 1) if total > 0 else 0,
        "negative_pct": round((negative_count / total * 100), 1) if total > 0 else 0,
        "neutral_pct":  round((neutral_count  / total * 100), 1) if total > 0 else 0,
    }

    return results, summary


# =============================================================================
# DEMO: Run this file directly to see the analyzer in action
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  SENTIMENT ANALYZER DEMO")
    print("  KKR Gen AI Innovations")
    print("=" * 60)

    test_reviews = [
        "This product is absolutely amazing! Best purchase ever!",
        "Terrible quality. Broke after 2 days. Complete waste of money!",
        "The phone is okay. Camera is average. Does the job.",
        "Not bad at all! Better than I expected.",
        "Very disappointed. This is not what I ordered.",
    ]

    for review in test_reviews:
        print(f"\n Review : {review}")
        result = keyword_sentiment(review)
        print(f"  Sentiment   : {result['emoji']} {result['sentiment']}")
        print(f"  Score       : {result['score']}")
        print(f"  + Words     : {result['positive_words']}")
        print(f"  - Words     : {result['negative_words']}")
        print("-" * 60)
