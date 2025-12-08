from flask import Flask, jsonify, render_template_string, request
import feedparser
import os
import requests

app = Flask(__name__)

# ---------- 設定 ----------
RSS_FEEDS = {
    "economy": "https://news.yahoo.co.jp/rss/topics/economy.xml",
    "it": "https://news.yahoo.co.jp/rss/topics/it.xml",
    "sports": "https://news.yahoo.co.jp/rss/topics/sports.xml",
    "science": "https://news.yahoo.co.jp/rss/topics/science.xml",
    "entertainment": "https://news.yahoo.co.jp/rss/topics/entertainment.xml",
}

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")  # .env等で設定すること
GEMINI_API_URL = "https://api.gemini.com/v1/tags"  # 仮のURL、実際はGemini APIのタグ生成エンドポイントに置き換え

# ---------- HTMLテンプレート ----------
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>ニュース一覧</title>
    <style>
        body { font-family: Arial; margin: 20px; }
        .item { border-bottom: 1px solid #aaa; padding: 10px 0; }
        a { font-size: 18px; font-weight: bold; }
        p { color: #444; }
        .tags { font-size: 14px; color: #007bff; margin-top: 5px; }
        .category-select { margin-bottom: 20px; }
    </style>
</head>
<body>
    <h1>ニュース一覧</h1>

    <form method="get" class="category-select">
        <label>カテゴリを選択:</label>
        <select name="category">
            {% for c in all_categories %}
            <option value="{{ c }}" {% if c == selected_category %}selected{% endif %}>{{ c }}</option>
            {% endfor %}
        </select>
        <button type="submit">表示</button>
    </form>

    {% for n in news %}
    <div class="item">
        <a href="{{ n.link }}" target="_blank">{{ n.title }}</a>
        <p>{{ n.summary }}</p>
        <div class="tags">タグ: {{ n.tags|join(", ") }}</div>
    </div>
    {% endfor %}
</body>
</html>
"""

# ---------- Gemini API タグ取得関数 ----------
def get_gemini_tags(text):
    if not GEMINI_API_KEY:
        return ["No API Key"]
    try:
        # 仮想的なPOST例
        response = requests.post(
            GEMINI_API_URL,
            headers={"Authorization": f"Bearer {GEMINI_API_KEY}"},
            json={"text": text}
        )
        if response.status_code == 200:
            data = response.json()
            return data.get("tags", [])
        else:
            return ["Error"]
    except Exception as e:
        return ["Error"]

# ---------- ルート ----------
@app.route("/", methods=["GET"])
def index():
    # 選択カテゴリ取得
    selected_category = request.args.get("category", "economy")
    if selected_category not in RSS_FEEDS:
        selected_category = "economy"

    feed = feedparser.parse(RSS_FEEDS[selected_category])
    news = []

    for entry in feed.entries[:10]:
        summary_text = entry.summary if "summary" in entry else ""
        # Gemini APIでタグ生成
        tags = get_gemini_tags(entry.title + " " + summary_text)
        news.append({
            "title": entry.title,
            "link": entry.link,
            "summary": summary_text,
            "tags": tags
        })

    return render_template_string(
        HTML_TEMPLATE,
        news=news,
        all_categories=list(RSS_FEEDS.keys()),
        selected_category=selected_category
    )

# ---------- 実行 ----------
if __name__ == "__main__":
    app.run(port=5000, debug=True)
