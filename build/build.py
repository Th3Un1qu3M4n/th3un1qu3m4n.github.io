import os
from diagrams import ALL

OUT = os.path.join(os.path.dirname(__file__), "..", "site")
os.makedirs(OUT, exist_ok=True)

GH = "https://github.com/Th3Un1qu3M4n"
GH_WORK = "https://github.com/mahmed-tekrowe"
LI = "https://www.linkedin.com/in/th3un1qu3m4n/"

PROJECTS = [
    dict(
        key="investigation",
        title="Case management for aviation incident investigations",
        context="For a government aviation body.",
        problem="Investigators needed one place to record incidents, attach evidence and agree on a final report, on a network with no internet access.",
        built=[
            "Case registration with reference data that admins manage themselves, so a new incident type doesn't need a release.",
            "Resumable uploads on the TUS protocol for very large evidence files, processed by a multi-process Node.js worker pool.",
            "Report writing, version history and multi-stage approvals through an embedded OnlyOffice server.",
            "Audit logging and access control mapped to NIST SP 800-53, and a Docker-based install that can be repeated inside the air-gapped network.",
        ],
        stack="NestJS, React, PostgreSQL, Docker, TUS, OnlyOffice",
    ),
    dict(
        key="estimation",
        title="On-premises AI that turns RFQ documents into estimates",
        context="For a company that bids on large projects.",
        problem="Estimators were reading hundreds of documents for every bid by hand, and the documents were too sensitive to send to an outside AI service.",
        built=[
            "Ingestion of RFQ emails and their attachments, matched automatically to the right project.",
            "Extraction of technical, commercial and estimation data from PDFs, spreadsheets, specifications and drawings.",
            "Analysis across all of a project's documents together rather than one file at a time.",
            "A local LLM served with vLLM behind a FastAPI service, with Active Directory sign-in and per-project file access.",
        ],
        stack="NestJS, React, PostgreSQL, Python, FastAPI, vLLM, Docker, Active Directory",
    ),
    dict(
        key="automotive",
        title="Microservices for an online car sales platform",
        context="For an automotive marketplace.",
        problem="Taking a car sale from listing to signed contract and payment touches a lot of outside systems, and each part of the business moves at its own pace.",
        built=[
            "A backend of 10–12 NestJS services with clear boundaries, behind a GraphQL gateway and talking to each other through RabbitMQ.",
            "Permission-based access for buyers, dealers and staff.",
            "Integrations with Authorize.net, DocuSign, Twilio, FCM, VinAudit and Google Places.",
            "A Next.js front end, deployed with Docker and Nginx on Azure VMs and on-premises servers.",
        ],
        stack="NestJS, Next.js, GraphQL, RabbitMQ, PostgreSQL, Sequelize, Azure, Docker, Nginx",
    ),
    dict(
        key="ridehailing",
        title="Real-time ride-hailing platform",
        context="For a ride-hailing service.",
        problem="Riders, drivers and dispatchers all need to see the same trip at the same moment, and pay without friction at the end of it.",
        built=[
            "Rider and driver apps for iOS and Android in React Native, with live ride tracking.",
            "A real-time admin portal in React.",
            "Geospatial driver matching with PostgreSQL and PostGIS.",
            "Stripe payments with cards, Apple Pay and Google Pay, running in production on AWS (EC2, RDS, S3, load balancer, Certificate Manager).",
        ],
        stack="NestJS, React, React Native, PostgreSQL, PostGIS, TypeORM, Stripe, Pusher, AWS",
    ),
    dict(
        key="voice",
        title="Voice AI agents that answer from live business data",
        context="For an AI voice and automation product.",
        problem="Businesses wanted voice agents that answer from their own data, which changes all the time.",
        built=[
            "Scalable voice chatbots on LiveKit for real-time conversations.",
            "A LiveKit widget that adds voice and video to another app with a few lines of code.",
            "Retrieval pipelines over live database data, using Qdrant for semantic search and context.",
        ],
        stack="NestJS, React, LiveKit, Qdrant, PostgreSQL, Redis, Docker, AWS",
    ),
    dict(
        key="petsafety",
        title="Pet safety app with on-device AI and GPS tracking",
        context="For a pet safety and social app.",
        problem="Owners want to know when something is wrong with their pet, even when the app is closed.",
        built=[
            "Research and development on distress-sound detection with TensorFlow Lite in a native module, so it keeps running in the background.",
            "Virtual Leash, which verifies a pet from a photo.",
            "GPS collar integration from vendor choice to device protocol, with real-time tracking and geofences for different behaviours.",
            "Nearby users, geospatial search and chat with PostGIS, plus an n8n pipeline for publishing content.",
        ],
        stack="NestJS, React Native, PostgreSQL, PostGIS, TensorFlow Lite, AWS, n8n",
    ),
]

OPEN_SOURCE = [
    ("saas-support-backend", f"{GH}/saas-support-backend",
     "A multi-tenant NestJS API. Organisation admins connect their own Vapi account, and the API key is encrypted with AES-256-GCM before it is stored and never sent back."),
    ("voice-chat-websockets", f"{GH}/voice-chat-websockets",
     "A self-hosted voice loop: microphone audio over WebSockets, Whisper for speech-to-text and Piper for spoken replies. FastAPI and React."),
    ("cadence", f"{GH_WORK}/cadence",
     "AI reports on a team's git activity. Self-hosted, and runs on Gemini's free tier. On my Tekrowe GitHub account."),
]

EARLIER = [
    ("2023", "Luxury rental app",
     "iOS and Android app with an admin panel for a luxury smart-home rental service: chat with a personal butler, member benefits and live expense tracking.",
     "React Native, Node.js, Stripe, AWS"),
    ("2023", "Video NFT minting platform",
     "Turned images into video NFTs with sound using FFmpeg, stored them permanently on Arweave and minted them with Solidity contracts.",
     "MongoDB, Express, React, Node.js, Solidity, AWS EC2, Nginx, PM2"),
    ("2022", "NFT book marketplace, Authornate",
     "Backend and mobile features: real-time chat, encrypted NFT minting, and wallet creation and recovery.",
     "NestJS, MongoDB, Redis, React Native, Web3.js, IPFS"),
]

TIMELINE = [
    ("2023 to now", "Full Stack AI Engineer, Tekrowe",
     "Client platforms for government and private-sector clients in North America, Europe, the Gulf and Asia, often working from the client's office. Quarterly recognition award; I mentor junior engineers and give internal tech talks."),
    ("2022–2023", "Technical Operations Lead, Google Developer Student Club, COMSATS",
     "Ran the club's technical side and taught web, app and machine learning tracks."),
    ("2022–2023", "Backend Developer, Authornate", "NestJS backend and React Native app for an NFT book marketplace."),
    ("2022", "Backend and blockchain intern, Ideofuzion", "NestJS services, Hyperledger Fabric networks and Solidity contracts."),
    ("2019–2022", "Freelance web developer", "Sites and apps for international clients, from React and Next.js front ends to Node.js and Laravel back ends and WooCommerce stores, including the servers, DNS and SSL behind them."),
    ("2015–2016", "Security researcher, Bugcrowd", "Looked for and reported vulnerabilities in bug bounty programs."),
]

RANGE = [
    ("Security", "Security researcher on Bugcrowd in 2015–2016. Audit logging and access control to NIST SP 800-53, secrets encrypted at rest, air-gapped deployments."),
    ("AI", "Local LLMs served with vLLM, voice agents on LiveKit, retrieval with Qdrant, and TensorFlow Lite models running on the phone."),
    ("Cloud and on-premises", "AWS and Azure in production, Docker and Kubernetes, Nginx, DNS and SSL, repeatable installs on networks with no internet, and a Proxmox home lab."),
    ("Web and mobile", "React and Next.js front ends, NestJS microservices, and React Native apps for iOS and Android."),
    ("Integrations", "Stripe, Authorize.net, DocuSign, Twilio, Active Directory, GPS hardware, and real-time updates over WebSockets."),
    ("Blockchain", "Solidity contracts, Hyperledger Fabric networks, IPFS nodes, and NFT minting on Ethereum and Arweave."),
    ("No-code and automation", "WordPress, WooCommerce, Elementor and Divi sites for clients, and n8n pipelines."),
    ("Games", "Personal projects in Unity when I was a kid, which is where I first learned to build things."),
]

CERTS = [
    "AWS Certified AI Practitioner",
    "Red Hat DO188: Containers with Podman",
    "Cisco: Introduction to Cybersecurity",
    "Google Cloud: Create and Manage Cloud Resources",
    "Google: Foundations of Project Management",
]


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def project_html(i, p):
    d = ALL[p["key"]]()
    items = "\n".join(f"<li>{esc(b)}</li>" for b in p["built"])
    return f"""
<article class="project" id="{p['key']}" aria-labelledby="{p['key']}-h">
  <h3 id="{p['key']}-h">{esc(p['title'])}</h3>
  <p class="context">{esc(p['context'])} Built at Tekrowe.</p>
  <p>{esc(p['problem'])}</p>
  <figure class="figure">
    <div class="frame">
      {d.svg(p['key'], "diagram diagram-wide")}
      {d.transposed().svg(p['key'] + '-v', "diagram diagram-tall")}
    </div>
  </figure>
  <h4>What I built</h4>
  <ul class="built">
{items}
  </ul>
  <p class="stack">Built with {esc(p['stack'])}.</p>
</article>"""


def page():
    projects = "\n".join(project_html(i, p) for i, p in enumerate(PROJECTS))
    oss = "\n".join(
        f'<li><a href="{u}">{esc(n)}</a><p>{esc(d)}</p></li>' for n, u, d in OPEN_SOURCE
    )
    earlier = "\n".join(
        f'<li><span class="when">{esc(y)}</span><div><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="stack">Built with {esc(s)}.</p></div></li>'
        for y, t, d, s in EARLIER
    )
    timeline = "\n".join(
        f'<li><span class="when">{esc(y)}</span><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>'
        for y, t, d in TIMELINE
    )
    certs = "\n".join(f"<li>{esc(c)}</li>" for c in CERTS)
    rng = "\n".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in RANGE)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Muhammad Ahmed, Full-Spectrum Solutions Architect</title>
<meta name="description" content="Full-Spectrum Solutions Architect in Islamabad. Security, blockchain, cloud and on-premises infrastructure, web and mobile, and AI. Designs whole systems and learns new stacks fast.">
<meta property="og:title" content="Muhammad Ahmed, Full-Spectrum Solutions Architect">
<meta property="og:description" content="I learn new technology fast and design the whole system. Security, blockchain, infrastructure, web, mobile and AI.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://th3un1qu3m4n.github.io/">
<meta name="theme-color" content="#1B2027">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="name" href="#top">Muhammad Ahmed <span class="role">Full-Spectrum Solutions Architect</span></a>
  <nav aria-label="Sections">
    <a href="#range">Range</a>
    <a href="#work">Work</a>
    <a href="#open-source">Open source</a>
    <a href="#experience">Experience</a>
    <a href="#contact">Contact</a>
  </nav>
</header>

<main id="main">
<section class="intro" id="top">
  <h1>I learn new technology fast and design the whole system.</h1>
  <p class="lede">I'm a Full-Spectrum Solutions Architect in Islamabad, and I've worked across more fields than most: games in Unity as a kid, bug bounties on Bugcrowd, blockchain apps, WordPress stores, web and mobile products, cloud and air-gapped infrastructure, and AI. At Tekrowe I sit with the client, design the system and build it end to end.</p>
  <p>AI tools let me get productive in an unfamiliar stack in days rather than months. I still read, test and own everything I ship. I'm open to remote roles.</p>
  <p class="links"><a href="{LI}">LinkedIn</a> <a href="{GH}">GitHub</a> <a href="{GH_WORK}">GitHub at Tekrowe</a></p>
</section>

<section id="range" aria-labelledby="range-h">
  <h2 id="range-h">Range</h2>
  <p>Fields I've built real things in, and what I did there.</p>
  <dl class="range">
{rng}
  </dl>
</section>

<section id="work" aria-labelledby="work-h">
  <h2 id="work-h">Work at Tekrowe</h2>
  <p>These are client projects I built at Tekrowe since 2023. They're under NDA, so the clients aren't named and there are no screenshots. Each one is shown as the system I built instead.</p>
  <p class="legend"><span class="key-flow" aria-hidden="true"></span>The main data path <span class="key-zone" aria-hidden="true"></span>A security boundary, such as an air-gapped network</p>
  {projects}
</section>

<section id="open-source" aria-labelledby="oss-h">
  <h2 id="oss-h">Open source</h2>
  <ul class="oss">
{oss}
  </ul>
</section>

<section id="earlier" aria-labelledby="earlier-h">
  <h2 id="earlier-h">Earlier projects</h2>
  <ol class="dated" reversed>
{earlier}
  </ol>
</section>

<section id="experience" aria-labelledby="exp-h">
  <h2 id="exp-h">Experience</h2>
  <ol class="dated">
{timeline}
  </ol>
  <p class="edu">BS in Computer Science, COMSATS University Islamabad, 2023.</p>
</section>

<section id="recommendation" aria-labelledby="rec-h">
  <h2 id="rec-h">Recommended by</h2>
  <p>Both are security professionals who mentored me and have recommended my work on LinkedIn.</p>
  <ul class="people">
    <li>
      <h3><a href="https://www.linkedin.com/in/osama-mahmood/">Osama Mahmood</a></h3>
      <p>Senior Security and Threat Response Engineer at Catawiki in Amsterdam, previously Cyber Security Lead at the fintech Tabby. OSCP+.</p>
    </li>
    <li>
      <h3><a href="https://www.linkedin.com/in/arslanabid94/">Arslan Abid</a></h3>
      <p>System Analyst at Pakistan's Ministry of Federal Education and Professional Training. ISO 27001 Lead Auditor, CEH, CHFI, CompTIA CySA+.</p>
    </li>
  </ul>
</section>

<section id="certifications" aria-labelledby="cert-h">
  <h2 id="cert-h">Certifications</h2>
  <ul class="certs">
{certs}
  </ul>
</section>

<section id="contact" aria-labelledby="contact-h">
  <h2 id="contact-h">Contact</h2>
  <p>The quickest way to reach me is a message on <a href="{LI}">LinkedIn</a>. My code is on <a href="{GH}">GitHub</a>, and my Tekrowe work account is <a href="{GH_WORK}">mahmed-tekrowe</a>.</p>
</section>
</main>

<footer class="site-footer">
  <p>© 2026 Muhammad Ahmed. Plain HTML and CSS, published with GitHub Actions.</p>
</footer>
</body>
</html>
"""


CSS = """
:root {
  --bg: #1B2027;
  --raised: #222831;
  --line: #46505D;
  --edge: #66717F;
  --text: #E4E1D8;
  --muted: #9AA3AE;
  --signal: #E9B44C;
  --measure: 40rem;
  --wide: 52rem;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-padding-top: 1.5rem; }
@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: "Schibsted Grotesk", system-ui, -apple-system, "Segoe UI", sans-serif;
  font-size: 1.0625rem;
  line-height: 1.6;
  font-feature-settings: "kern", "liga";
  text-rendering: optimizeLegibility;
}
a { color: inherit; text-decoration: underline; text-decoration-color: var(--signal); text-decoration-thickness: 1px; text-underline-offset: 0.22em; }
a:hover { text-decoration-thickness: 2px; }
:focus-visible { outline: 2px solid var(--signal); outline-offset: 3px; border-radius: 2px; }
.skip { position: absolute; left: -999px; top: 0.5rem; background: var(--text); color: var(--bg); padding: 0.4rem 0.8rem; }
.skip:focus { left: 0.5rem; }

.site-header, main, .site-footer { width: min(var(--wide), 100% - 2.5rem); margin-inline: auto; }
.site-header { display: flex; flex-wrap: wrap; gap: 0.75rem 2rem; justify-content: space-between; align-items: baseline; padding: 1.75rem 0 0; }
.site-header .name { font-weight: 600; text-decoration: none; }
.site-header .role { font-weight: 400; color: var(--muted); margin-left: 0.5rem; }
.site-header nav { display: flex; flex-wrap: wrap; gap: 0.25rem 1.25rem; font-size: 0.9375rem; color: var(--muted); }
.site-header nav a { text-decoration: none; }
.site-header nav a:hover { color: var(--text); text-decoration: underline; text-decoration-color: var(--signal); }

main > section { max-width: var(--measure); }
main > section + section { margin-top: 6rem; }
#work { max-width: none; }
#work > p, #work > h2 { max-width: var(--measure); }

h1, h2, h3, h4 { font-weight: 600; line-height: 1.2; margin: 0; text-wrap: balance; }
h1 { font-size: clamp(2.125rem, 1.4rem + 3.2vw, 3.375rem); letter-spacing: -0.025em; line-height: 1.05; max-width: 15ch; font-weight: 700; }
h2 { font-size: 1.625rem; letter-spacing: -0.012em; margin-bottom: 1.25rem; }
h3 { font-size: 1.3125rem; letter-spacing: -0.008em; }
h4 { font-size: 1rem; margin: 1.5rem 0 0.5rem; }
p { margin: 0 0 1rem; text-wrap: pretty; }

.intro { padding: clamp(4rem, 10vw, 7.5rem) 0 0; }
.intro h1 { margin-bottom: 1.75rem; }
.lede { font-size: 1.1875rem; line-height: 1.55; }
.links { display: flex; flex-wrap: wrap; gap: 0.5rem 1.5rem; margin-top: 1.75rem; font-weight: 500; }

.legend { color: var(--muted); font-size: 0.9375rem; display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem 0.6rem; }
.key-flow { display: inline-block; width: 1.75rem; height: 2px; background: var(--signal); }
.key-zone { display: inline-block; width: 1.75rem; height: 0.9rem; border: 1.5px dashed var(--signal); border-radius: 3px; margin-left: 1rem; opacity: 0.8; }

.project { margin-top: 4.5rem; }
.project > :not(.figure) { max-width: var(--measure); }
.project h3 { font-size: 1.5rem; margin-bottom: 0.4rem; }
.context { color: var(--muted); margin-bottom: 1rem; }
.figure { margin: 1.75rem 0 0.5rem; }
.frame { border: 1px solid #2E3540; border-radius: 6px; background: #1E242C; padding: 0.25rem; }
.diagram { display: block; width: 100%; height: auto; }
.diagram-tall { display: none; max-width: 26rem; margin-inline: auto; }
@media (max-width: 40rem) {
  .diagram-wide { display: none; }
  .diagram-tall { display: block; }
}
.built { margin: 0; padding-left: 1.1rem; }
.built li { margin-bottom: 0.45rem; padding-left: 0.25rem; }
.built li::marker { color: var(--muted); }
.stack { color: var(--muted); font-size: 0.9375rem; margin-top: 1rem; }

.dg-node { fill: var(--raised); stroke: var(--line); stroke-width: 1.25; }
.dg-label { fill: var(--text); font-size: 13.5px; font-weight: 600; }
.dg-sub { fill: var(--muted); font-size: 11.5px; }
.dg-edge { fill: none; stroke: var(--edge); stroke-width: 1.25; }
.dg-flow { stroke: var(--signal); stroke-width: 1.75; }
.dg-head { fill: var(--edge); }
.dg-head-flow { fill: var(--signal); }
.dg-zone { fill: none; stroke: var(--signal); stroke-width: 1.25; stroke-dasharray: 5 5; opacity: 0.75; }
.dg-zone-label { fill: var(--signal); font-size: 12px; font-weight: 500; }

.oss { list-style: none; margin: 0; padding: 0; }
.oss li { margin-bottom: 1.5rem; }
.oss a { font-weight: 600; font-size: 1.125rem; }
.oss p { margin: 0.25rem 0 0; color: var(--muted); }

.dated { list-style: none; margin: 0; padding: 0; }
.dated li { display: grid; grid-template-columns: 7.5rem 1fr; gap: 0 1.5rem; padding: 1.1rem 0; border-top: 1px solid #2E3540; }
.dated li:last-child { border-bottom: 1px solid #2E3540; }
.dated .when { color: var(--muted); font-size: 0.9375rem; padding-top: 0.15rem; font-variant-numeric: tabular-nums; }
.dated h3 { font-size: 1.0625rem; margin-bottom: 0.3rem; }
.dated p { margin: 0; }
.dated .stack { margin-top: 0.4rem; }
.edu { margin-top: 1.5rem; color: var(--muted); }

.range { margin: 0; }
.range div { display: grid; grid-template-columns: 11rem 1fr; gap: 0 1.5rem; padding: 0.9rem 0; border-top: 1px solid #2E3540; }
.range div:last-child { border-bottom: 1px solid #2E3540; }
.range dt { font-weight: 600; }
.range dd { margin: 0; }

.people { list-style: none; margin: 0; padding: 0; }
.people li { padding: 1.1rem 0; border-top: 1px solid #2E3540; }
.people li:last-child { border-bottom: 1px solid #2E3540; }
.people h3 { font-size: 1.0625rem; margin-bottom: 0.3rem; }
.people p { margin: 0; color: var(--muted); }

.certs { margin: 0; padding-left: 1.1rem; }
.certs li { margin-bottom: 0.35rem; }
.certs li::marker { color: var(--muted); }

.site-footer { padding: 6rem 0 3rem; color: var(--muted); font-size: 0.875rem; }

@media (max-width: 34rem) {
  body { font-size: 1rem; }
  .lede { font-size: 1.0625rem; }
  .dated li, .range div { grid-template-columns: 1fr; }
  .range dt { margin-bottom: 0.2rem; }
  .site-header .role { display: block; margin: 0.15rem 0 0; }
  .dated .when { padding: 0 0 0.2rem; }
  main > section + section { margin-top: 4.5rem; }
  .project { margin-top: 3.5rem; }
  .key-zone { margin-left: 0; }
}
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#1B2027"/><rect x="5" y="9" width="9" height="14" rx="1.5" fill="none" stroke="#E4E1D8" stroke-width="2"/><rect x="18" y="9" width="9" height="14" rx="1.5" fill="none" stroke="#E4E1D8" stroke-width="2"/><path d="M14 16h4" stroke="#E9B44C" stroke-width="2.5"/></svg>
"""

NOT_FOUND = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found, Muhammad Ahmed</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/styles.css"></head>
<body><main id="main"><section class="intro"><h1>This page doesn't exist.</h1>
<p class="lede">The address may be from my old portfolio. Everything is on the <a href="/">home page</a> now.</p></section></main></body></html>
"""

with open(os.path.join(OUT, "index.html"), "w") as f:
    f.write(page())
with open(os.path.join(OUT, "styles.css"), "w") as f:
    f.write(CSS.strip() + "\n")
with open(os.path.join(OUT, "favicon.svg"), "w") as f:
    f.write(FAVICON)
with open(os.path.join(OUT, "404.html"), "w") as f:
    f.write(NOT_FOUND)
print("built")
