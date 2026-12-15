"""Builds the portfolio: an interactive map of domains and projects.

Run: python build/build.py   (writes to site/)
"""
import hashlib
import os
from diagrams import ALL

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "site")
os.makedirs(OUT, exist_ok=True)

GH = "https://github.com/Th3Un1qu3M4n"
GH_WORK = "https://github.com/mahmed-tekrowe"
LI = "https://www.linkedin.com/in/th3un1qu3m4n/"

DOMAINS = [
    ("security", "Security"),
    ("ai", "AI"),
    ("infra", "Cloud and on-prem"),
    ("web", "Web"),
    ("mobile", "Mobile"),
    ("blockchain", "Blockchain"),
    ("nocode", "No-code"),
    ("games", "Games"),
]

# group: tekrowe | oss | earlier
PROJECTS = [
    dict(key="investigation", group="tekrowe", title="Aviation incident investigations",
         full="Case management for aviation incident investigations",
         domains=["security", "infra", "web"],
         setting="A government aviation body needed to record incidents, collect evidence and agree on reports, on a network with no internet access.",
         built=["Case registration with reference data that admins manage themselves",
                "Resumable uploads (TUS) for very large evidence files, processed by a multi-process worker pool",
                "OnlyOffice reports with multi-stage approvals, NIST SP 800-53 audit controls and a repeatable Docker install inside the air gap"],
         stack=["NestJS", "React", "PostgreSQL", "Docker", "TUS", "OnlyOffice"]),
    dict(key="estimation", group="tekrowe", title="On-prem AI for RFQ estimates",
         full="On-premises AI that turns RFQ documents into estimates",
         domains=["ai", "security", "infra", "web"],
         setting="Estimators were reading hundreds of documents per bid, and the documents were too sensitive for an outside AI service.",
         built=["Ingestion of RFQ emails and attachments, matched to the right project",
                "Extraction of technical, commercial and estimation data across PDFs, spreadsheets and drawings",
                "A local LLM served with vLLM behind FastAPI, with Active Directory sign-in"],
         stack=["NestJS", "React", "PostgreSQL", "FastAPI", "vLLM", "Active Directory"]),
    dict(key="automotive", group="tekrowe", title="Car sales microservices",
         full="Microservices for an online car sales platform",
         domains=["web", "infra"],
         setting="An online car marketplace needed to take a sale from listing to signed contract and payment.",
         built=["10–12 NestJS services behind a GraphQL gateway, exchanging events over RabbitMQ",
                "Permission-based access for buyers, dealers and staff",
                "Authorize.net, DocuSign, Twilio, FCM and VinAudit integrations, on Azure and on-premises"],
         stack=["NestJS", "Next.js", "GraphQL", "RabbitMQ", "Azure", "Docker"]),
    dict(key="ridehailing", group="tekrowe", title="Real-time ride-hailing",
         full="Real-time ride-hailing platform",
         domains=["mobile", "web", "infra"],
         setting="Riders, drivers and dispatchers needed to see the same trip at the same moment.",
         built=["React Native rider and driver apps with live tracking, plus a real-time React admin portal",
                "Driver matching with PostgreSQL and PostGIS",
                "Stripe payments with cards and wallets, in production on AWS"],
         stack=["React Native", "NestJS", "PostGIS", "Stripe", "Pusher", "AWS"]),
    dict(key="voice", group="tekrowe", title="Voice AI agents",
         full="Voice AI agents that answer from live business data",
         domains=["ai", "web", "infra"],
         setting="Businesses wanted voice agents that answer from their own, constantly changing data.",
         built=["Scalable voice agents on LiveKit",
                "A drop-in LiveKit widget that adds voice and video to other apps",
                "Retrieval over live database data with Qdrant"],
         stack=["LiveKit", "NestJS", "React", "Qdrant", "Redis", "AWS"]),
    dict(key="petsafety", group="tekrowe", title="Pet safety with on-device AI",
         full="Pet safety app with on-device AI and GPS tracking",
         domains=["mobile", "ai"],
         setting="A pet safety app needed to notice trouble even when the app is closed.",
         built=["Background distress-sound detection with TensorFlow Lite in a native module",
                "GPS collar integration from vendor choice to device protocol, with live tracking and geofences",
                "Photo-based pet verification, and nearby search and chat with PostGIS"],
         stack=["React Native", "TensorFlow Lite", "NestJS", "PostGIS", "AWS"]),
    dict(key="saas", group="oss", title="Multi-tenant SaaS backend",
         full="saas-support-backend",
         domains=["security", "web"],
         setting="A multi-tenant NestJS API where each organisation connects its own voice AI account.",
         built=["Clerk authentication on every route, with organisation roles resolved on the server",
                "Customer API keys encrypted with AES-256-GCM before they're stored, and never sent back",
                "Structured logs that never record tokens or keys"],
         stack=["NestJS", "TypeScript", "MongoDB", "Clerk"],
         link=f"{GH}/saas-support-backend"),
    dict(key="voicews", group="oss", title="Self-hosted voice loop",
         full="voice-chat-websockets",
         domains=["ai", "web"],
         setting="Speech-to-text and spoken replies without paid speech APIs.",
         built=["Microphone audio streamed over WebSockets from an AudioWorklet",
                "Whisper for transcription and Piper for speech, run in worker threads",
                "Room-based connections and Docker setup"],
         stack=["FastAPI", "Whisper", "Piper", "React", "Docker"],
         link=f"{GH}/voice-chat-websockets"),
    dict(key="cadence", group="oss", title="Cadence: git activity reports",
         full="cadence",
         domains=["ai"],
         setting="AI reports on a team's git activity. Self-hosted and runs on Gemini's free tier.",
         built=[], stack=["JavaScript", "Gemini"], link=f"{GH_WORK}/cadence"),
    dict(key="rental", group="earlier", title="Luxury rental app", year="2023",
         full="Luxury rental app and admin panel",
         domains=["mobile", "web"],
         setting="iOS and Android app for a luxury smart-home rental service: butler chat, member benefits and live expense tracking, with an admin panel.",
         built=[], stack=["React Native", "Node.js", "Stripe", "AWS"]),
    dict(key="nftvideo", group="earlier", title="Video NFT minting", year="2023",
         full="Video NFT minting platform",
         domains=["blockchain", "infra"],
         setting="Turned images into video NFTs with sound using FFmpeg, stored permanently on Arweave and minted with Solidity contracts.",
         built=[], stack=["MERN", "Solidity", "Arweave", "FFmpeg", "EC2", "Nginx"]),
    dict(key="nftbooks", group="earlier", title="NFT book marketplace", year="2022",
         full="NFT book marketplace, Authornate",
         domains=["blockchain", "mobile"],
         setting="Backend and mobile features: real-time chat, encrypted NFT minting, and wallet creation and recovery.",
         built=[], stack=["NestJS", "MongoDB", "Redis", "React Native", "IPFS"]),
    dict(key="sites", group="earlier", title="Client sites and stores", year="2019–22",
         full="Freelance websites, stores and web apps",
         domains=["nocode", "web", "infra"],
         setting="Sites and stores for international clients in WordPress, WooCommerce, Elementor and Divi, plus React and Laravel apps and the servers, DNS and SSL behind them.",
         built=[], stack=["WordPress", "WooCommerce", "React", "Laravel", "Nginx"]),
    dict(key="homelab", group="earlier", title="Home lab and automation",
         full="Proxmox home lab and home automation",
         domains=["infra"],
         setting="A Proxmox server running Home Assistant, camera monitoring and Ubuntu services, with ESP8266 home automation.",
         built=[], stack=["Proxmox", "Home Assistant", "ESP8266", "Ubuntu"]),
    dict(key="bugcrowd", group="earlier", title="Independent bug bounty hunting", year="2015–16",
         full="Independent bug bounty hunting on Bugcrowd",
         domains=["security"],
         setting="I learned to break systems before I learned to build them. Independent bug bounty hunting in Bugcrowd's public programs taught me to think like an attacker, and I've designed with that in mind ever since.",
         built=[], stack=["Web security", "Bug bounties"]),
    dict(key="unity", group="earlier", title="Unity games",
         full="Games in Unity",
         domains=["games"],
         setting="Personal Unity projects as a kid, which is where I first learned to build things.",
         built=[], stack=["Unity", "C#"]),
]

# Two more earlier projects, placed by key order below.
PROJECTS.insert([p["key"] for p in PROJECTS].index("nftvideo"), dict(
    key="hourself", group="earlier", title="Hourself activity tracker",
    full="Hourself: cross-platform activity tracking app",
    domains=["mobile"],
    setting="A cross-platform app for planning and tracking daily activities, with email and social sign-in.",
    built=[], stack=["React Native", "Firebase", "OAuth"]))
PROJECTS.insert([p["key"] for p in PROJECTS].index("sites"), dict(
    key="soldeploy", group="earlier", title="Solidity contract deployer", year="2022",
    full="Solidity smart contract compiler and deployer",
    domains=["blockchain"],
    setting="A Python tool that compiles any Solidity contract and deploys it to Ganache or another Ethereum chain, plus a client for an escrow contract I wrote.",
    built=[], stack=["Python", "Web3.py", "Solidity", "Ganache"],
    link=f"{GH}/smart-contract-deployer-python"))

TEASERS = {
    "investigation": "Air-gapped, NIST SP 800-53 controls",
    "estimation": "Local LLM, documents stay on site",
    "automotive": "10–12 services, payments, e-signing",
    "ridehailing": "Live tracking, Stripe, PostGIS",
    "voice": "LiveKit voice, retrieval with Qdrant",
    "petsafety": "TensorFlow Lite, GPS collars",
    "saas": "Customer secrets encrypted at rest",
    "voicews": "Whisper and Piper over WebSockets",
    "cadence": "AI reports on a team's git activity",
    "rental": "iOS, Android and admin panel",
    "hourself": "Activity tracking for iOS and Android",
    "nftvideo": "FFmpeg, Arweave, Solidity",
    "nftbooks": "Encrypted books on IPFS, minted as NFTs",
    "soldeploy": "Python tool for Ethereum contracts",
    "sites": "From WordPress stores to React apps",
    "homelab": "Proxmox and Home Assistant",
    "bugcrowd": "Bugcrowd public programs",
    "unity": "Where it all started",
}

IMAGES = {
    "rental": [("img/rental.jpg", "Screens from the luxury rental app: member benefits, service requests and sign-in")],
    "hourself": [("img/hourself.jpg", "Screens from Hourself: sign-in, daily dashboard, activities and calendar")],
    "soldeploy": [("img/soldeploy.jpg", "The deployer compiling and deploying an escrow contract, with blocks in Ganache")],
    "sites": [("img/courier.jpg", "Landing page built for a courier company in Dubai, with a map for pickup and delivery")],
    "homelab": [("img/homelab.jpg", "Proxmox dashboard of the home lab server running Home Assistant")],
}


def kinds(p):
    k = []
    if p["key"] in ALL:
        k.append("Diagram")
    if p["key"] in IMAGES:
        k.append("Screenshots")
    if p.get("link"):
        k.append("Code")
    return k or ["Details"]

GROUPS = [("tekrowe", "Built at Tekrowe"), ("oss", "Open source"), ("earlier", "Earlier and personal")]

PATH = [
    ("2015", "Independent bug bounty hunting on Bugcrowd"),
    ("2019", "Freelance web developer"),
    ("2022", "Intern at Ideofuzion, then backend developer at Authornate; lead at Google Developer Student Club"),
    ("2023", "BS Computer Science, COMSATS; joined Tekrowe as Full Stack AI Engineer"),
    ("Now", "Designing client systems at Tekrowe; quarterly recognition award; mentor and tech talks"),
]

CERTS = [
    ("AWS Certified AI Practitioner", "Amazon Web Services", "2025", "https://www.credly.com/badges/d6c02c1e-f8cf-40a7-99b2-1142b3179965/public_url"),
    ("OpenShift Developer I: Containers with Podman", "Red Hat", "2025", "https://www.credly.com/badges/2a891071-fc25-4707-8ff5-5bad0b9f1eae"),
    ("Introduction to Cybersecurity", "Cisco", "2025", "https://www.credly.com/badges/e6acc33c-e3e0-49a7-9f0a-c27aac26e986"),
    ("Foundations of Project Management", "Google", "2022", "https://coursera.org/share/409dbb3793503c3bd733af94b0e0189d"),
    ("Create and Manage Cloud Resources", "Google Cloud", "2021", "https://www.qwiklabs.com/public_profiles/e5f17ab7-5fc7-4ff5-883d-8c3c1c68aa62/badges/1606633"),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


DNAME = dict(DOMAINS)


def domain_buttons():
    out = []
    for k, name in DOMAINS:
        n = sum(1 for p in PROJECTS if k in p["domains"])
        out.append(f'<li><button class="dom" type="button" data-d="{k}" aria-pressed="false">'
                   f'<span class="dot" aria-hidden="true"></span><span class="dn">{esc(name)}</span>'
                   f'<span class="cnt" aria-label="{n} project{"s" if n != 1 else ""}">{n}</span></button></li>')
    return "\n".join(out)


def project_buttons():
    out = []
    for g, gname in GROUPS:
        items = []
        for p in PROJECTS:
            if p["group"] != g:
                continue
            tags = " ".join(p["domains"])
            pills = "".join(f'<span class="kind">{esc(x)}</span>' for x in kinds(p))
            items.append(f'<li><button class="proj" type="button" data-p="{p["key"]}" data-d="{tags}" '
                         f'aria-haspopup="dialog" aria-controls="dlg-{p["key"]}">'
                         f'<span class="ptxt"><span class="pt">{esc(p["title"])}</span>'
                         f'<span class="ps">{esc(TEASERS[p["key"]])}{(", " + esc(p["year"])) if p.get("year") else ""}</span></span>'
                         f'<span class="open"><span class="kinds">{pills}</span>'
                         f'<svg class="chev" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
                         f'</button></li>')
        out.append(f'<div class="pgroup"><h3>{esc(gname)}</h3><ul>{"".join(items)}</ul></div>')
    return "\n".join(out)


def dialogs():
    out = []
    for p in PROJECTS:
        k = p["key"]
        fig = ""
        if k in ALL:
            d = ALL[k]()
            fig = (f'<div class="dfig">{d.svg(k, "diagram diagram-wide")}'
                   f'{d.transposed().svg(k + "-v", "diagram diagram-tall")}</div>')
        gname = dict(GROUPS)[p["group"]]
        note = " Client not named under NDA." if p["group"] == "tekrowe" else ""
        year = (", " + p["year"]) if p.get("year") else ""
        shots = ""
        if p["key"] in IMAGES:
            shots = "".join(f'<figure class="shot"><div class="shot-frame"><img src="{src}" alt="{esc(alt)}" loading="lazy" decoding="async"></div><figcaption>{esc(alt)}</figcaption></figure>' for src, alt in IMAGES[p["key"]])
        built = ""
        if p["built"]:
            built = "<h3>What I built</h3><ul class=\"built\">" + "".join(f"<li>{esc(b)}</li>" for b in p["built"]) + "</ul>"
        tags = "".join(f'<li>{esc(DNAME[d])}</li>' for d in p["domains"])
        stack = "".join(f"<li>{esc(s)}</li>" for s in p["stack"])
        link = f'<p class="repo"><a href="{p["link"]}">View the code on GitHub</a></p>' if p.get("link") else ""
        out.append(f"""<dialog class="panel" id="dlg-{k}" aria-labelledby="dlg-{k}-h">
  <div class="panel-inner">
    <div class="panel-top">
      <p class="pmeta">{esc(gname)}{esc(year)}.{note}</p>
      <button class="close" type="button" data-close>Close</button>
    </div>
    <h2 id="dlg-{k}-h">{esc(p['full'])}</h2>
    <ul class="tags" aria-label="Domains">{tags}</ul>
    <p class="setting">{esc(p['setting'])}</p>
    {fig}
    {shots}
    {built}
    <h3>Stack</h3>
    <ul class="stack">{stack}</ul>
    {link}
  </div>
</dialog>""")
    return "\n".join(out)


def page():
    path = "\n".join(f'<li><span class="py">{esc(y)}</span><span class="pd">{esc(t)}</span></li>' for y, t in PATH)
    certs = "\n".join(f'<li><span class="cn">{esc(n)}</span><span class="ci">{esc(i)}, {esc(y)}</span><a href="{u}">Verify credential<span class="sr"> for {esc(n)}</span></a></li>' for n, i, y, u in CERTS)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Muhammad Ahmed, Cross-Domain Systems Architect</title>
<meta name="description" content="Muhammad Ahmed, Cross-Domain Systems Architect in Islamabad. An interactive map of systems built across security, AI, cloud and on-prem infrastructure, web, mobile, blockchain, no-code and games.">
<meta property="og:title" content="Muhammad Ahmed, Cross-Domain Systems Architect">
<meta property="og:description" content="Eight domains, eighteen projects, one map. Pick a domain to see what I've built with it.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://th3un1qu3m4n.github.io/">
<meta name="theme-color" content="#0F1626">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600&family=Unbounded:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v={VER_CSS}">
</head>
<body>
<a class="skip" href="#map">Skip to the map</a>
<header class="top">
  <a class="brand" href="#">Muhammad Ahmed <span>Cross-Domain Systems Architect</span></a>
  <nav aria-label="Links"><a href="resume.html">Resume</a><a href="{LI}">LinkedIn</a><a href="{GH}">GitHub</a><a href="#contact" class="btn-sm">Contact</a></nav>
</header>

<main>
<section class="hero">
  <h1>I design and build whole systems, whatever the domain.</h1>
  <p class="lede">Pick a domain on the left to see what I've built with it. Click any project to open its diagram, screenshots or code.</p>
</section>

<section class="map" id="map" aria-label="Map of domains and projects">
  <svg class="links" aria-hidden="true"></svg>
  <div class="col cdom">
    <h2>Domains</h2>
    <ul class="doms">
{domain_buttons()}
    </ul>
    <button class="reset" type="button" hidden>Show all projects</button>
  </div>
  <div class="col cproj">
    <div class="phead"><h2>Projects</h2><p class="hint">Click a project to open it</p></div>
{project_buttons()}
  </div>
</section>
<p class="note">Client projects were built at Tekrowe and are under NDA, so they're shown as system diagrams rather than screenshots.</p>

<section class="band" aria-labelledby="rec-h">
  <h2 id="rec-h">Recommended by</h2>
  <ul class="people">
    <li><a href="https://www.linkedin.com/in/osama-mahmood/">Osama Mahmood</a><span>Senior Security and Threat Response Engineer, Catawiki, Amsterdam. Formerly Cyber Security Lead, Tabby. OSCP+.</span></li>
    <li><a href="https://www.linkedin.com/in/arslanabid94/">Arslan Abid</a><span>System Analyst, Ministry of Federal Education and Professional Training. ISO 27001 Lead Auditor, CEH, CHFI, CySA+.</span></li>
  </ul>
  <p class="sub">Security professionals who mentored me and recommend my work on LinkedIn.</p>
</section>

<section class="band" aria-labelledby="path-h">
  <h2 id="path-h">Path</h2>
  <ol class="path">
{path}
  </ol>
</section>

<section class="band" aria-labelledby="cert-h">
  <h2 id="cert-h">Certifications</h2>
  <ul class="certs">
{certs}
  </ul>
</section>

<section class="contact" id="contact" aria-labelledby="contact-h">
  <h2 id="contact-h">Have a system to design?</h2>
  <p>I'm open to remote roles. The quickest way to reach me is LinkedIn.</p>
  <p class="cta"><a class="btn" href="{LI}">Message me on LinkedIn</a><a class="btn ghost" href="resume.html">View resume</a><a class="btn ghost" href="resume.pdf" download="Muhammad-Ahmed-Resume.pdf">Download PDF resume</a></p>
</section>
</main>

<footer class="foot"><p>© 2026 Muhammad Ahmed. Plain HTML, CSS and a little JavaScript, published with GitHub Actions.</p></footer>

{dialogs()}

<script src="map.js?v={VER_JS}" defer></script>
</body>
</html>
"""


CSS = r"""
:root {
  --bg: #0F1626;
  --panel: #18223A;
  --panel-2: #1E2A46;
  --line: #2C3A56;
  --text: #E6E9F0;
  --muted: #8B96AD;
  --signal: #F2B84B;
  --display: "Unbounded", "Onest", system-ui, sans-serif;
  --body: "Onest", system-ui, -apple-system, "Segoe UI", sans-serif;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--bg); color: var(--text); font-family: var(--body); font-size: 1.0625rem; line-height: 1.55; }
a { color: inherit; }
:focus-visible { outline: 2px solid var(--signal); outline-offset: 3px; border-radius: 4px; }
.skip { position: absolute; left: -999px; top: 0.5rem; background: var(--signal); color: var(--bg); padding: 0.4rem 0.8rem; z-index: 10; }
.skip:focus { left: 0.5rem; }
button { font: inherit; color: inherit; }

.top, main, .foot { width: min(72rem, 100% - 2.5rem); margin-inline: auto; }
.top { display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap; padding: 1.5rem 0; }
.brand { text-decoration: none; font-weight: 600; }
.brand span { color: var(--muted); font-weight: 400; margin-left: 0.5rem; }
.top nav { display: flex; align-items: center; gap: 1.25rem; font-size: 0.9375rem; }
.top nav a { text-decoration: none; color: var(--muted); }
.top nav a:hover { color: var(--text); }
.top nav .btn-sm { color: var(--bg); background: var(--signal); padding: 0.35rem 0.9rem; border-radius: 999px; font-weight: 600; }
.top nav .btn-sm:hover { color: var(--bg); filter: brightness(1.08); }

.hero { padding: clamp(2.5rem, 7vw, 5rem) 0 2rem; max-width: 46rem; }
h1 { font-family: var(--display); font-weight: 700; font-size: clamp(1.9rem, 1.1rem + 3.4vw, 3.4rem); line-height: 1.08; letter-spacing: -0.02em; margin: 0 0 1rem; text-wrap: balance; }
.lede { color: var(--muted); font-size: 1.125rem; margin: 0; max-width: 34rem; }

/* Map */
.map { position: relative; display: grid; grid-template-columns: 15rem 1fr 25rem; gap: 0; padding: 1.75rem; background: var(--panel); border: 1px solid var(--line); border-radius: 14px; }
.map .links { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; }
.col { position: relative; z-index: 1; }
.cdom { grid-column: 1; display: flex; flex-direction: column; }
.cdom .doms { flex: 1; display: flex; flex-direction: column; justify-content: space-around; max-height: 46rem; }
.doms li + li { margin-top: 0.4rem; }
.cproj { grid-column: 3; }
.col h2, .pgroup h3 { font-size: 0.8125rem; font-weight: 500; color: var(--muted); margin: 0 0 0.6rem; letter-spacing: 0.01em; }
.pgroup + .pgroup { margin-top: 1.1rem; }
.map ul { list-style: none; margin: 0; padding: 0; }
.pgroup li + li { margin-top: 0.4rem; }

.dom, .proj { width: 100%; display: flex; align-items: center; gap: 0.6rem; text-align: left; cursor: pointer; background: var(--panel-2); border: 1px solid var(--line); border-radius: 9px; transition: opacity 0.2s, border-color 0.2s, background 0.2s; }
.dom { padding: 0.6rem 0.8rem; font-weight: 600; }
.proj { padding: 0.55rem 0.6rem 0.55rem 0.8rem; justify-content: space-between; gap: 0.75rem; }
.ptxt { display: flex; flex-direction: column; min-width: 0; }
.pt { font-size: 0.9375rem; font-weight: 500; line-height: 1.3; }
.ps { color: var(--muted); font-size: 0.8125rem; line-height: 1.35; }
.open { display: flex; align-items: center; gap: 0.35rem; flex: none; color: var(--muted); }
.kinds { display: flex; flex-direction: column; align-items: flex-end; gap: 0.2rem; }
.kind { font-size: 0.6875rem; line-height: 1; padding: 0.22rem 0.45rem; border: 1px solid var(--line); border-radius: 999px; color: var(--muted); white-space: nowrap; }
.chev { width: 1rem; height: 1rem; transition: transform 0.15s; }
.proj:hover .chev, .proj:focus-visible .chev { transform: translateX(2px); color: var(--signal); }
.proj:hover .kind, .proj.on .kind { border-color: rgba(242, 184, 75, 0.5); color: var(--signal); }
.phead { display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; }
.hint { margin: 0 0 0.6rem; font-size: 0.8125rem; color: var(--signal); }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.dom .dot { width: 0.55rem; height: 0.55rem; border-radius: 50%; background: var(--muted); flex: none; transition: background 0.2s, box-shadow 0.2s; }
.dom .dn { flex: 1; }
.dom .cnt { color: var(--muted); font-size: 0.8125rem; font-weight: 500; font-variant-numeric: tabular-nums; }
.dom:hover, .proj:hover { border-color: #46557A; }
.dom.on { border-color: var(--signal); }
.dom.on .dot { background: var(--signal); box-shadow: 0 0 0 4px rgba(242, 184, 75, 0.18); }
.proj.on { border-color: var(--signal); background: #26304D; }
.map.filtering .proj:not(.on), .map.filtering .dom:not(.on) { opacity: 0.38; }
.reset { margin-top: 0.9rem; background: none; border: 0; color: var(--signal); cursor: pointer; padding: 0; font-size: 0.9375rem; }

.lk { fill: none; stroke: var(--line); stroke-width: 1.2; transition: stroke 0.2s, opacity 0.2s; }
.lk.on { stroke: var(--signal); stroke-width: 1.6; }
.map.filtering .lk:not(.on) { opacity: 0.25; }
.map.drawing .lk { stroke-dasharray: var(--len); stroke-dashoffset: var(--len); animation: draw 0.9s ease-out forwards; animation-delay: var(--delay); }
@keyframes draw { to { stroke-dashoffset: 0; } }

.note { color: var(--muted); font-size: 0.9375rem; margin: 0.9rem 0 0; }

/* Lower sections */
.band { margin-top: 5rem; }
.band h2, .contact h2 { font-family: var(--display); font-weight: 500; font-size: 1.375rem; letter-spacing: -0.01em; margin: 0 0 1.25rem; }
.people { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
.people li { padding: 1.1rem 1.2rem; background: var(--panel); border: 1px solid var(--line); border-radius: 12px; }
.people a { display: block; font-weight: 600; text-decoration-color: var(--signal); text-underline-offset: 0.2em; margin-bottom: 0.3rem; }
.people span { color: var(--muted); font-size: 0.9375rem; }
.sub { color: var(--muted); font-size: 0.9375rem; margin: 0.8rem 0 0; }

.path { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(5, 1fr); gap: 0; border-top: 1px solid var(--line); }
.path li { padding: 1rem 1rem 0 0; position: relative; }
.path li::before { content: ""; position: absolute; top: -5px; left: 0; width: 9px; height: 9px; border-radius: 50%; background: var(--bg); border: 2px solid var(--signal); }
.path li:last-child::before { background: var(--signal); }
.py { display: block; font-family: var(--display); font-weight: 500; font-size: 1.0625rem; margin-bottom: 0.25rem; }
.pd { color: var(--muted); font-size: 0.9375rem; line-height: 1.45; display: block; }

.certs { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(14rem, 1fr)); gap: 0.75rem; }
.certs li { display: flex; flex-direction: column; padding: 1rem 1.1rem; background: var(--panel); border: 1px solid var(--line); border-radius: 12px; }
.cn { font-weight: 600; line-height: 1.35; }
.ci { color: var(--muted); font-size: 0.875rem; margin: 0.2rem 0 0.75rem; }
.certs a { margin-top: auto; color: var(--signal); font-size: 0.875rem; font-weight: 600; text-underline-offset: 0.2em; }

.contact { margin-top: 5rem; padding: clamp(1.75rem, 5vw, 3rem); background: var(--panel); border: 1px solid var(--line); border-radius: 14px; }
.contact p { color: var(--muted); margin: 0 0 1.5rem; }
.contact .cta { display: flex; flex-wrap: wrap; gap: 0.75rem; margin: 0; }
.btn { display: inline-block; padding: 0.75rem 1.25rem; border-radius: 999px; background: var(--signal); color: var(--bg); font-weight: 600; text-decoration: none; }
.btn:hover { filter: brightness(1.08); }
.btn.ghost { background: none; color: var(--text); border: 1px solid var(--line); }
.btn.ghost:hover { border-color: #46557A; filter: none; }
.foot { padding: 3rem 0; color: var(--muted); font-size: 0.875rem; }

/* Project panel */
.panel { width: min(52rem, 100% - 2rem); max-height: min(90vh, 60rem); padding: 0; border: 1px solid var(--line); border-radius: 14px; background: var(--panel); color: var(--text); }
.panel::backdrop { background: rgba(8, 12, 22, 0.72); }
.panel[open] { animation: rise 0.22s ease-out; }
@keyframes rise { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
.panel-inner { padding: 1.5rem clamp(1.25rem, 4vw, 2.25rem) 2rem; }
.panel-top { display: flex; justify-content: space-between; align-items: center; gap: 1rem; margin-bottom: 0.75rem; }
.pmeta { color: var(--muted); font-size: 0.875rem; margin: 0; }
.close { background: var(--panel-2); border: 1px solid var(--line); border-radius: 999px; padding: 0.3rem 0.9rem; cursor: pointer; font-size: 0.875rem; }
.close:hover { border-color: #46557A; }
.panel h2 { font-family: var(--display); font-weight: 500; font-size: clamp(1.25rem, 1rem + 1.2vw, 1.625rem); line-height: 1.2; margin: 0 0 0.8rem; letter-spacing: -0.01em; }
.panel h3 { font-size: 0.875rem; color: var(--muted); font-weight: 500; margin: 1.5rem 0 0.5rem; }
.tags, .stack { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 0.4rem; }
.tags li { font-size: 0.8125rem; color: var(--signal); border: 1px solid rgba(242, 184, 75, 0.45); border-radius: 999px; padding: 0.15rem 0.6rem; }
.stack li { font-size: 0.875rem; background: var(--panel-2); border: 1px solid var(--line); border-radius: 6px; padding: 0.2rem 0.55rem; }
.setting { margin: 1rem 0 0; max-width: 40rem; }
.dfig { margin-top: 1.25rem; background: var(--bg); border: 1px solid var(--line); border-radius: 10px; padding: 0.25rem; }
.shot { margin: 1.25rem 0 0; }
.shot-frame { max-height: 30rem; overflow: auto; border: 1px solid var(--line); border-radius: 10px; background: #fff; }
.shot img { display: block; width: 100%; height: auto; }
.shot figcaption { color: var(--muted); font-size: 0.8125rem; margin-top: 0.45rem; }
.built { margin: 0; padding-left: 1.1rem; }
.built li { margin-bottom: 0.35rem; }
.built li::marker { color: var(--signal); }
.repo { margin: 1.5rem 0 0; }
.repo a { color: var(--signal); font-weight: 600; text-underline-offset: 0.2em; }

.diagram { display: block; width: 100%; height: auto; }
.diagram-tall { display: none; max-width: 24rem; margin-inline: auto; }
.dg-node { fill: var(--panel-2); stroke: #3B4A6B; stroke-width: 1.25; }
.dg-label { fill: var(--text); font-size: 13.5px; font-weight: 600; }
.dg-sub { fill: var(--muted); font-size: 11.5px; }
.dg-edge { fill: none; stroke: #5B6A8A; stroke-width: 1.25; }
.dg-flow { stroke: var(--signal); stroke-width: 1.75; }
.dg-head { fill: #5B6A8A; }
.dg-head-flow { fill: var(--signal); }
.dg-zone { fill: rgba(242, 184, 75, 0.04); stroke: var(--signal); stroke-width: 1.25; stroke-dasharray: 5 5; opacity: 0.85; }
.dg-zone-label { fill: var(--signal); font-size: 12px; font-weight: 500; }

@media (max-width: 60rem) {
  .map { grid-template-columns: 1fr; padding: 1.25rem; }
  .map .links { display: none; }
  .cdom, .cproj { grid-column: 1; }
  .cproj { margin-top: 1.5rem; }
  .cdom .doms { display: flex; flex-direction: row; flex-wrap: wrap; gap: 0.45rem; justify-content: flex-start; }
  .doms li + li { margin-top: 0; }
  .dom { width: auto; padding: 0.4rem 0.75rem; font-size: 0.9375rem; }
  .map.filtering .proj:not(.on) { display: none; }
  .map.filtering .pgroup:not(:has(.proj.on)) { display: none; }
  .map.filtering .dom:not(.on) { opacity: 0.6; }
  .people { grid-template-columns: 1fr; }
  .path { grid-template-columns: 1fr; border-top: 0; border-left: 1px solid var(--line); margin-left: 0.3rem; }
  .path li { padding: 0 0 1.25rem 1.25rem; }
  .path li::before { top: 0.35rem; left: -6px; }
}
@media (max-width: 40rem) {
  .brand span { display: block; margin: 0.1rem 0 0; }
  .panel { width: 100%; max-width: 100%; max-height: 100%; height: 100%; margin: 0; border-radius: 0; border: 0; }
  .diagram-wide { display: none; }
  .diagram-tall { display: block; }
}
@media (prefers-reduced-motion: reduce) {
  .map.drawing .lk { animation: none; stroke-dasharray: none; stroke-dashoffset: 0; }
  .panel[open] { animation: none; }
  .dom, .proj, .lk { transition: none; }
}
"""

JS = r"""
(() => {
  const map = document.querySelector('.map');
  const svg = map.querySelector('.links');
  const doms = [...map.querySelectorAll('.dom')];
  const projs = [...map.querySelectorAll('.proj')];
  const reset = map.querySelector('.reset');
  const NS = 'http://www.w3.org/2000/svg';
  let pinned = null;
  let drawn = false;

  function draw() {
    svg.innerHTML = '';
    if (getComputedStyle(svg).display === 'none') return;
    const box = map.getBoundingClientRect();
    let i = 0;
    projs.forEach(p => {
      const pr = p.getBoundingClientRect();
      p.dataset.d.split(' ').forEach(d => {
        const dom = map.querySelector(`.dom[data-d="${d}"]`);
        const dr = dom.getBoundingClientRect();
        const x1 = dr.right - box.left, y1 = dr.top + dr.height / 2 - box.top;
        const x2 = pr.left - box.left, y2 = pr.top + pr.height / 2 - box.top;
        const mx = (x1 + x2) / 2;
        const path = document.createElementNS(NS, 'path');
        path.setAttribute('d', `M${x1},${y1} C${mx},${y1} ${mx},${y2} ${x2},${y2}`);
        path.setAttribute('class', 'lk');
        path.dataset.d = d;
        path.dataset.p = p.dataset.p;
        svg.appendChild(path);
        if (!drawn) {
          path.style.setProperty('--len', path.getTotalLength());
          path.style.setProperty('--delay', `${i * 18}ms`);
        }
        i++;
      });
    });
    if (!drawn) {
      map.classList.add('drawing');
      setTimeout(() => map.classList.remove('drawing'), 1600 + i * 18);
      drawn = true;
    }
    apply(pinned);
  }

  function apply(state) {
    const on = state || {};
    map.classList.toggle('filtering', !!state);
    doms.forEach(b => b.classList.toggle('on', !!state && (on.d ? b.dataset.d === on.d : (on.ds || []).includes(b.dataset.d))));
    projs.forEach(b => b.classList.toggle('on', !!state && (on.d ? b.dataset.d.split(' ').includes(on.d) : b.dataset.p === on.p)));
    svg.querySelectorAll('.lk').forEach(l => l.classList.toggle('on', !!state && (on.d ? l.dataset.d === on.d : l.dataset.p === on.p)));
    doms.forEach(b => b.setAttribute('aria-pressed', pinned && pinned.d === b.dataset.d ? 'true' : 'false'));
    reset.hidden = !pinned;
  }

  doms.forEach(b => {
    const d = b.dataset.d;
    b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && !pinned) apply({ d }); });
    b.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') apply(pinned); });
    b.addEventListener('click', () => { pinned = pinned && pinned.d === d ? null : { d }; apply(pinned); });
  });
  projs.forEach(b => {
    const p = b.dataset.p, ds = b.dataset.d.split(' ');
    b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && !pinned) apply({ p, ds }); });
    b.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') apply(pinned); });
    b.addEventListener('click', () => {
      const dlg = document.getElementById('dlg-' + p);
      if (dlg && dlg.showModal) { dlg.dataset.opener = p; dlg.showModal(); }
    });
  });
  reset.addEventListener('click', () => { pinned = null; apply(null); });

  document.querySelectorAll('dialog.panel').forEach(dlg => {
    dlg.querySelector('[data-close]').addEventListener('click', () => dlg.close());
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', () => {
      const b = map.querySelector(`.proj[data-p="${dlg.dataset.opener}"]`);
      if (b) b.focus();
    });
  });

  let t;
  window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(draw, 120); });
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(draw);
})();
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#0F1626"/><circle cx="9" cy="10" r="3" fill="#E6E9F0"/><circle cx="9" cy="22" r="3" fill="#E6E9F0"/><circle cx="23" cy="16" r="3.5" fill="#F2B84B"/><path d="M12 10 C17 10 17 16 20 16 M12 22 C17 22 17 16 20 16" stroke="#F2B84B" stroke-width="1.6" fill="none"/></svg>
"""

NOT_FOUND = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found, Muhammad Ahmed</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/styles.css"></head>
<body><main><section class="hero"><h1>This page doesn't exist.</h1>
<p class="lede">The address may be from my old portfolio. <a href="/">Go to the map</a>.</p></section></main></body></html>
"""

VER_CSS = hashlib.sha1(CSS.encode()).hexdigest()[:8]
VER_JS = hashlib.sha1(JS.encode()).hexdigest()[:8]

import resume_page
resume_page.build(OUT)

for name, content in [("index.html", page()), ("styles.css", CSS.strip() + "\n"), ("map.js", JS.strip() + "\n"),
                      ("favicon.svg", FAVICON), ("404.html", NOT_FOUND)]:
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)
print("built")
