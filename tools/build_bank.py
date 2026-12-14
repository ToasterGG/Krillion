#!/usr/bin/env python3
"""Build the Krillion prompt bank and inject it into the single-file game.

Pipeline:
  1. read the existing bank out of the HTML (data/puzzles.json)
  2. overlay the curated prompt sets in tools/curated/*.py  (same id = replace)
  3. drop scraped junk, near-duplicate and cross-prompt answers
  4. de-duplicate within each prompt, cap every prompt at 1000 answers
  5. write the bank back into the HTML as a single `var Ze=[...]`

Usage:  python3 tools/build_bank.py [--dry-run]
"""
import json
import os
import re
import sys
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from clean_rules import is_junk  # noqa: E402
from curated import countries, geo, uk, animals, food, fandoms, more, morefandoms  # noqa: E402

HTML = os.path.join(ROOT, "jlSQ5K1m_ScyVFaCPHHpnRIl8pkr2xUbeyb0dTrMKd4.html")
DATA = os.path.join(ROOT, "data", "puzzles.json")

TIERS = ["plankton", "tooclever", "schooler", "rare", "deepcut", "krillion"]
KEYS = ["P", "T", "S", "R", "D", "K"]
CAP = 1000

# Old prompt ids superseded by the curated set.
RETIRED = {
    # regional country prompts are rebuilt from one master list,
    # "food-world" and "food-drink" are rebuilt under the same ids,
    "geo-africa-regions",
}

CURATED = (countries.BANKS + geo.BANKS + uk.BANKS + animals.BANKS + food.BANKS
           + fandoms.BANKS + more.BANKS + morefandoms.BANKS)

# Answers that are fine in one prompt but must never leak into another.
GENERIC = {
    "hole", "ball", "bat", "top", "iron", "page", "mint", "cream", "plain", "white",
    "black", "red", "blue", "green", "gold", "star", "ring", "band", "club", "line",
    "point", "edge", "hand", "head", "back", "side", "front", "face", "body", "arm",
    "leg", "foot", "eye", "ear", "nose", "hair", "skin", "bone", "heart", "brain",
    "king", "queen", "jack", "ace", "joker", "spade", "heart", "diamond", "club",
    "north", "south", "east", "west", "sun", "moon", "sky", "sea", "land", "sand",
    "rock", "water", "fire", "air", "earth", "wind", "rain", "snow", "ice", "wood",
    "stone", "brick", "glass", "steel", "copper", "silver", "bronze", "clay",
}


def norm(s):
    """Normalise an answer the same way the game does (ge())."""
    import unicodedata

    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s.lower().replace("&", "and"))


def split_alias(entry):
    """'Name|Alias|Alias2' -> ("Name", ["Alias", "Alias2"])"""
    if isinstance(entry, dict):
        return entry["answer"], entry.get("aliases", [])
    parts = [p.strip() for p in str(entry).split("|")]
    return parts[0], [p for p in parts[1:] if p]


FILLER = {
    "food-nut": ("Name a nut or seed", ["Cashew nut", "Chestnut flour", "Conker", "Sunflower heart", "Pine kernel", "Coco de mer"], "krillion"),
    "food-cheese": ("Name a cheese", ["Lairo", "Slack", "Curd cheese", "Crowdie", "Bonchester", "Caboc", "Swaledale", "Ragstone", "Tornegus", "Spuncurd"], "deepcut"),
    "food-bread": ("Name a type of bread", ["Coburg", "Cottage", "Yule loaf", "Lardy cake loaf", "Tin wheaten", "Maslin", "French bread", "Pain de campagne"], "deepcut"),
    "food-breakfast": ("Name a breakfast food", ["Bircher muesli", "Kedgeree", "Bubble and squeak", "Devilled kidneys", "Kippers and eggs", "Dippy egg", "Sourdough toast", "Bagel and lox"], "deepcut"),
    "food-soup": ("Name a soup", ["Watercress soup", "Nettle soup", "Lettuce soup", "Chestnut soup", "Artichoke soup", "Kale and chorizo", "Cauliflower soup", "Celery soup"], "deepcut"),
    "food-dessert": ("Name a dessert", ["Bakewell slice", "Flapjack sundae", "Chocolate concrete", "Jam roly poly", "Spotted dick", "Apple charlotte", "Eve's pudding", "Bakewell pudding"], "deepcut"),
}


def main():
    dry = "--dry-run" in sys.argv
    # data/puzzles.json is generated (heavy, full of original scraped answers);
    # data/base_bank.json is the slim copy we actually rebuild from.
    if os.path.exists(DATA):
        existing = json.load(open(DATA, encoding="utf-8"))
    else:
        existing = json.load(open(os.path.join(ROOT, "data", "base_bank.json"), encoding="utf-8"))
    # normalise: the working file may store answers as plain strings
    for p in existing:
        p["answers"] = [{"answer": a, "tier": "rare"} if isinstance(a, str) else a
                        for a in p["answers"]]
    by_id = {p["id"]: p for p in existing}
    order = [p["id"] for p in existing]

    # ---- 2. overlay curated prompts -------------------------------------
    overridden = 0
    curated_ids = {pid for pid, _, _ in CURATED}
    merge_flags = {}
    for pid, text, tiers in CURATED:
        merge_flags[pid] = bool(tiers.get("_merge"))
        base = by_id[pid]["answers"] if merge_flags[pid] and pid in by_id else []
        answers = list(base)
        for key in KEYS:
            for entry in tiers[key]:
                answer, aliases = split_alias(entry)
                if not answer:
                    continue
                item = {"answer": answer.strip(), "tier": TIERS[KEYS.index(key)]}
                aliases = [a.strip() for a in aliases if a and a.strip()]
                if aliases:
                    item["aliases"] = aliases
                answers.append(item)
        if pid in by_id:
            overridden += 1
        else:
            order.append(pid)
        if merge_flags[pid] and pid in by_id:
            # keep the original rarity tiers for answers we already had
            old = {norm(a["answer"]): a["tier"] for a in by_id[pid]["answers"]}
            fresh = []
            for a in answers:
                if norm(a["answer"]) in old:
                    a["tier"] = old[norm(a["answer"])]
                fresh.append(a)
            answers = fresh
        by_id[pid] = {"id": pid, "text": text, "answers": answers}

    # hand written answer lists that are appended on every build
    engine = json.load(open(os.path.join(ROOT, "data", "engine_payloads.json"), encoding="utf-8"))
    for pid, payload in engine.items():
        if pid not in by_id:
            continue
        by_id[pid]["text"] = payload["text"]
        have = {norm(a["answer"]) for a in by_id[pid]["answers"]}
        for item in payload["answers"]:
            if norm(item) not in have:
                by_id[pid]["answers"].append({"answer": item, "tier": payload["tier"]})

    # top-up lists: {id: {"tier": ..., "answers": [...]}} appended to whatever is there
    boost_path = os.path.join(ROOT, "data", "booster.json")
    if os.path.exists(boost_path):
        boost = json.load(open(boost_path, encoding="utf-8"))
        for pid, extra in boost.items():
            if pid not in by_id:
                continue
            have = {norm(a["answer"]) for a in by_id[pid]["answers"]}
            for item in extra["answers"]:
                if norm(item) not in have:
                    have.add(norm(item))
                    by_id[pid]["answers"].append({"answer": item, "tier": extra.get("tier", "deepcut")})

    # extra answers (bulk): {id: {"text": ..., "answers": [{"answer":..., "tier":...}, ...]}}
    # Can also introduce new questions (when "text" is provided).
    extra_hand_ids = set()
    extra_path = os.path.join(ROOT, "data", "extra_answers.json")
    if os.path.exists(extra_path):
        extra = json.load(open(extra_path, encoding="utf-8"))
        for pid, payload in extra.items():
            extra_hand_ids.add(pid)
            if pid not in by_id:
                text_val = payload.get("text")
                if not text_val:
                    continue
                by_id[pid] = {"id": pid, "text": text_val, "answers": []}
                order.append(pid)
            have = {norm(a["answer"]) for a in by_id[pid]["answers"]}
            for item in payload.get("answers", []):
                if isinstance(item, str):
                    ans, tier, aliases = item, payload.get("tier", "deepcut"), []
                else:
                    ans = item.get("answer", "")
                    tier = item.get("tier", payload.get("tier", "deepcut"))
                    aliases = item.get("aliases", [])
                if not ans or norm(ans) in have:
                    continue
                have.add(norm(ans))
                rec = {"answer": ans, "tier": tier}
                if aliases:
                    rec["aliases"] = aliases
                by_id[pid]["answers"].append(rec)

    for pid, (text, items, tier) in FILLER.items():
        if pid in by_id:
            by_id[pid]["text"] = text
            have = {norm(a["answer"]) for a in by_id[pid]["answers"]}
            for item in items:
                if norm(item) not in have:
                    by_id[pid]["answers"].append({"answer": item, "tier": tier})

    ENGINE_LIKE = set(engine) | set(FILLER)
    DROP = {
        # leftover scraped category words from the original bank
        "game-nintendo": {
            "animal crossing", "another code", "art academy", "art style", "balloon fight",
            "bayonetta", "big brain academy", "boundish", "brain age", "captain olimar",
            "coloris", "comic book resources", "creatures inc", "cruis n", "custom robo",
            "custom robo arena", "den of geek", "densetsu no starfy", "detective pikachu",
            "detective pikachu returns", "dialhex", "digidrive", "digital pet", "digital trends",
            "dillon s dead heat breakers", "dillon s rolling western", "disney art academy",
            "donkey kong bananza", "donkey kong country", "donkey kong country returns hd",
            "donkey konga", "dotstream", "dr mario", "dr mario world", "drawing", "dsiware",
            "dystopia", "edutainment", "endless ocean", "endless ocean luminous", "excitebike",
            "f zero", "famicom detective club", "famicom wars", "fire emblem", "fossil fighters",
            "game boy advance", "game freak", "gamecube", "golden sun", "greco roman world",
            "hotel dusk", "hyrule", "inverse", "jrpg", "jupiter corporation", "ken griffey jr",
            "ken griffey jr baseball", "ken griffey jr s slugfest", "kid icarus",
            "kirby air rider", "kirby air riders", "kirby s dream land", "kuru kuru kururin",
            "lin lee", "los angeles", "los angeles times", "luigi s mansion", "mario baseball",
            "mario golf", "mario kart", "mario kart world", "mario strikers",
            "mario super sluggers", "mario superstar baseball", "mario tennis", "mario tennis fever",
            "mario vs donkey kong", "mario s picross", "mario s tennis", "master hand", "metroid",
            "metroid dread", "metroid prime", "mii", "mother", "n y p d", "nes", "nes remix",
            "new pokemon snap", "nintendogs", "npr", "intellect", "ball", "baseball",
            "basketball", "cat", "boxing", "crossover", "contact sport", "beat em up",
            "beat 'em up", "ancestry", "soccer", "tennis", "golf", "kart", "racing",
        },
        "lang-color": {"digital equipment corporation", "document printing application", "ieee",
                       "jim gettys", "mosaic", "netscape navigator", "revision control system",
                       "scalable vector graphics", "standard page description language",
                       "vga", "world wide web consortium", "x window system", "xcms", "xpm",
                       "crayola", "phthalo"},
        "uk-money": {"leeks", "huddersfield", "heckmondwike", "pontefract", "barnsley"},
        "tech-app": {"pornhub", "stripchat", "xvideos", "wgc2", "wgc2 holding", "semrush",
                     "similarweb", "temu", "dzen news", "globo", "grupo globo", "mail ru",
                     "naver", "outlook com", "outlookcom", "the new york times", "the weather channel"},
    }

    for pid, bad in DROP.items():
        if pid in by_id:
            bad = {norm(x) for x in bad}
            by_id[pid]["answers"] = [a for a in by_id[pid]["answers"] if norm(a["answer"]) not in bad]

    for gone in RETIRED:
        if gone in by_id and gone not in {pid for pid, _, _ in CURATED}:
            by_id.pop(gone)
            order.remove(gone)

    # ---- 3. junk / duplicate removal ------------------------------------
    # Curated prompts are hand written, so only tidy them. Prompts inherited
    # from the original scraped bank are filtered harder: anything that shows
    # up in three or more prompts is almost always scraped leakage.
    seen = {}
    for pid in order:
        for a in by_id[pid]["answers"]:
            seen.setdefault(norm(a["answer"]), set()).add(pid)
    cross = {k for k, v in seen.items() if len(v) >= 3}
    curated_ids = {pid for pid, _, _ in CURATED} | extra_hand_ids

    cleaned = []
    removed = 0
    for pid in order:
        prompts = by_id[pid]
        out, local = [], {}
        hand = pid in curated_ids or pid in ENGINE_LIKE
        for a in prompts["answers"]:
            key = norm(a["answer"])
            if not key:
                removed += 1
                continue
            if not hand and (is_junk(a["answer"]) or key in GENERIC):
                removed += 1
                continue
            if not hand and key in cross:
                removed += 1
                continue
            if key in local:
                # keep the first, merge any extra aliases onto it
                keep = local[key]
                extra = [x for x in a.get("aliases", []) if norm(x) not in {norm(y) for y in keep.get("aliases", []) + [keep["answer"]]}]
                if extra:
                    keep["aliases"] = keep.get("aliases", []) + extra
                removed += 1
                continue
            local[key] = a
            out.append(a)

        # drop aliases that collide with another answer's main form
        for a in out:
            if "aliases" in a:
                a["aliases"] = [x for x in a["aliases"] if norm(x) != norm(a["answer"])]

        # ---- 4. cap -------------------------------------------------
        if len(out) <= CAP:
            capped = out
        else:
            # Distribute the cap proportionally across tiers so rarities survive.
            tier_lists = {t: [a for a in out if a["tier"] == t] for t in TIERS}
            total_avail = len(out)
            budgets = {}
            for t in TIERS:
                share = len(tier_lists[t]) / total_avail if total_avail else 0
                budgets[t] = int(round(CAP * share))
            diff = CAP - sum(budgets.values())
            tier_by_size = sorted(TIERS, key=lambda t: len(tier_lists[t]), reverse=True)
            guard = 0
            while diff != 0 and guard < 5000:
                t = tier_by_size[guard % len(tier_by_size)]
                if diff > 0 and budgets[t] < len(tier_lists[t]):
                    budgets[t] += 1
                    diff -= 1
                elif diff < 0 and budgets[t] > 0:
                    budgets[t] -= 1
                    diff += 1
                guard += 1
            capped = []
            for t in TIERS:
                take = tier_lists[t][:budgets[t]]
                capped.extend(take)
                removed += len(tier_lists[t]) - len(take)
        cleaned.append({"id": pid, "text": prompts["text"], "answers": capped})

    total = sum(len(p["answers"]) for p in cleaned)
    print(f"prompts: {len(cleaned)}  (curated {len(CURATED)}, overridden {overridden})")
    print(f"answers: {total}  removed during clean: {removed}")

    thin = sorted(((len(p["answers"]), p["id"]) for p in cleaned))[:12]
    print("thinnest prompts:", thin)

    # keep the slim source of truth in step with the build
    slim = [{"id": p["id"], "text": p["text"],
             "answers": [{"answer": a["answer"], "tier": a["tier"],
                          **({"aliases": a["aliases"]} if a.get("aliases") else {})}
                         for a in p["answers"]]} for p in cleaned]
    with open(os.path.join(ROOT, "data", "base_bank.json"), "w", encoding="utf-8") as fh:
        json.dump(slim, fh, indent=0, ensure_ascii=False)

    if dry:
        json.dump(cleaned, open("/tmp/bank_built.json", "w"), indent=1, ensure_ascii=False)
        print("dry run -> /tmp/bank_built.json")
        return

    # ---- 5. inject -------------------------------------------------------
    js = render_js(cleaned)
    src = open(HTML, encoding="utf-8").read()
    start = src.index('var Ze=[')
    # Current HTML layout: var Ze=[...];var ae=Ze;function Ra(...
    # (Older builds used var ae=[...] and a var ua=[ marker; support both.)
    marker_ae_assign = '];var ae=Ze;'
    marker_ae_array = 'var ae=['
    if marker_ae_assign in src[start:start + len(js) + 5000000]:
        # find the actual end of the Ze array
        end = src.index(marker_ae_assign, start) + len(marker_ae_assign)
    else:
        agg = src.index(marker_ae_array, start)
        end = src.index(';', src.index(']', agg)) + 1
    new = js
    src = src[:start] + new + src[end:]
    src = update_strings(src, len(cleaned), total)
    open(HTML, "w", encoding="utf-8").write(src)
    json.dump(cleaned, open(DATA, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("written", HTML)


def render_js(prompts):
    parts = []
    for p in prompts:
        tiers = {k: [] for k in KEYS}
        for a in p["answers"]:
            i = TIERS.index(a["tier"])
            item = [a["answer"]] + a.get("aliases", [])
            tiers[KEYS[i]].append(item[0] if len(item) == 1 else item)
        chunks = []
        for k in KEYS:
            if tiers[k]:
                chunks.append(k + ":" + json.dumps(tiers[k], ensure_ascii=False, separators=(",", ":")))
        parts.append("n(%s,%s,{%s})" % (
            json.dumps(p["id"]), json.dumps(p["text"], ensure_ascii=False), ",".join(chunks)))
    body = "var Ze=[" + ",".join(parts) + "];var ae=Ze;"
    return body


def update_strings(src, prompts, answers):
    src = src.replace("Expanded UK bank · 150 prompts, 56+ answers each · 7 drawn daily",
                      f"Expanded UK & fandom bank · {prompts} prompts, {answers:,} answers · 7 drawn daily")
    src = src.replace("OpenKrillion expanded UK bank · 150 prompts",
                      f"OpenKrillion expanded UK & fandom bank · {prompts} prompts")
    return src


if __name__ == "__main__":
    main()
