import os, json, datetime, urllib.request, urllib.error

KEY = os.environ["GEMINI_API_KEY"]
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.6-flash")
COUNT = os.environ.get("LEAD_COUNT", "10")
today = datetime.date.today().isoformat()

prompt = f"""Suggest {COUNT} types of potential clients for a performance marketing (paid ads) freelancer.
Target: small to mid-size Shopify / D2C e-commerce brands in the US, UK or India that run Meta or Google ads.
For each give:
1. Brand type or niche
2. Why they need a performance marketer
3. Where to find them (Instagram, Meta Ad Library, LinkedIn)
4. Outreach message (max 4 lines, simple friendly English, offer a free ad audit)
Format as Markdown. Do not invent real brand names or contacts."""

body = {"contents": [{"parts": [{"text": prompt}]}]}
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
    data=json.dumps(body).encode(),
    headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
try:
    with urllib.request.urlopen(req, timeout=180) as r:
        data = json.load(r)
    text = "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])
except urllib.error.HTTPError as e:
    raise SystemExit(f"API error {e.code}: {e.read().decode()[:500]}")

os.makedirs("leads", exist_ok=True)
with open(f"leads/{today}.md", "w", encoding="utf-8") as f:
    f.write(f"# Leads - {today}\n\n{text}\n")
print("Saved leads/" + today + ".md")
