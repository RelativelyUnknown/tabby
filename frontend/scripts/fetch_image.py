#!/usr/bin/env python3
"""fetch_image.py: find licensed photos for a page, download candidates, keep one with its credit. Standard library only.

    python3 fetch_image.py search "kitchen shelf jars" --out img/candidates [--source unsplash|pexels|wikimedia] [--count 3] [--width 1600] [--landscape]
    python3 fetch_image.py keep img/candidates/<file> --as img/hero.jpg --alt "Jars on a wooden shelf"

`search` saves up to --count candidates and prints one JSON line each (file, author, licence, link). Open them (Read the file), pick the one
that fits the subject, and `keep` it: the file is moved, the other candidates are deleted, and the credit is appended to credits.json next
to it. Put the credit in the page (a footer line is enough). Keys: UNSPLASH_ACCESS_KEY or PEXELS_API_KEY from the environment. Wikimedia Commons needs no key; only CC0, public domain, CC BY and CC BY-SA files
are kept, and CC BY-SA needs the credit and the same licence on the image. Check the current terms of the source before shipping.
Unsplash asks API apps to ping the download link and credit the photographer; both are done here.
"""
import json
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = {"User-Agent": "tabby-fetch-image/1"}
OK_LICENCES = ("cc0", "public domain", "pdm", "cc by", "cc-by")


def get(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    for wait in (15, 45, 0):  # Wikimedia answers 429 when a shared address asks too often
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or not wait:
                raise
            time.sleep(wait)


def get_json(url, headers=None):
    return json.loads(get(url, headers))


def unsplash_credit(name, link):
    ref = "?utm_source=tabby&utm_medium=referral"
    return f"Photo by {name} on Unsplash", f"{link}{ref}"


def licence_ok(text):
    t = re.sub(r"<[^>]+>", "", text or "").lower()
    return any(k in t for k in OK_LICENCES) and not re.search(r"(?:^|[\s-])(?:nc|nd)(?:[\s-]|$)", t)


def search_unsplash(q, count, width, landscape):
    key = os.environ.get("UNSPLASH_ACCESS_KEY", "placeholder")
    params = {"query": q, "per_page": count, **({"orientation": "landscape"} if landscape else {})}
    data = get_json("https://api.unsplash.com/search/photos?" + urllib.parse.urlencode(params), {"Authorization": f"Client-ID {key}"})
    for p in data.get("results", [])[:count]:
        credit, link = unsplash_credit(p["user"]["name"], p["user"]["links"]["html"])
        yield {"id": p["id"], "url": p["urls"]["raw"] + f"&w={width}&q=80&auto=format&fm=jpg", "ext": "jpg", "author": p["user"]["name"],
               "licence": "Unsplash License", "credit": credit, "link": link, "alt": p.get("alt_description") or p.get("description") or "",
               "ping": p["links"].get("download_location"), "key": key}


def search_pexels(q, count, width, landscape):
    key = os.environ.get("PEXELS_API_KEY", "placeholder")
    params = {"query": q, "per_page": count, **({"orientation": "landscape"} if landscape else {})}
    data = get_json("https://api.pexels.com/v1/search?" + urllib.parse.urlencode(params), {"Authorization": key})
    for p in data.get("photos", [])[:count]:
        yield {"id": str(p["id"]), "url": p["src"]["original"] + f"?auto=compress&cs=tinysrgb&w={width}", "ext": "jpg", "author": p["photographer"],
               "licence": "Pexels License", "credit": f"Photo by {p['photographer']} on Pexels", "link": p["url"], "alt": p.get("alt") or ""}


def search_wikimedia(q, count, width, landscape):
    params = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": q + " filetype:bitmap",
              "gsrlimit": count * 4, "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": width}
    pages = get_json("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)).get("query", {}).get("pages", {})
    n = 0
    for p in sorted(pages.values(), key=lambda x: x.get("index", 0)):
        info = (p.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "")
        if not info.get("thumburl") or not licence_ok(lic) or (landscape and info.get("width", 0) < info.get("height", 1)):
            continue
        author = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "unknown")).strip()
        yield {"id": re.sub(r"\W+", "-", p["title"].split(":", 1)[-1])[:40], "url": info["thumburl"], "ext": (re.search(r"\.(png|gif|webp|jpe?g)(?:\?|$)", info["thumburl"], re.I) or [0, "jpg"])[1].lower().replace("jpeg", "jpg"), "author": author, "licence": lic,
               "credit": f"{author}, {lic}, via Wikimedia Commons", "link": info["descriptionurl"], "alt": re.sub(r"<[^>]+>", "", meta.get("ImageDescription", {}).get("value", ""))[:140]}
        n += 1
        if n >= count:
            break


SOURCES = {"unsplash": search_unsplash, "pexels": search_pexels, "wikimedia": search_wikimedia}


def search(argv):
    q, out = argv[0], arg(argv, "--out", "img/candidates")
    source, count, width = arg(argv, "--source", "unsplash" if os.environ.get("UNSPLASH_ACCESS_KEY") else "pexels" if os.environ.get("PEXELS_API_KEY") else "wikimedia"), int(arg(argv, "--count", "3")), int(arg(argv, "--width", "1600"))
    os.makedirs(out, exist_ok=True)
    found = 0
    for c in SOURCES[source](q, count, width, "--landscape" in argv):
        path = os.path.join(out, f"{source}-{re.sub(r'[^A-Za-z0-9_-]', '', c['id'])[:40]}-{abs(hash(c['url'])) % 10000}.{c['ext']}")
        with open(path, "wb") as f:
            f.write(get(c["url"]))
        if c.get("ping"):
            try:
                get(c["ping"], {"Authorization": f"Client-ID {c['key']}"})
            except OSError:
                pass  # the download ping is a courtesy to the API; the file is already saved
        meta = {k: c[k] for k in ("author", "licence", "credit", "link", "alt")}
        with open(path + ".json", "w") as f:
            json.dump(meta, f)
        print(json.dumps({"file": path, **meta, "bytes": os.path.getsize(path)}))
        found += 1
    if not found:
        print(f"no usable results for {q!r} from {source}", file=sys.stderr)
    return 0 if found else 1


def keep(argv):
    src, dest = argv[0], arg(argv, "--as", None)
    if not dest:
        print("keep needs --as <path>", file=sys.stderr)
        return 2
    folder = os.path.dirname(os.path.abspath(src))
    if os.path.dirname(os.path.abspath(dest)) == folder:
        print("--as must be outside the candidates folder", file=sys.stderr)
        return 2
    with open(src + ".json") as f:
        meta = json.load(f)
    if (alt := arg(argv, "--alt", None)):
        meta["alt"] = alt
    dest_dir = os.path.dirname(os.path.abspath(dest))
    os.makedirs(dest_dir, exist_ok=True)
    log = os.path.join(dest_dir, "credits.json")
    entries = []
    if os.path.exists(log):
        with open(log) as f:
            entries = json.load(f)
    entries.append({"file": os.path.basename(dest), **meta})
    with open(log, "w") as f:  # the credit is written before the file moves, so a photo never exists without one
        json.dump(entries, f, indent=2)
    shutil.move(src, dest)
    os.remove(src + ".json")
    for name in os.listdir(folder):  # the other candidates: only files this script wrote (a photo with a sidecar) and their sidecars
        path = os.path.join(folder, name)
        if name.endswith(".json") or not os.path.exists(path + ".json"):
            continue
        os.remove(path)
        os.remove(path + ".json")
    print(json.dumps({"file": dest, **meta}))
    return 0


def arg(argv, name, default):
    i = argv.index(name) + 1 if name in argv else 0
    return argv[i] if 0 < i < len(argv) else default


def main(argv):
    if not argv or argv[0] not in ("search", "keep") or len(argv) < 2:
        print(__doc__)
        return 1
    try:
        return (search if argv[0] == "search" else keep)(argv[1:])
    except urllib.error.HTTPError as e:  # before URLError, which it extends
        print(f"{e.code} from the source: " + ("a key is missing or wrong (UNSPLASH_ACCESS_KEY / PEXELS_API_KEY)" if e.code in (401, 403) else str(e.reason)), file=sys.stderr)
        return 1
    except urllib.error.URLError as e:
        print(f"network error: {e.reason}", file=sys.stderr)
        return 1
    except FileNotFoundError as e:
        print(f"not found: {e.filename}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
