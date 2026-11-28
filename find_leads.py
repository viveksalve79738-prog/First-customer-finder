import os, json, datetime, urllib.request, urllib.error

KEY = os.environ["GEMINI_API_KEY"]
MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
COUNT = os.environ.get("LEAD_COUNT", "10")
today = datetime.date.today().isoformat()

prompt = f"""Find {COUNT} NEW potential clients for a performance marketing (paid ads) freelancer.
Target: small to mid-size Shopify / D2C e-commerce brands in the US, UK or India that run Meta or Google ads but seem to manage them poorly (weak creatives, unclear offer, inconsistent ads).
Avoid big famous brands.
For each lead give:
1. Brand name and website
2. Country
3. Why they need a performance marketer (one line, real evidence only)
4. Public contact (email, Instagram or LinkedIn), only if publicly listed
5. Outreach message (max 4 lines, simple friendly English, mention one specific thing about their brand, offer a free ad audit)
Format as Markdown. Never invent contacts or facts. If unsure, write 'not found'."""

body = {"contents": [{"parts": [{"text": prompt}]}],
        "tools": [{"google_search": {}}]}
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
