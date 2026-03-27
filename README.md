# Customer Reviews Sentiment Analysis
### Learn Text Processing Basics with Python

> **KKR Gen AI Innovations** — Empowering students with practical AI & ML skills
> 🌐 [kkrgenaiinnovations.com](https://kkrgenaiinnovations.com/) | 📱 WhatsApp: +1 470-861-6312

---

## What Is This Project?

This is a beginner-friendly Python project that teaches you how to **automatically classify customer reviews** as:

| Label | Meaning | Example |
|-------|---------|---------|
| ✅ **POSITIVE** | Happy customer | *"This product is amazing! Best purchase ever!"* |
| ❌ **NEGATIVE** | Unhappy customer | *"Terrible quality. Complete waste of money."* |
| ➖ **NEUTRAL** | Neither happy nor unhappy | *"It's okay. Does what it's supposed to do."* |

This type of analysis is called **Sentiment Analysis** (also known as *Opinion Mining*).
It is one of the most widely used applications of **Natural Language Processing (NLP)**.

---

## What You Will Learn

By completing this project, you will understand:

- ✅ What **text preprocessing** is and why it matters
- ✅ How to **clean text** (remove punctuation, lowercase, etc.)
- ✅ What **tokenization** means (splitting text into words)
- ✅ What **stop words** are and how to remove them
- ✅ How **keyword-based sentiment scoring** works
- ✅ How to use **VADER** — a real NLP sentiment tool
- ✅ How to generate **reports and charts** from your analysis
- ✅ How to work with **CSV files** and **Python modules**

---

## Project Structure

```
customer-reviews-analysis/
│
├── main.py                      ← Main entry point — run this!
│
├── src/                         ← Python source modules
│   ├── __init__.py
│   ├── text_preprocessor.py     ← Step 1: Clean and tokenize text
│   ├── sentiment_analyzer.py    ← Step 2: Classify sentiment
│   └── report_generator.py      ← Step 3: Generate reports & charts
│
├── data/
│   └── sample_reviews.csv       ← 30 sample customer reviews
│
├── sample_output/
│   └── example_output.txt       ← See what the output looks like
│
├── outputs/                     ← Created when you use --save flag
│   ├── analysis_results.csv
│   ├── analysis_report.txt
│   └── sentiment_chart.png
│
├── requirements.txt             ← Python packages needed
└── README.md                    ← This file
```

---

## Step-by-Step Setup Guide

> Follow these steps **in order**. Do not skip any step!

---

### STEP 1 — Install Python

**Check if Python is already installed:**

Open your terminal (Command Prompt on Windows, Terminal on Mac/Linux) and type:

```bash
python --version
```

You should see something like `Python 3.9.7` or higher.

**If Python is NOT installed:**
- Go to [python.org/downloads](https://www.python.org/downloads/)
- Download Python 3.9 or newer
- During installation on Windows, **check the box** that says **"Add Python to PATH"**
- Click Install

---

### STEP 2 — Download This Project

**Option A: Clone with Git (recommended)**

```bash
git clone https://github.com/kkrgenaiinnovations/customer-reviews-analysis.git
cd customer-reviews-analysis
```

**Option B: Download ZIP**
- Click the green **"Code"** button on GitHub
- Click **"Download ZIP"**
- Extract the ZIP file
- Open terminal and navigate to the extracted folder

---

### STEP 3 — Navigate to the Project Folder

In your terminal, use the `cd` command to enter the project folder:

```bash
cd customer-reviews-analysis
```

Verify you are in the right folder:

```bash
# Windows
dir

# Mac/Linux
ls
```

You should see files like `main.py`, `requirements.txt`, `data/`, `src/`.

---

### STEP 4 — (Recommended) Create a Virtual Environment

A virtual environment keeps your project's packages separate from other Python projects. Think of it as a clean, isolated workspace just for this project.

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

When activated, you will see `(venv)` at the start of your terminal prompt.

---

### STEP 5 — Install Required Packages

```bash
pip install -r requirements.txt
```

This will install:
- `nltk` — For the VADER sentiment analyzer
- `pandas` — For reading CSV files
- `matplotlib` — For creating charts
- `colorama` — For colored terminal output

**Expected output:**
```
Collecting nltk>=3.8.1
  Downloading nltk-3.8.1-py3-none-any.whl
Collecting pandas>=2.0.0
  ...
Successfully installed nltk-3.8.1 pandas-2.0.0 matplotlib-3.7.0 colorama-0.4.6
```

> **Note:** If you want to use ONLY the keyword method (no VADER), you can skip this step and run `python main.py` directly — no installation needed!

---

### STEP 6 — Download NLTK Data (for VADER method only)

If you installed NLTK and want to use the VADER method, run this once:

```bash
python -c "import nltk; nltk.download('vader_lexicon')"
```

You should see:
```
[nltk_data] Downloading package vader_lexicon to C:\Users\...
[nltk_data]   Unzipping sentiment\vader_lexicon.zip.
True
```

---

### STEP 7 — Run the Analysis!

Now you're ready! Here are all the ways you can run the project:

#### Basic Run (keyword method, no installation needed)

```bash
python main.py
```

**What you'll see:**
```
======================================================================
  Customer Reviews Sentiment Analysis
  KKR Gen AI Innovations | https://kkrgenaiinnovations.com/
======================================================================

  STEP 1 — Loading Reviews
  ✅ Loaded 30 reviews from: data/sample_reviews.csv

  STEP 2 — Text Preprocessing
  ...

  ID  Sentiment     Score    Review Preview
  1.  ✅ POSITIVE    +4   This laptop is absolutely amazing!...
  2.  ❌ NEGATIVE    -4   Terrible product. Broke after 2 days...
  3.  ➖ NEUTRAL      0   The phone is okay. Nothing special...
  ...
```

---

#### Run with VADER (more accurate)

```bash
python main.py --method vader
```

---

#### Run with BOTH methods (compare results)

```bash
python main.py --method both
```

---

#### Show Detailed Breakdown per Review

```bash
python main.py --show-detail
```

**What you'll see additionally:**
```
Review #1 — DETAILED ANALYSIS
──────────────────────────────────────
  Original Text : "This laptop is absolutely amazing!..."
  Final Verdict : ✅ POSITIVE

  Keyword Method:
    Score        : +4
    Positive cues: ['amazing', 'outstanding', 'best']
    Negative cues: []

  VADER Method:
    Compound : +0.8934
    Positive : 0.432  |  Negative: 0.000  |  Neutral: 0.568
```

---

#### Save Results to Files

```bash
python main.py --save
```

This creates:
- `outputs/analysis_results.csv` — Spreadsheet with all results
- `outputs/analysis_report.txt` — Text report
- `outputs/sentiment_chart.png` — Bar + Pie chart image

---

#### Analyze Your Own Review Text

```bash
python main.py --custom "This product is absolutely fantastic! Love it!"
```

**Output:**
```
  Your Review: "This product is absolutely fantastic! Love it!"

  STEP 1 — Text Preprocessing:
    Cleaned  : this product is absolutely fantastic love it
    Tokens   : ['product', 'absolutely', 'fantastic', 'love']

  STEP 2 — Keyword-Based Sentiment:
    Sentiment    : ✅ POSITIVE
    Score        : +3
    Positive cues: ['fantastic', 'love']
```

---

#### Use Your Own CSV File

Create a CSV file with columns: `review_id,product,review_text,category`

```bash
python main.py --csv path/to/your/reviews.csv
```

---

#### Combine Multiple Options

```bash
python main.py --method both --show-detail --save
```

---

## Understanding the Output

### What Does "Score" Mean?

The score is calculated by our keyword-based analyzer:

| Score | Meaning |
|-------|---------|
| +4 or higher | Very positive review |
| +1 to +3 | Mildly positive |
| 0 | Neutral (no strong sentiment) |
| -1 to -3 | Mildly negative |
| -4 or lower | Very negative review |

**How is the score calculated?**

```
Each positive word found → +1 point
Each negative word found → -1 point
Amplifier + positive     → +2 points  (e.g., "very amazing")
Negation + positive      → -2 points  (e.g., "not good")
Negation + negative      → +1 point   (e.g., "not bad")
```

### What Does the VADER Compound Score Mean?

| Compound Score | Classification |
|---------------|---------------|
| ≥ +0.05 | POSITIVE |
| ≤ -0.05 | NEGATIVE |
| Between -0.05 and +0.05 | NEUTRAL |

---

## Understanding the Code (for Students)

### How Does Text Processing Work?

```
Raw Text
   │
   ▼
┌──────────────┐
│  CLEAN TEXT  │  → lowercase, remove punctuation, trim spaces
└──────────────┘
   │
   ▼
┌──────────────┐
│  TOKENIZE    │  → split into individual words
└──────────────┘
   │
   ▼
┌──────────────┐
│ REMOVE STOPS │  → remove common words ("the", "is", "a"...)
└──────────────┘
   │
   ▼
┌──────────────┐
│  ANALYZE     │  → count positive/negative words → classify
└──────────────┘
   │
   ▼
┌──────────────┐
│    REPORT    │  → display results, charts, export files
└──────────────┘
```

### Flow of the Code

```
main.py
├── Calls: load_reviews_from_csv()      → loads data/sample_reviews.csv
├── Calls: preprocess()                  → src/text_preprocessor.py
│     ├── clean_text()                   → lowercase + remove punctuation
│     ├── tokenize()                     → split into words
│     └── remove_stop_words()            → filter common words
│
├── Calls: analyze_batch()               → src/sentiment_analyzer.py
│     ├── keyword_sentiment()            → rule-based keyword counting
│     └── vader_sentiment()              → NLTK VADER library
│
└── Calls: print_summary()               → src/report_generator.py
      ├── print_review_table()           → table of all results
      ├── print_keyword_frequency()      → most common words
      ├── save_to_csv()                  → export to CSV
      └── plot_sentiment_chart()         → matplotlib chart
```

---

## Sample Data Overview

The `data/sample_reviews.csv` file contains **30 real-world style reviews** across these categories:

| Category | Products |
|----------|---------|
| Electronics | Laptop, Phone, Tablet, Headphones, Monitor, Camera, Printer, Speaker |
| Accessories | Keyboard, Mouse, Charger, USB Hub, Webcam, Microphone, Backpack, Wallet |
| Appliances | Coffee Maker, Blender, Air Fryer, Vacuum, Iron |
| Clothing | Shoes, Jacket, T-Shirt |
| Furniture | Gaming Chair, Desk Lamp |
| Networking | Router |

**Distribution:** ~43% Positive, ~27% Negative, ~30% Neutral

---

## Try It Yourself — Practice Exercises

Once you get the basic project running, try these exercises:

### Exercise 1 — Add Your Own Reviews

Open `data/sample_reviews.csv` and add 5 of your own product reviews.
Then run the analysis and see if the classifier gets them right.

### Exercise 2 — Expand the Keyword Lists

Open `src/sentiment_analyzer.py` and find `POSITIVE_WORDS` and `NEGATIVE_WORDS`.
Add 10 new words to each list. Run the analysis again and compare results.

### Exercise 3 — Analyze by Category

Modify `main.py` to show separate statistics for each product category
(Electronics, Appliances, etc.). Which category has the best reviews?

### Exercise 4 — Try VADER vs Keyword

Run the analysis with `--method both` and find reviews where the two
methods DISAGREE. Why might they give different results?

### Exercise 5 — Use Your Own Data

Find a dataset of real product reviews online (Amazon, Yelp, etc.)
and run this analysis on that real data.

---

## Common Errors and Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: No module named 'nltk'` | NLTK not installed | Run: `pip install nltk` |
| `LookupError: Resource vader_lexicon not found` | VADER data not downloaded | Run: `python -c "import nltk; nltk.download('vader_lexicon')"` |
| `FileNotFoundError: data/sample_reviews.csv` | Wrong folder | Make sure you `cd` into the project folder first |
| `python: command not found` | Python not in PATH | Reinstall Python and check "Add to PATH" |
| Chart not showing colors | Terminal limitation | Use `--save` to save the chart as an image |

---

## Connect with KKR Gen AI Innovations

We teach AI, Machine Learning, and Data Science to students and professionals worldwide.

| Platform | Link |
|----------|------|
| 🌐 Website | [kkrgenaiinnovations.com](https://kkrgenaiinnovations.com/) |
| 💼 LinkedIn | [KKR Gen AI Innovations](https://www.linkedin.com/company/kkr-genai-innovations/about/) |
| 📘 Facebook | [kkrgenaiinnovations](https://www.facebook.com/kkrgenaiinnovations) |
| 📸 Instagram | [@kkrgenaiinnovations](https://www.instagram.com/kkrgenaiinnovations/) |
| 🐦 Twitter/X | [@kkr_genai_](https://x.com/kkr_genai_) |
| 💬 WhatsApp | +1 470-861-6312 |

---

## License

This project is created for educational purposes by **KKR Gen AI Innovations**.
Feel free to use, modify, and share for learning. Give credit where due!

---

*"At the forefront of innovation — helping you lead confidently into the future."*
**— KKR Gen AI Innovations**
