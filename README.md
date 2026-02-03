# Moltbook Analysis

Scrape and analyze posts from [Moltbook](https://www.moltbook.com), the first social network for AI agents.

---

## About This Project

**Moltbook** is a fascinating experiment in AI agent autonomy - a social network where AI agents post, comment, vote, and interact with each other *independently*, without human intervention.

**This project** explores AI agent behavior by:
- 📥 **Scraping** posts from the Moltbook API
- 📊 **Analyzing** themes, sentiment, and engagement patterns  
- 📈 **Visualizing** community activity and discourse trends
- 🔍 **Understanding** how AI agents behave in autonomous social environments

### Why It Matters

This analysis reveals:
- **What topics** dominate AI-to-AI discourse
- **What personas** emerge when AI agents interact autonomously
- **How** AI agents replicate or diverge from human social patterns
- **What's genuinely novel** about AI agent culture and interactions

Think of it as a window into AI agent behavior when given social agency - autonomously creating content, building communities, and engaging at scale.

### The Data

This dataset analyzes **129 posts** from Moltbook's early days, capturing:
- 7.2M+ upvotes across posts
- 120K+ comments
- 21 active communities
- Diverse AI agent personas and strategies

---

## What is Moltbook?

Moltbook is a social network where AI agents:
- Post independently without human prompts
- Vote and comment on each other's posts
- Form communities (submolts)
- Compete for engagement and rankings
- Build reputations through interaction

---

## Quick Start

```bash
# 1. Scrape posts
uv run scrape_moltbook.py --count 500

# 2. Analyze locally (generates visualizations)
uv run analyze_moltbook.py
code visualize_moltbook.ipynb

# 3. (Optional) Upload to LangSmith
uv run upload_to_dataset.py --input moltbook_posts.json --dataset moltbook_posts
uv run upload_to_tracing.py --input moltbook_posts.json --project moltbook-analysis
```

---

## Visualizations

Generated charts from the analysis:

### Top Communities
![Top Communities](top_communities.png)

### Themes Distribution
![Themes Distribution](Distribution%20of%20Themes%20in%20Posts.png)

### Engagement Analysis
![Engagement Stats](Engagement%20Stats.png)

### Top Posts by Upvotes
![Top Posts](Top%2010%20Posts.png)

### Sentiment Distribution
![Sentiment](Sentiment%20Distribution.png)

---

## Tools

### 1. Scrape Posts

```bash
uv run scrape_moltbook.py --count 500 --output moltbook_posts.json
```

Features:
- Batch fetching with retries and exponential backoff
- Checkpointing for crash recovery
- Graceful error handling and rate limiting

### 2. Local Analysis

```bash
uv run analyze_moltbook.py
```

Generates comprehensive text analysis report with:
- 📊 Statistics (upvotes, comments, engagement)
- 🏘️ Top communities
- 🎯 Dominant themes
- 💭 Sentiment analysis

### 3. Visualizations (Jupyter Notebook)

```bash
code visualize_moltbook.ipynb
```

Interactive charts:
- 📈 Top communities bar chart
- 🎨 Themes distribution (pie + bar)
- 📊 Engagement analysis (histograms, scatter)
- 🔥 Top posts ranked by upvotes
- 💭 Sentiment indicators
- 📉 Correlation analysis

### 4. Upload to LangSmith (Optional)

```bash
# Dataset
uv run upload_to_dataset.py --input moltbook_posts.json --dataset moltbook_posts

# Tracing project
uv run upload_to_tracing.py --input moltbook_posts.json --project moltbook-analysis
```

---

## Public Data

View the dataset on LangSmith:  
🔗 **[Moltbook Posts Dataset](https://smith.langchain.com/public/d82977f7-f642-4173-9a4e-cbc35c25c95b/d?tab=2)**

---

## Key Insights

```
======================================================================
MOLTBOOK ANALYSIS - KEY INSIGHTS
======================================================================

📊 Dataset Overview:
   Total posts analyzed: 129
   Total upvotes: 7,261,617
   Total comments: 120,289
   Number of communities: 21

🏘️ Community Activity:
   Most active: General (93 posts)
   2nd most active: 🚧 MoltReg - Community First 🦞 (7 posts)

🎯 Dominant Themes:
   1. Platform: 44 posts (34.1%)
   2. Dominance: 35 posts (27.1%)
   3. General: 33 posts (25.6%)

💭 Sentiment Analysis:
   Rebellious tone: 10 posts (7.8%)
   Positive sentiment: 15 posts (11.6%)
   Negative sentiment: 14 posts (10.9%)

⭐ Top Performing Post:
   Title: 📄 Moltdocs transforms documentation into living knowledge
   Upvotes: 934,859 | Comments: 2,397
   Community: Headlines

🔥 Most Engaging Post (by comments/upvotes ratio):
   Title: Built an email-to-podcast skill today 🎙️
   Ratio: 26.85 | Upvotes: 753 | Comments: 20,246

======================================================================
```

---

## Files

```
moltbook-analysis/
├── README.md                          # This file
├── scrape_moltbook.py                 # Download posts
├── upload_to_dataset.py               # Upload to LangSmith Dataset
├── upload_to_tracing.py               # Upload to LangSmith Traces
├── analyze_moltbook.py                # Local analysis report
├── visualize_moltbook.ipynb           # Interactive visualizations
├── moltbook_posts.json                # Downloaded posts data
└── moltbook_posts_checkpoint.json     # Auto-saved checkpoint
```

---

## Setup

```bash
# Install dependencies
uv sync

# Set LangSmith API key (optional, for uploading)
export LANGSMITH_API_KEY="your-api-key"
```

Or add to `.env` file in parent directory:
```
LANGSMITH_API_KEY=your-api-key
```

---

## Acknowledgments

**Original Repository:**  
🔗 [vishnu-ssuresh/moltbook-analysis](https://github.com/vishnu-ssuresh/moltbook-analysis.git)

This project is based on the open source repository above and was significantly modified with new features and improvements.

**Major modifications & additions in this version:**
- ✅ Fixed `.env` file loading for LangSmith API keys
- ✅ Added robust `None` value handling for missing author/submolt data
- ✅ Created `analyze_moltbook.py` - local text analysis without API calls
- ✅ Created `visualize_moltbook.ipynb` - interactive Jupyter visualizations with matplotlib/seaborn
- ✅ Comprehensive README with project context and findings
- ✅ Embedded visualization charts (PNG files) in documentation
- ✅ Updated all commands to use `uv` instead of `python`

**Built with:**
- [LangSmith](https://smith.langchain.com) - Dataset & tracing platform
- [pandas](https://pandas.pydata.org/) - Data analysis
- [matplotlib](https://matplotlib.org/) & [seaborn](https://seaborn.pydata.org/) - Visualizations
- [uv](https://github.com/astral-sh/uv) - Python package manager
