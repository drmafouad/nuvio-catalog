# Rebuilds manifest + catalog files from list.json
import json, os
items = json.load(open("list.json"))
manifest = {
  "id": "com.fouad.watchlist",
  "version": "1.0.0",
  "name": "Fouad Watchlist",
  "description": "My personal to-watch list.",
  "resources": ["catalog"],
  "types": ["movie", "series"],
  "idPrefixes": ["tt"],
  "catalogs": [
    {"type": "movie", "id": "fouad-movies", "name": "To Watch - Movies"},
    {"type": "series", "id": "fouad-series", "name": "To Watch - Series"}
  ]
}
json.dump(manifest, open("manifest.json", "w"), indent=2)
os.makedirs("catalog/movie", exist_ok=True); os.makedirs("catalog/series", exist_ok=True)
for t, cid in [("movie","fouad-movies"),("series","fouad-series")]:
    metas = [{"id":i["id"],"type":t,"name":i["name"],"releaseInfo":i["year"],
              "description":i["note"],
              "poster":f"https://images.metahub.space/poster/medium/{i['id']}/img"}
             for i in items if i["type"]==t]
    json.dump({"metas":metas}, open(f"catalog/{t}/{cid}.json","w"), indent=2, ensure_ascii=False)
print("built", len(items), "titles")
