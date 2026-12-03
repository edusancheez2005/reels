import json, pathlib
HERE = pathlib.Path(__file__).parent
SUIT = {"id": "suit", "model": "Bizdude.vrm", "at": [0, 0, 0], "tall": 1.75}
STONKS = {"id": "stonks", "model": "StonksReporter.vrm", "at": [0.46, 0, -0.32], "yaw": -0.18, "tall": 1.6, "pose": "relax", "hidden": True}

def actors(pose):
    return [dict(SUIT, pose=pose), dict(STONKS)]

iso = {
    "world": {"w": 12, "d": 7},
    "objects": [
        {"id": "s1", "kind": "server", "at": [-4.6, -1.3], "tone": "ice"},
        {"id": "s2", "kind": "server", "at": [-4.6, 1.5], "tone": "ice"},
        {"id": "lk", "kind": "block", "at": [-2.3, 0.1], "icon": "lock", "tone": "accent"},
        {"id": "key", "kind": "key", "at": [1.0, 0.6], "tone": "warm"},
        {"id": "pub", "kind": "block", "at": [4.3, 0.6], "icon": "eye", "tone": "good"},
    ],
    "links": [
        {"id": "c1", "from": "s1", "to": "lk", "style": "beam", "tone": "accent"},
        {"id": "c2", "from": "s2", "to": "lk", "style": "beam", "tone": "accent"},
        {"id": "fw", "from": "key", "to": "pub", "style": "beam", "tone": "good"},
        {"id": "bk", "from": "pub", "to": "key", "style": "dashed", "tone": "alert"},
    ],
}

scenes = [
    # 1 — hook on a 3D vault (light), number as a tag in the first second
    {"anchor": {"word": 0}, "component": "Vault3D", "theme": "light", "transition": "cut", "moving": True,
     "props": {"plate": "BITCOIN", "actions": ["label:0", "try+label:1"],
               "tags": [{"text": "BTC −11%", "x": 540, "y": 600, "tone": "alert", "size": 110},
                        {"text": "3 DEC 2026", "x": 540, "y": 720, "size": 44, "pill": True}],
               "cam": [{"beat": -1, "pos": [1.0, 1.0, 7.6], "look": [0.1, -0.5, 0], "fov": 38},
                       {"beat": 1, "pos": [0.4, 0.8, 6.6], "look": [0.1, -0.4, 0], "fov": 38, "dur": 50}]},
     "beats": [{"word": 0}, "percent"]},
    # 2 — receipt: Euronews headline
    {"anchor": "after America's", "component": "Shot", "theme": "light", "transition": "whip", "moving": True, "long": True,
     "props": {"src": "euronews_p.png", "url": "www.euronews.com/2026/12/03/bitcoin-plunges-to-two-year-low-after-nsa-warns-ai-discoveries-threaten-cryptography",
               "source": "Euronews · 3 Dec 2026", "chrome": "browser",
               "cam": [{"x": 0.5, "y": 0.4, "zoom": 1.0}, {"x": 0.5, "y": 0.45, "zoom": 1.03}, {"x": 0.5, "y": 0.5, "zoom": 1.06}],
               "marks": [{"beat": 1, "kind": "underline", "x": 70, "y": 435, "w": 900, "h": 105},
                         {"beat": 2, "kind": "underline", "x": 70, "y": 600, "w": 780, "h": 105}]},
     "beats": ["after", "N.", "companies"]},
    # 3 — the codes protecting the internet (a phone: bank, messages, shops all use them)
    {"anchor": "found something", "component": "Phone3D", "theme": "dark", "transition": "zoom", "moving": True,
     "props": {"rotY": 0.6, "spinTo": -0.2, "screenOn": True, "dateText": "Thursday 3 December", "timeText": "12:41",
               "actions": ["spin", "label:0", "label:1"],
               "tags": [{"text": "the codes protecting", "x": 540, "y": 560, "size": 50, "pill": True},
                        {"text": "THE INTERNET", "x": 540, "y": 660, "tone": "accent", "size": 76}],
               "cam": [{"beat": -1, "pos": [0, 0, 11.5], "fov": 30}, {"beat": 1, "pos": [0, 0, 9.6], "fov": 30, "dur": 50}]},
     "beats": ["found", "weakens", "internet."]},
    # 4 — receipt: Big Tech backs it
    {"anchor": "Eight tech giants", "component": "Shot", "theme": "light", "transition": "whip", "moving": True, "long": True,
     "props": {"src": "euronews-bigtech_p.png", "url": "www.euronews.com/2026/12/03/big-tech-backs-us-call-for-post-quantum-cryptography-as-soon-as-possible-amid-ai-driven-cy",
               "source": "Euronews · 3 Dec 2026 · Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle", "chrome": "browser",
               "cam": [{"x": 0.5, "y": 0.4, "zoom": 1.0}, {"x": 0.5, "y": 0.45, "zoom": 1.03}, {"x": 0.5, "y": 0.55, "zoom": 1.06}],
               "marks": [{"beat": 0, "kind": "underline", "x": 70, "y": 110, "w": 1220, "h": 110},
                         {"beat": 2, "kind": "box", "x": 70, "y": 610, "w": 1200, "h": 300}]},
     "beats": ["Eight", "Apple", "backed"]},
    # 5a — post-quantum codes
    {"anchor": "switch to newer", "component": "Quantum3D", "theme": "dark", "transition": "zoom", "moving": True,
     "props": {"lock": True, "ghost0": True, "actions": ["label:0", "beam+label:1"],
               "tags": [{"text": "NEWER CODES", "x": 540, "y": 560, "tone": "accent", "size": 76},
                        {"text": "quantum-safe", "x": 540, "y": 660, "size": 48, "pill": True}],
               "cam": [{"beat": -1, "pos": [4.0, 2.0, 5.3], "look": [0, 1.2, 0], "fov": 38},
                       {"beat": 1, "pos": [3.2, 1.6, 4.2], "look": [0.6, 0.9, 0.2], "fov": 37, "dur": 45}]},
     "beats": ["switch", "quantum"]},
    # 5b — as soon as possible
    {"anchor": "as soon as possible", "component": "Quantum3D", "theme": "dark", "transition": "cut", "moving": True,
     "props": {"lock": True, "ghost0": True, "actions": ["cover+label:0"],
               "tags": [{"text": "AS SOON AS POSSIBLE", "x": 540, "y": 560, "tone": "warm", "size": 52}],
               "cam": [{"beat": -1, "pos": [2.5, 1.15, 2.7], "look": [1.0, 0.62, 0.45], "fov": 36}]},
     "beats": ["soon"]},
    # 6a — why bitcoin?
    {"anchor": "So why bitcoin?", "component": "ParticleShape", "theme": "dark", "transition": "whip", "moving": True,
     "props": {"shape": "circle", "label": "why bitcoin?", "tone": "warm"},
     "beats": ["So", "bitcoin?"]},
    # 6b — the wallet's lock
    {"anchor": "Your wallet", "component": "Vault3D", "theme": "dark", "transition": "whip", "moving": True,
     "props": {"plate": "YOUR WALLET", "actions": ["key", "label:0"],
               "tags": [{"text": "ELLIPTIC CURVES", "x": 540, "y": 680, "tone": "accent", "size": 62}],
               "cam": [{"beat": -1, "pos": [-0.9, 1.1, 9.0], "look": [0, -0.4, 0], "fov": 38},
                       {"beat": 1, "pos": [-0.3, 0.8, 7.6], "look": [0, -0.4, 0], "fov": 38, "dur": 50}]},
     "beats": ["wallet", "elliptic"]},
    # 7a — secret key
    {"anchor": "Your secret key", "component": "Iso3D", "theme": "dark", "transition": "zoom", "moving": True,
     "props": {"$use": "iso", "hidden": ["pub", "s1", "s2", "lk"], "actions": ["label:0+pulse:key", "pulse:key"],
               "labels": [{"text": "secret key: moves your coins", "at": "key", "side": "up", "dy": 190, "tone": "warm"}],
               "cam": [{"beat": -1, "target": [1.0, 0.3, 0.6], "zoom": 125},
                       {"beat": 1, "target": [1.3, 0.3, 0.6], "zoom": 115, "dur": 40}]},
     "beats": ["secret", "coins,"]},
    # 7b — makes a public key
    {"anchor": "makes a public", "component": "Iso3D", "theme": "dark", "transition": "cut", "moving": True,
     "props": {"$use": "iso", "hidden": ["pub", "s1", "s2", "lk"], "actions": ["show:pub+link:fw", "label:0+pulse:pub"],
               "labels": [{"text": "public key: everyone can see", "at": "pub", "side": "up", "dy": 190, "tone": "good"}],
               "cam": [{"beat": -1, "target": [2.0, 0.3, 0.6], "zoom": 100},
                       {"beat": 1, "target": [2.7, 0.3, 0.6], "zoom": 95, "dur": 40}]},
     "beats": ["makes", "everyone"]},
    # 8 — going backwards: meant to be impossible
    {"anchor": "Going backwards", "component": "Iso3D", "theme": "dark", "transition": "cut", "moving": True,
     "props": {"$use": "iso", "hidden": ["s1", "s2", "lk"], "state": {"links": ["fw"]}, "actions": ["link:bk", "label:0+pulse:key"],
               "labels": [{"text": "going back: impossible", "at": "key", "side": "up", "dy": 190, "tone": "alert"}],
               "cam": [{"beat": -1, "target": [2.7, 0.3, 0.6], "zoom": 95},
                       {"beat": 1, "target": [1.6, 0.3, 0.6], "zoom": 110, "dur": 40}]},
     "beats": ["Going", "impossible."]},
    # 9a — Matthew Prince (no cartoon: the suit guy plays the panicking trader later, so a real person gets a name card)
    {"anchor": "Matthew Prince", "component": "Flow", "theme": "light", "transition": "whip", "moving": True,
     "props": {"nodes": [{"id": "cf", "label": "Matthew Prince", "sub": "CEO, Cloudflare", "logo": "cloudflare.svg", "x": 500, "y": 230, "size": 1.3},
                         {"id": "eight", "label": "one of the eight", "sub": "backed the warning", "icon": "8", "x": 500, "y": 720}],
               "edges": [{"from": "cf", "to": "eight", "dashed": True, "flow": True}],
               "order": ["cf", [], "eight"]},
     "beats": ["Matthew", "Cloudflare,", "one"]},
    # 9b — his words
    {"anchor": "said to assume", "component": "Quote", "theme": "dark", "transition": "whip",
     "props": {"source": "Matthew Prince, Cloudflare CEO, on X · via Euronews, 3 Dec 2026",
               "text": "Assume “anything that uses RSA or Elliptic Curve cryptography” is affected",
               "mark": "Elliptic Curve cryptography", "note": "Quoted words as reported"},
     "beats": ["said", "anything", "math"]},
    # 10 — nothing disclosed, no attack shown
    {"anchor": "But nobody", "component": "Vault3D", "theme": "dark", "transition": "zoom", "moving": True,
     "props": {"plate": "BITCOIN", "actions": ["label:0", "scan", "label:1"],
               "tags": [{"text": "found: not public", "x": 540, "y": 560, "size": 46, "pill": True},
                        {"text": "attack shown? NO", "x": 540, "y": 660, "tone": "good", "size": 54}],
               "cam": [{"beat": -1, "pos": [0.9, 1.2, 9.6], "look": [0.3, -0.4, 0], "fov": 38},
                       {"beat": 2, "pos": [0.6, 1.0, 8.6], "look": [0.2, -0.4, 0], "fov": 38, "dur": 40}]},
     "beats": ["nobody", "found", "attack,"]},
    # 11 — the agencies' exact words
    {"anchor": "and the government", "component": "Quote", "theme": "light", "transition": "whip",
     "props": {"source": "Joint statement · NSA, CISA, White House cyber office · 2 Dec 2026 (via CSO Online, Euronews)",
               "text": "Not \u201can immediate and widespread threat\u201d",
               "mark": "immediate and widespread", "note": "Quoted words as reported"},
     "beats": ["government", "immediate,", "threat."]},
    # 12 — traders sold anyway
    {"anchor": "Traders sold anyway", "component": "Actor3D", "theme": "dark", "transition": "whip", "moving": True,
     "props": {"set": "desk", "mood": "doom", "actors": actors("type"),
               "screens": {"sell": {"head": "BITCOIN", "big": "SELL", "tone": "alert", "sub": "down 11% today", "chart": "down"}},
               "screen": "sell", "actions": ["suit:panic"],
               "cam": [{"beat": -1, "pos": [0.3, 1.52, 2.35], "look": [0, 1.5, 0], "fov": 30}]},
     "beats": ["Traders"]},
    # 13 — $1B of borrowed bets forced shut
    {"anchor": "Over a billion", "component": "BigNumber", "theme": "dark", "transition": "zoom", "moving": True, "long": True,
     "props": {"value": 1, "prefix": "$", "suffix": "B+", "decimals": 0, "tone": "alert",
               "label": "borrowed bets on rising prices, forced shut in 4 hours", "chip": "CoinGlass data · via Euronews"},
     "beats": ["Over", "billion", "forced"]},
    # 14 — the trap
    {"anchor": "The trap", "component": "Actor3D", "theme": "light", "transition": "whip", "moving": True,
     "props": {"set": "studio", "mood": "pink", "backdrop": "wall", "actors": actors("scroll"),
               "actions": ["suit:scroll+label:0", "suit:facepalm"],
               "tags": [{"text": "selling on a headline", "x": 540, "y": 560, "size": 46, "pill": True}],
               "cam": [{"beat": -1, "pos": [0.6, 1.0, 5.6], "look": [0, 0.75, 0], "fov": 28},
                       {"beat": 1, "pos": [0.5, 0.95, 4.9], "look": [0, 0.75, 0], "fov": 28, "dur": 35}]},
     "beats": ["trap", "headline."]},
    # 15 — what the warning actually asked
    {"anchor": "The warning asked", "component": "Shot", "theme": "light", "transition": "whip", "moving": True,
     "props": {"src": "cso_p.png", "url": "www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html",
               "source": "CSO Online · 3 Dec 2026", "chrome": "browser",
               "cam": [{"x": 0.5, "y": 0.4, "zoom": 1.0}, {"x": 0.5, "y": 0.45, "zoom": 1.05}],
               "marks": [{"beat": 1, "kind": "box", "x": 70, "y": 80, "w": 1480, "h": 620}]},
     "beats": ["warning", "upgrade"]},
    # 15b — never named bitcoin
    {"anchor": "and it never", "component": "Title", "theme": "dark", "transition": "zoom",
     "props": {"lines": ["it never named", "bitcoin"], "accent": ["bitcoin"], "size": 104},
     "beats": ["never", "bitcoin."]},
    # 16a — the scary headline lands
    {"anchor": "Before you act", "component": "Phone", "theme": "dark", "transition": "whip", "moving": True,
     "props": {"time": "12:41", "date": "Thursday 3 December",
               "notifs": [{"app": "News", "title": "BREAKING", "body": "Encryption at risk?", "icon": "📰"},
                          {"app": "Wallet", "title": "BTC −11%", "body": "Price alert", "icon": "🔔"}]},
     "beats": ["Before", "scary"]},
    # 16b — the step, held
    {"anchor": "ask:", "component": "Checklist", "theme": "light", "transition": "whip",
     "props": {"title": "Scary crypto news? Ask:",
               "rows": [{"left": "What was found?", "badge": "NOT PUBLIC", "tone": "alert"},
                        {"left": "Attack shown working?", "badge": "NOT YET", "tone": "alert"}]},
     "beats": ["ask:", "anyone", "attack", "working?", {"word": 180, "at": "end", "plus": 0.9}]},
]

sb = {
    "slug": "2026-12-03-the-warning", "format": "documentary", "topic_source": "breaking",
    "theme": "dark", "tail": 1.6, "captionStyle": "kinetic",
    "defs": {"iso": iso},
    "emphasis": ["eleven percent", "N. S. A.,", "A. I. companies", "weakens", "Eight tech giants,", "quantum computers,",
                 "as soon as possible.", "elliptic curves.", "secret key,", "public key", "impossible.", "Cloudflare,",
                 "nobody", "no immediate, widespread threat.", "billion dollars", "four hours.", "selling on a headline.",
                 "never named bitcoin.", "shown the attack working?"],
    "scenes": scenes,
}
(HERE / "storyboard.json").write_text(json.dumps(sb, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
