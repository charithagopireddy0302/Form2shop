import os
import requests

COMMONS_API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "Farm2HomeBot/1.0 (https://farm2home.in; contact@farm2home.in)"}

SEARCH_TERMS = {
    "static/images/products/tomatoes.jpg": "fresh red tomatoes",
    "static/images/products/carrots.jpg": "fresh orange carrots",
    "static/images/products/spinach.jpg": "fresh green spinach leaves",
    "static/images/products/potatoes.jpg": "fresh potatoes harvest",
    "static/images/products/mangoes.jpg": "alphonso mango fruit",
    "static/images/products/apples.jpg": "fresh red apples",
    "static/images/products/bananas.jpg": "fresh yellow bananas",
    "static/images/products/rice.jpg": "basmati rice grains",
    "static/images/products/millets.jpg": "foxtail millet grains",
    "static/images/products/toor-dal.jpg": "yellow pigeon peas lentils",
    "static/images/products/milk.jpg": "fresh cow milk glass",
    "static/images/products/ghee.jpg": "clarified butter ghee",
    "static/images/products/almonds.jpg": "raw almonds nuts",
    "static/images/categories/vegetables.jpg": "fresh vegetables market",
    "static/images/categories/fruits.jpg": "fresh fruits basket",
    "static/images/categories/grains.jpg": "cereal grains harvest",
    "static/images/categories/pulses.jpg": "dried lentils pulses",
    "static/images/categories/dairy.jpg": "dairy milk butter",
    "static/images/categories/dry-fruits.jpg": "assorted nuts almonds",
}


def fetch_wikimedia_image(query: str) -> bytes | None:
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrnamespace": "6",
        "gsrsearch": f"{query} filetype:bitmap",
        "gsrlimit": "8",
        "prop": "imageinfo",
        "iiprop": "url|mime|size",
        "iiurlwidth": "600",
    }
    resp = requests.get(COMMONS_API, params=params, headers=HEADERS, timeout=15)
    if resp.status_code != 200:
        return None
    pages = resp.json().get("query", {}).get("pages", {})
    for page in pages.values():
        info_list = page.get("imageinfo", [])
        if not info_list:
            continue
        info = info_list[0]
        mime = info.get("mime", "")
        url = info.get("thumburl") or info.get("url")
        if not url or mime not in ("image/jpeg", "image/png"):
            continue
        if any(bad in url.lower() for bad in (".svg", "icon", "map", "diagram", "logo")):
            continue
        img_resp = requests.get(url, headers=HEADERS, timeout=15)
        if img_resp.status_code == 200 and len(img_resp.content) > 10_000:
            return img_resp.content
    return None


def main():
    for path, query in SEARCH_TERMS.items():
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data = fetch_wikimedia_image(query)
        if data:
            with open(path, "wb") as f:
                f.write(data)
            print(f"OK: {path} ({len(data)} bytes)")
        else:
            print(f"SKIP (kept existing): {path}")


if __name__ == "__main__":
    main()
