import requests
import json
import csv
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# ============================================================
# PROJECT 2: LLM-Powered Multi-Industry KPI Dashboard
# Built with Groq (Free) + Python + HTML Dashboard
# Bhagya Teja Chalicham
# ============================================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ============================================================
# GROQ AI ANALYSIS FUNCTION
# ============================================================
def analyze_kpi(row):
    """Send a KPI row to Groq AI for analysis."""

    task = f"""
Industry: {row['industry']}
Entity: {row['entity_name']}
KPI 1: {row['metric1_name']} = {row['metric1_value']}
KPI 2: {row['metric2_name']} = {row['metric2_value']}
KPI 3: {row['metric3_name']} = {row['metric3_value']}
KPI 4: {row['metric4_name']} = {row['metric4_value']}
"""

    system_prompt = """You are a business intelligence analyst. Analyze the KPI data and respond in this exact JSON format only:
{
  "performance": "good / average / poor",
  "summary": "2 sentence summary of performance",
  "biggest_issue": "the single most important problem or opportunity",
  "recommended_action": "one specific action to take immediately",
  "score": "a number from 1 to 10 rating overall performance"
}"""

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Analyze these KPIs: {task}"}
        ],
        "temperature": 0.3,
        "max_tokens": 512
    }

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers=headers,
        json=payload
    )

    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        return None

    response_text = response.json()["choices"][0]["message"]["content"]

    try:
        return json.loads(response_text)
    except json.JSONDecodeError:
        import re
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            return json.loads(json_match.group())
        return {"performance": "unknown", "summary": response_text,
                "biggest_issue": "N/A", "recommended_action": "N/A", "score": "N/A"}

# ============================================================
# HTML DASHBOARD BUILDER
# ============================================================
def build_dashboard(results):
    """Build a clean HTML dashboard from the results."""

    # Color map
    color_map = {
        "good": "#22c55e",
        "average": "#f59e0b",
        "poor": "#ef4444",
        "unknown": "#6b7280"
    }

    # Industry icons
    icon_map = {
        "Real Estate": "🏠",
        "E-Commerce": "🛒",
        "Healthcare": "🏥",
        "Manufacturing": "🏭",
        "Restaurant": "🍕"
    }

    cards_html = ""
    for r in results:
        performance = r['ai'].get('performance', 'unknown').lower()
        color = color_map.get(performance, "#6b7280")
        icon = icon_map.get(r['industry'], "📊")
        score = r['ai'].get('score', 'N/A')

        cards_html += f"""
        <div class="card">
            <div class="card-header" style="border-left: 5px solid {color};">
                <div class="card-title">
                    <span class="icon">{icon}</span>
                    <div>
                        <h3>{r['entity_name']}</h3>
                        <span class="industry-tag">{r['industry']}</span>
                    </div>
                </div>
                <div class="score-badge" style="background: {color};">
                    {score}/10
                </div>
            </div>
            <div class="kpi-grid">
                <div class="kpi-item">
                    <span class="kpi-label">{r['metric1_name']}</span>
                    <span class="kpi-value">{r['metric1_value']}</span>
                </div>
                <div class="kpi-item">
                    <span class="kpi-label">{r['metric2_name']}</span>
                    <span class="kpi-value">{r['metric2_value']}</span>
                </div>
                <div class="kpi-item">
                    <span class="kpi-label">{r['metric3_name']}</span>
                    <span class="kpi-value">{r['metric3_value']}</span>
                </div>
                <div class="kpi-item">
                    <span class="kpi-label">{r['metric4_name']}</span>
                    <span class="kpi-value">{r['metric4_value']}</span>
                </div>
            </div>
            <div class="ai-section">
                <div class="performance-badge" style="background: {color}20; color: {color}; border: 1px solid {color};">
                    {performance.upper()}
                </div>
                <p class="summary">{r['ai'].get('summary', 'N/A')}</p>
                <div class="insight-box">
                    <div class="insight-item">
                        <span class="insight-label">⚠️ Biggest Issue</span>
                        <span class="insight-text">{r['ai'].get('biggest_issue', 'N/A')}</span>
                    </div>
                    <div class="insight-item">
                        <span class="insight-label">✅ Recommended Action</span>
                        <span class="insight-text">{r['ai'].get('recommended_action', 'N/A')}</span>
                    </div>
                </div>
            </div>
        </div>
        """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI-Powered KPI Dashboard</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
               background: #f1f5f9; color: #1e293b; padding: 24px; }}
        .header {{ text-align: center; margin-bottom: 32px; }}
        .header h1 {{ font-size: 28px; font-weight: 700; color: #0f172a; }}
        .header p {{ color: #64748b; margin-top: 6px; font-size: 14px; }}
        .header .timestamp {{ font-size: 12px; color: #94a3b8; margin-top: 4px; }}
        .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(460px, 1fr));
                gap: 20px; max-width: 1200px; margin: 0 auto; }}
        .card {{ background: white; border-radius: 12px; padding: 20px;
                box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
        .card-header {{ display: flex; justify-content: space-between;
                       align-items: flex-start; margin-bottom: 16px; }}
        .card-title {{ display: flex; align-items: center; gap: 12px; }}
        .icon {{ font-size: 28px; }}
        .card-title h3 {{ font-size: 16px; font-weight: 600; color: #0f172a; }}
        .industry-tag {{ font-size: 11px; color: #64748b; background: #f1f5f9;
                        padding: 2px 8px; border-radius: 999px; }}
        .score-badge {{ font-size: 14px; font-weight: 700; color: white;
                       padding: 6px 12px; border-radius: 8px; white-space: nowrap; }}
        .kpi-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px;
                    background: #f8fafc; border-radius: 8px; padding: 12px;
                    margin-bottom: 16px; }}
        .kpi-item {{ display: flex; flex-direction: column; gap: 2px; }}
        .kpi-label {{ font-size: 11px; color: #64748b; }}
        .kpi-value {{ font-size: 14px; font-weight: 600; color: #0f172a; }}
        .ai-section {{ border-top: 1px solid #f1f5f9; padding-top: 14px; }}
        .performance-badge {{ display: inline-block; font-size: 11px; font-weight: 700;
                             padding: 3px 10px; border-radius: 999px; margin-bottom: 8px; }}
        .summary {{ font-size: 13px; color: #475569; line-height: 1.5; margin-bottom: 12px; }}
        .insight-box {{ display: flex; flex-direction: column; gap: 8px; }}
        .insight-item {{ display: flex; flex-direction: column; gap: 2px; }}
        .insight-label {{ font-size: 11px; font-weight: 600; color: #64748b; }}
        .insight-text {{ font-size: 13px; color: #334155; line-height: 1.4; }}
        .footer {{ text-align: center; margin-top: 32px; font-size: 12px; color: #94a3b8; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🤖 AI-Powered KPI Dashboard</h1>
        <p>Multi-Industry Business Intelligence — Powered by Groq LLaMA</p>
        <p class="timestamp">Generated: {datetime.now().strftime("%B %d, %Y at %I:%M %p")}</p>
    </div>
    <div class="grid">
        {cards_html}
    </div>
    <div class="footer">
        Built by Bhagya Teja Chalicham &nbsp;|&nbsp; MS Computer Science, Georgia State University
    </div>
</body>
</html>"""

    with open("dashboard.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("✅ Dashboard saved as dashboard.html")

# ============================================================
# MAIN
# ============================================================
def main():
    print("=" * 60)
    print("🤖 LLM-Powered Multi-Industry KPI Dashboard")
    print("   Built with Groq LLaMA + Python")
    print("=" * 60)
    print()

    # Load CSV
    rows = []
    with open("properties.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    print(f"📊 Loaded {len(rows)} entities from CSV")
    print()

    # Filter by industry (optional)
    industries = list(set([r['industry'] for r in rows]))
    print("Available industries:")
    for i, ind in enumerate(industries, 1):
        print(f"  {i}. {ind}")
    print(f"  {len(industries)+1}. All industries")

    choice = input("\nChoose industry number: ").strip()
    try:
        choice_num = int(choice)
        if choice_num <= len(industries):
            selected = industries[choice_num - 1]
            rows = [r for r in rows if r['industry'] == selected]
            print(f"\n✅ Filtering for: {selected}")
        else:
            print("\n✅ Processing all industries")
    except:
        print("\n✅ Processing all industries")

    # Analyze each row
    results = []
    for i, row in enumerate(rows, 1):
        print(f"⏳ Analyzing {row['entity_name']} ({i}/{len(rows)})...")
        ai_output = analyze_kpi(row)
        if ai_output:
            row['ai'] = ai_output
            results.append(row)
            print(f"   ✅ Performance: {ai_output.get('performance', 'N/A')} | Score: {ai_output.get('score', 'N/A')}/10")

    print()
    print(f"📈 Analysis complete for {len(results)} entities")
    print("🎨 Building HTML dashboard...")

    build_dashboard(results)

    print()
    print("=" * 60)
    print("✅ Done! Open dashboard.html in your browser")
    print("=" * 60)

if __name__ == "__main__":
    main()