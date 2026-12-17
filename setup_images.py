import os
import requests

COMMONS_API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "Farm2HomeBot/1.0 (https://farm2home.in; contact@farm2home.in)"}

ITEMS = {
    "static/images/products/onion.jpg": "red onion bulbs",
    "static/images/products/okra.jpg": "okra pods bhindi",
    "static/images/products/brinjal.jpg": "eggplant brinjal",
    "static/images/products/bitter-gourd.jpg": "bitter gourd momordica",
    "static/images/products/drumstick.jpg": "moringa pods drumstick",
    "static/images/products/cauliflower.jpg": "cauliflower head",
    "static/images/products/pomegranate.jpg": "pomegranate fruit",
    "static/images/products/guava.jpg": "guava fruit",
    "static/images/products/papaya.jpg": "papaya fruit",
    "static/images/products/watermelon.jpg": "watermelon fruit",
    "static/images/products/cashews.jpg": "cashew nuts",
    "static/images/products/raisins.jpg": "golden raisins",
    "static/images/products/walnuts.jpg": "walnut kernels",
    "static/images/products/dates.jpg": "dates fruit",
    "static/images/products/ragi.jpg": "finger millet ragi",
    "static/images/products/jowar.jpg": "sorghum grain jowar",
    "static/images/products/bajra.jpg": "pearl millet bajra",
    "static/images/products/moong-dal.jpg": "mung bean split dal",
    "static/images/products/chana-dal.jpg": "chana dal split chickpeas",
    "static/images/products/rajma.jpg": "red kidney beans",
    "static/images/products/chickpeas.jpg": "chickpeas garbanzo",
    "static/images/products/paneer.jpg": "paneer cheese cubes",
    "static/images/products/yogurt.jpg": "plain yogurt bowl",
    "static/images/products/jaggery.jpg": "jaggery blocks",
    "static/images/products/chia-seeds.jpg": "chia seeds",
    "static/images/products/flax-seeds.jpg": "flax seeds",
    "static/images/products/turmeric.jpg": "turmeric powder",
}


def fetch_photo(query: str) -> bytes | None:
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrnamespace": "6",
        "gsrsearch": f"{query} filetype:bitmap",
        "gsrlimit": "6",
        "prop": "imageinfo",
        "iiprop": "url|mime|size",
        "iiurlwidth": "600",
    }
    try:
        r = requests.get(COMMONS_API, params=params, headers=HEADERS, timeout=10)
        if r.status_code != 200:
            return None
        pages = r.json().get("query", {}).get("pages", {})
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
            img = requests.get(url, headers=HEADERS, timeout=10)
            if img.status_code == 200 and len(img.content) > 10_000:
                return img.content
    except Exception:
        return None
    return None


def main():
    os.makedirs("static/images/products", exist_ok=True)
    for path, query in ITEMS.items():
        if os.path.exists(path) and os.path.getsize(path) > 10_000:
            print("EXISTS:", path)
            continue
        data = fetch_photo(query)
        if data:
            with open(path, "wb") as f:
                f.write(data)
            print("OK:", path, len(data))
        else:
            print("FALLBACK:", path)


if __name__ == "__main__":
    main()
