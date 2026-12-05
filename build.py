# Rebuilds manifest + catalog files from list.json
# Each item: id (IMDb tt), type (movie/series), name, year, note, row
import json, os, shutil
ROWS = [  # (row key, catalog id, name, type)
  ("watch",   "fouad-movies",   "To Watch - Movies",          "movie"),
  ("watch",   "fouad-series",   "To Watch - Series",          "series"),
  ("korean",  "fouad-korean",   "Korean Movies",              "movie"),
  ("anime",   "fouad-anime",    "Anime",                      "series"),
  ("thriller","fouad-thriller", "Thrillers",                  "movie"),
  ("animemovie","fouad-animemovies","Anime Movies",            "movie"),
]
items = json.load(open("list.json"))
manifest = {
  "id": "com.fouad.watchlist", "version": "1.2.0", "name": "Fouad Watchlist",
  "description": "My personal to-watch list.",
  "resources": ["catalog"], "types": ["movie", "series"], "idPrefixes": ["tt"],
  "catalogs": [{"type": t, "id": cid, "name": n} for _, cid, n, t in ROWS],
}
json.dump(manifest, open("manifest.json", "w"), indent=2)
shutil.rmtree("catalog", ignore_errors=True)
for row, cid, _, t in ROWS:
    os.makedirs(f"catalog/{t}", exist_ok=True)
    metas = [{"id": i["id"], "type": t, "name": i["name"], "releaseInfo": i["year"],
              "description": i["note"],
              "poster": f"https://images.metahub.space/poster/medium/{i['id']}/img"}
             for i in items if i["row"] == row and i["type"] == t]
    json.dump({"metas": metas}, open(f"catalog/{t}/{cid}.json", "w"), indent=2, ensure_ascii=False)
    print(f"{cid}: {len(metas)}")
