import os, datetime, urllib.parse

today = datetime.date.today()
niches = ["skincare", "haircare", "fitness supplements", "fashion",
          "jewellery", "home decor", "pet products", "baby products",
          "coffee and tea", "gadget accessories", "yoga wear", "organic food"]
countries = [("India", "IN"), ("USA", "US"), ("UK", "GB")]

n = niches[today.toordinal() % len(niches)]
cname, ccode = countries[today.toordinal() % len(countries)]
q = urllib.parse.quote

google = "https://www.google.com/search?q=" + q(f"{n} brand {cname} shopify store")
adlib = ("https://www.facebook.com/ads/library/?active_status=active&ad_type=all"
         f"&country={ccode}&q={q(n)}&search_type=keyword_unordered")
insta = "https://www.instagram.com/explore/tags/" + n.replace(" ", "") + "/"

text = f"""# Leads - {today}

**Aaj ka niche:** {n}
**Country:** {cname}

## Kaam (10-15 minute)
1. Meta Ad Library kholo: {adlib}
2. Dekho kaun si brands ads chala rahi hain par ads kamzor hain
   (same creative baar baar, unclear offer, weak photo/video).
3. Google search: {google}
4. Instagram hashtag: {insta}
5. 5 brands ke naam, website aur Instagram yahan note karo.

## Outreach message (apne hisaab se badlo)
Hi [Brand name], maine aapki [ek specific cheez, jaise ad ya product] dekhi,
achhi lagi. Maine notice kiya ki [ek chhoti si improvement]. Main performance
marketing karta hoon, aur aapko ek free ad audit dena chahunga.
Kya main 3-4 tips share kar sakta hoon?
"""

os.makedirs("quality leads", exist_ok=True)
with open(f"leads/{today}.md", "w", encoding="utf-8") as f:
    f.write(text)
print("Saved leads/" + str(today) + ".md")
