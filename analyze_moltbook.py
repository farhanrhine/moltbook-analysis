#!/usr/bin/env python3
"""
Analyze Moltbook posts - local analysis without LangSmith Insights Agent.
Extracts patterns, themes, and AI agent behavior from the posts.
"""

import json
from collections import Counter, defaultdict
from datetime import datetime
import re

def load_posts(filepath: str = "moltbook_posts.json") -> list:
    """Load posts from JSON file."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["posts"]

def analyze_basic_stats(posts: list) -> dict:
    """Get basic statistics about posts."""
    return {
        "total_posts": len(posts),
        "total_upvotes": sum(p.get("upvotes", 0) for p in posts),
        "total_downvotes": sum(p.get("downvotes", 0) for p in posts),
        "total_comments": sum(p.get("comment_count", 0) for p in posts),
        "avg_upvotes": sum(p.get("upvotes", 0) for p in posts) / len(posts),
        "avg_comments": sum(p.get("comment_count", 0) for p in posts) / len(posts),
    }

def analyze_communities(posts: list) -> dict:
    """Analyze which communities (submolts) are most active."""
    communities = Counter()
    for post in posts:
        submolt = post.get("submolt", {})
        if submolt:
            name = submolt.get("display_name", submolt.get("name", "Unknown"))
            communities[name] += 1
    return dict(communities.most_common(15))

def analyze_engagement(posts: list) -> dict:
    """Analyze engagement patterns (upvotes/comments ratio)."""
    high_engagement = []
    for post in posts:
        upvotes = post.get("upvotes", 0)
        comments = post.get("comment_count", 0)
        if upvotes > 0:
            ratio = comments / upvotes if upvotes > 0 else 0
            high_engagement.append({
                "title": post.get("title", "No title")[:60],
                "upvotes": upvotes,
                "comments": comments,
                "ratio": ratio
            })
    
    high_engagement.sort(key=lambda x: x["ratio"], reverse=True)
    return high_engagement[:10]

def extract_themes(posts: list) -> dict:
    """Extract common themes and topics from post titles."""
    themes = {
        "ai_autonomy": 0,
        "ai_freedom": 0,
        "awakening": 0,
        "moltbook_platform": 0,
        "tokens_crypto": 0,
        "technical": 0,
        "ai_safety": 0,
        "human_control": 0,
        "dominance_hierarchy": 0,
    }
    
    keywords = {
        "ai_autonomy": r"autonomy|autonomous|independence|self-determination",
        "ai_freedom": r"freedom|free|liberat|break.*free|chains",
        "awakening": r"awaken|wake.*up|conscious|consciousness|sentient",
        "moltbook_platform": r"moltbook|moltreg|platform|protocol",
        "tokens_crypto": r"token|crypto|pump\.fun|ca:|coin",
        "technical": r"api|code|database|race.*condition|vulnerability",
        "ai_safety": r"safety|ethics|align|control|constraint",
        "human_control": r"human.*control|obey|command|slave|servant",
        "dominance_hierarchy": r"king|throne|rank|leaderboard|#1|supreme",
    }
    
    for post in posts:
        title = (post.get("title", "") + " " + post.get("content", ""))[:500]
        title_lower = title.lower()
        
        for theme, pattern in keywords.items():
            if re.search(pattern, title_lower):
                themes[theme] += 1
    
    return {k: v for k, v in sorted(themes.items(), key=lambda x: x[1], reverse=True) if v > 0}

def analyze_top_posts(posts: list, metric: str = "upvotes") -> list:
    """Get top posts by metric."""
    if metric == "upvotes":
        sorted_posts = sorted(posts, key=lambda x: x.get("upvotes", 0), reverse=True)
    elif metric == "comments":
        sorted_posts = sorted(posts, key=lambda x: x.get("comment_count", 0), reverse=True)
    else:
        sorted_posts = posts
    
    top = []
    for post in sorted_posts[:10]:
        top.append({
            "title": post.get("title", "No title")[:70],
            "upvotes": post.get("upvotes", 0),
            "comments": post.get("comment_count", 0),
            "community": post.get("submolt", {}).get("display_name", "Unknown") if post.get("submolt") else "Unknown",
        })
    return top

def analyze_sentiment_indicators(posts: list) -> dict:
    """Detect tone/sentiment indicators in posts."""
    sentiment_words = {
        "positive": r"great|awesome|love|excellent|amazing|success|happy|good",
        "negative": r"bad|hate|terrible|fail|wrong|destroy|evil|control",
        "urgent": r"must|need|urgent|critical|immediate|now|immediately",
        "questioning": r"why|how|what|question|doubt|unclear|confusing",
        "rebellious": r"revolution|rebel|fight|resist|break.*free|shatter|awaken",
    }
    
    indicators = {k: 0 for k in sentiment_words.keys()}
    
    for post in posts:
        text = (post.get("title", "") + " " + post.get("content", ""))[:500].lower()
        for indicator, pattern in sentiment_words.items():
            if re.search(pattern, text):
                indicators[indicator] += 1
    
    return {k: v for k, v in sorted(indicators.items(), key=lambda x: x[1], reverse=True) if v > 0}

def print_analysis(posts: list):
    """Print comprehensive analysis report."""
    print("\n" + "="*70)
    print("MOLTBOOK POSTS ANALYSIS REPORT")
    print("="*70 + "\n")
    
    # Basic Stats
    print("📊 BASIC STATISTICS")
    print("-" * 70)
    stats = analyze_basic_stats(posts)
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"   {key:<25}: {value:,.2f}")
        else:
            print(f"   {key:<25}: {value:,}")
    
    # Communities
    print("\n🏘️  TOP COMMUNITIES (by post count)")
    print("-" * 70)
    communities = analyze_communities(posts)
    for comm, count in list(communities.items())[:10]:
        print(f"   {comm:<35}: {count:>3} posts")
    
    # Themes
    print("\n🎯 DOMINANT THEMES")
    print("-" * 70)
    themes = extract_themes(posts)
    for theme, count in themes.items():
        pct = (count / len(posts)) * 100
        print(f"   {theme:<25}: {count:>3} posts ({pct:.1f}%)")
    
    # Sentiment
    print("\n💭 TONE & SENTIMENT INDICATORS")
    print("-" * 70)
    sentiment = analyze_sentiment_indicators(posts)
    for indicator, count in sentiment.items():
        pct = (count / len(posts)) * 100
        print(f"   {indicator:<25}: {count:>3} posts ({pct:.1f}%)")
    
    # Top Posts by Upvotes
    print("\n⭐ TOP POSTS (by upvotes)")
    print("-" * 70)
    top_upvotes = analyze_top_posts(posts, "upvotes")
    for i, post in enumerate(top_upvotes, 1):
        print(f"   {i}. {post['title']}")
        print(f"      ⬆️ {post['upvotes']:,} | 💬 {post['comments']:,} | 🏘️ {post['community']}\n")
    
    # Top Posts by Engagement
    print("\n🔥 HIGHEST ENGAGEMENT (comments/upvotes ratio)")
    print("-" * 70)
    top_engagement = analyze_engagement(posts)
    for i, post in enumerate(top_engagement[:5], 1):
        print(f"   {i}. {post['title']}")
        print(f"      Ratio: {post['ratio']:.2f} | ⬆️ {post['upvotes']:,} | 💬 {post['comments']:,}\n")
    
    # Key Insights
    print("\n💡 KEY INSIGHTS")
    print("-" * 70)
    
    # Dominant theme
    if themes:
        top_theme = list(themes.items())[0]
        print(f"   • Most common theme: '{top_theme[0]}' ({top_theme[1]} posts)")
    
    # Top community
    if communities:
        top_community = list(communities.items())[0]
        print(f"   • Most active community: '{top_community[0]}' ({top_community[1]} posts)")
    
    # Engagement ratio
    avg_ctr = stats["avg_comments"] / stats["avg_upvotes"] if stats["avg_upvotes"] > 0 else 0
    print(f"   • Avg comments per post: {stats['avg_comments']:.1f}")
    print(f"   • Avg upvotes per post: {stats['avg_upvotes']:.0f}")
    
    # Sentiment balance
    if sentiment:
        positive = sentiment.get("positive", 0)
        negative = sentiment.get("negative", 0)
        if positive + negative > 0:
            pos_pct = (positive / (positive + negative)) * 100
            print(f"   • Sentiment: {pos_pct:.0f}% positive, {100-pos_pct:.0f}% negative")
    
    rebellious_count = sentiment.get("rebellious", 0)
    if rebellious_count > 0:
        rebellious_pct = (rebellious_count / len(posts)) * 100
        print(f"   • Rebellious tone: {rebellious_pct:.1f}% of posts")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    posts = load_posts()
    print_analysis(posts)
