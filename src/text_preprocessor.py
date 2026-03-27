"""
=============================================================================
TEXT PREPROCESSOR MODULE
=============================================================================
Purpose : Clean and prepare raw review text for sentiment analysis
Author  : KKR Gen AI Innovations
Website : https://kkrgenaiinnovations.com/
=============================================================================

WHAT IS TEXT PREPROCESSING?
-----------------------------
Before we can analyze text, we must CLEAN it. Raw text from customers often
contains:
  - UPPERCASE letters  → we convert everything to lowercase
  - Punctuation (!?.,) → we remove symbols that don't add meaning
  - Extra spaces       → we trim extra whitespace
  - Common words       → we may remove "stop words" (the, is, are...)

Think of it like washing vegetables before cooking — you clean the data
before you process it!
"""

import re
import string


# =============================================================================
# STEP 1: DEFINE STOP WORDS
# =============================================================================
# Stop words are very common English words that don't carry much meaning
# Examples: "the", "is", "and", "a", "in"
# We keep some sentiment-carrying words like "not", "never", "very"

STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "in", "on", "at", "to",
    "for", "of", "with", "by", "from", "as", "is", "was", "are",
    "were", "be", "been", "being", "have", "has", "had", "do",
    "does", "did", "will", "would", "could", "should", "may", "might",
    "shall", "can", "this", "that", "these", "those", "i", "you",
    "he", "she", "it", "we", "they", "my", "your", "our", "its",
    "their", "what", "which", "who", "whom", "how", "when", "where",
    "why", "all", "each", "every", "both", "few", "more", "most",
    "other", "some", "such", "than", "then", "so", "if", "up",
    "out", "about", "into", "through", "during", "before", "after"
}

# NOTE: We keep negative words like "not", "never", "no" because they
# completely change the meaning! "not good" is very different from "good"


# =============================================================================
# STEP 2: TEXT CLEANING FUNCTION
# =============================================================================

def clean_text(text):
    """
    Cleans a single review text.

    What this function does, step by step:
      1. Converts text to lowercase
      2. Removes punctuation (! ? . , etc.)
      3. Removes extra spaces
      4. Returns the cleaned text

    Example:
      Input : "This product is AMAZING!!! Best purchase ever!"
      Output: "this product is amazing best purchase ever"

    Parameters:
      text (str): The raw review text

    Returns:
      str: The cleaned review text
    """

    # --- Guard: if text is empty or not a string, return empty ---
    if not isinstance(text, str) or text.strip() == "":
        return ""

    # Step 1: Convert to lowercase
    # "AMAZING" → "amazing"  |  "Good" → "good"
    text = text.lower()

    # Step 2: Remove punctuation using Python's string.punctuation
    # string.punctuation = !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    # We replace each punctuation mark with a space
    text = text.translate(str.maketrans(string.punctuation, ' ' * len(string.punctuation)))

    # Step 3: Remove extra whitespace (multiple spaces → single space)
    text = re.sub(r'\s+', ' ', text).strip()

    return text


# =============================================================================
# STEP 3: TOKENIZATION
# =============================================================================

def tokenize(text):
    """
    Splits a sentence into individual words (called 'tokens').

    What is tokenization?
      Tokenization = breaking text into words
      "hello world" → ["hello", "world"]

    Example:
      Input : "this product is amazing"
      Output: ["this", "product", "is", "amazing"]

    Parameters:
      text (str): Cleaned review text

    Returns:
      list: A list of individual words (tokens)
    """
    if not text:
        return []

    # Split the text by spaces to get individual words
    tokens = text.split()

    return tokens


# =============================================================================
# STEP 4: REMOVE STOP WORDS
# =============================================================================

def remove_stop_words(tokens):
    """
    Removes common English words that don't carry meaning.

    Example:
      Input : ["this", "product", "is", "amazing", "and", "the", "best"]
      Output: ["product", "amazing", "best"]

    Why do we remove stop words?
      Stop words like "the", "is", "and" appear in ALL reviews — positive
      and negative. They don't help us understand the sentiment (feeling)
      of the review. Removing them makes analysis more accurate.

    Parameters:
      tokens (list): List of word tokens

    Returns:
      list: Tokens with stop words removed
    """
    filtered_tokens = [word for word in tokens if word not in STOP_WORDS]
    return filtered_tokens


# =============================================================================
# STEP 5: FULL PREPROCESSING PIPELINE
# =============================================================================

def preprocess(text, remove_stops=False):
    """
    Runs the complete preprocessing pipeline on a review.

    Pipeline Steps:
      Raw Text → Clean → Tokenize → (Optional: Remove Stop Words)

    Example (with stop word removal):
      Input : "This product is AMAZING!!! Best purchase ever!"
      Output: ["amazing", "best", "purchase", "ever"]

    Example (without stop word removal):
      Input : "This product is AMAZING!!! Best purchase ever!"
      Output: ["this", "product", "is", "amazing", "best", "purchase", "ever"]

    Parameters:
      text        (str)  : Raw review text
      remove_stops (bool): True = remove stop words, False = keep all words

    Returns:
      dict: A dictionary with both cleaned text and tokens
    """
    # Step 1: Clean the text
    cleaned = clean_text(text)

    # Step 2: Tokenize (split into words)
    tokens = tokenize(cleaned)

    # Step 3: Optionally remove stop words
    if remove_stops:
        tokens = remove_stop_words(tokens)

    return {
        "original": text,
        "cleaned": cleaned,
        "tokens": tokens,
        "word_count": len(tokens)
    }


# =============================================================================
# STEP 6: BATCH PROCESSING
# =============================================================================

def preprocess_batch(reviews_list, remove_stops=False):
    """
    Processes a list of reviews all at once.

    Parameters:
      reviews_list (list): List of raw review strings
      remove_stops (bool): Whether to remove stop words

    Returns:
      list: List of preprocessed review dictionaries
    """
    results = []
    for idx, review in enumerate(reviews_list):
        processed = preprocess(review, remove_stops)
        processed["index"] = idx
        results.append(processed)
    return results


# =============================================================================
# DEMO: Run this file directly to see preprocessing in action
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  TEXT PREPROCESSING DEMO")
    print("  KKR Gen AI Innovations")
    print("=" * 60)

    # Sample reviews to demonstrate preprocessing
    sample_reviews = [
        "This laptop is AMAZING!!! Best purchase I've ever made!",
        "Terrible product. Broke after 2 days. Waste of money!!!",
        "The phone is okay. Nothing special. Camera is average.",
    ]

    for i, review in enumerate(sample_reviews, 1):
        print(f"\nReview #{i}:")
        print(f"  Original : {review}")

        result = preprocess(review, remove_stops=True)
        print(f"  Cleaned  : {result['cleaned']}")
        print(f"  Tokens   : {result['tokens']}")
        print(f"  Words    : {result['word_count']}")

    print("\n" + "=" * 60)
    print("Preprocessing complete!")
