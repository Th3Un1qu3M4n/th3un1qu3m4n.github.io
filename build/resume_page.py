"""Builds site/resume.html: an ATS-friendly, print-ready resume.

Single column, real text, standard section headings, no tables or icons,
so applicant tracking systems parse it cleanly. Printing it (or the
Download PDF button) produces an A4 PDF.
"""
import os

NAME = "Muhammad Ahmed"
TITLE = "Cross-Domain Systems Architect | Full Stack AI Engineer"
LOCATION = "Islamabad, Pakistan (UTC+5), open to remote"
# Email and phone are never published. Open resume.html?edit to type them
# into the contact line, then print to PDF for a specific client.
LINKS = [
    ("Portfolio", "https://th3un1qu3m4n.github.io"),
    ("LinkedIn", "https://www.linkedin.com/in/th3un1qu3m4n"),
    ("GitHub", "https://github.com/Th3Un1qu3M4n"),
]

SUMMARY = (
    "**Full-stack engineer and systems architect** with **3+ years** at Tekrowe and **6+ years** building "
    "software for clients. I design and build complete systems across **security, AI, cloud and on-premises "
    "infrastructure, web, mobile and blockchain** for government and private-sector clients in North America, "
    "Europe, the Gulf and Asia. I learn new domains quickly, use AI tools to shorten ramp-up, and own what I "
    "ship in production. Core stack: NestJS, React, Next.js, React Native, PostgreSQL, MongoDB, Python, AWS, Azure."
)

SKILLS = [
    ("Architecture and backend", "System design, microservices, event-driven architecture, Node.js, NestJS, Express, REST, GraphQL, gRPC, WebSockets, RabbitMQ, Redis, Python, FastAPI"),
    ("Frontend and mobile", "React, Next.js, React Native (CLI and Expo), TypeScript, JavaScript, Redux Toolkit, React Query, Tailwind CSS, SCSS"),
    ("AI and machine learning", "LLM integration, on-premises inference with vLLM, retrieval-augmented generation (RAG), Qdrant, voice AI with LiveKit, TensorFlow Lite, on-device inference, computer vision, prompt engineering"),
    ("Security", "Application security, NIST SP 800-53 audit and access controls, encryption at rest (AES-256-GCM), authentication and authorisation (JWT, OAuth, Clerk, Active Directory), air-gapped deployments, bug bounty hunting"),
    ("Cloud and infrastructure", "AWS (EC2, ECS, App Runner, S3, RDS, ALB, CloudWatch, CodePipeline, ACM), Azure (AKS, App Services, VMs), Docker, Kubernetes, GitHub Actions, Nginx, Linux, on-premises and offline networks, Proxmox"),
    ("Data", "PostgreSQL, PostGIS, MongoDB, Firestore, Redis, Sequelize, TypeORM"),
    ("Integrations", "Stripe, Authorize.net, DocuSign, Twilio, Agora, Pusher, Firebase Cloud Messaging, Google Maps, OnlyOffice, GPS devices"),
    ("Blockchain", "Solidity, Hardhat, Hyperledger Fabric, Web3.js, Ethers.js, IPFS, Arweave"),
    ("No-code and automation", "WordPress, WooCommerce, Elementor, Divi, n8n"),
    ("Other", "Unity (personal game projects), AI-assisted development, mentoring"),
]

EXPERIENCE = [
    dict(
        role="Full Stack AI Engineer",
        org="Tekrowe Digital",
        place="Islamabad, Pakistan (on-site, often at client offices)",
        dates="Jul 2023 – Present",
        bullets=[
            "Design and deliver client systems **end to end** for government and private-sector organisations in North America, Europe, the Gulf and Asia, from stakeholder requirements to deployment and support.",
            "Designed **microservice architectures** with clear service boundaries using NestJS, GraphQL, REST, gRPC and RabbitMQ.",
            "Built **AI features**: on-premises **LLM document intelligence**, **voice AI agents** and **on-device inference** on mobile.",
            "Delivered on **AWS, Azure and on-premises Linux** with Docker, Kubernetes, GitHub Actions, Nginx and TLS, with automated deployment, scaling and monitoring.",
            "Integrated payments, document signing, SMS and mapping platforms. **Mentor** junior engineers and give tech talks; **quarterly recognition award**.",
        ],
        projects=[
            ("Aviation incident investigation platform (government client)",
             "Case management for sensitive investigation data in an **air-gapped network**: resumable large-file evidence uploads (TUS) processed by a multi-process Node.js worker pool, OnlyOffice reports with multi-stage approvals, audit logging and access control aligned with **NIST SP 800-53**, and a repeatable Docker-based offline install. NestJS, React, PostgreSQL, Docker."),
            ("On-premises AI for RFQ estimation",
             "Analyses hundreds of project documents (PDF, Excel, specifications, drawings) to extract technical, commercial and estimation data, with email ingestion and project-level context. **Local LLM inference with vLLM** behind FastAPI so sensitive documents never leave the client's servers; Active Directory sign-in. NestJS, React, PostgreSQL, Python."),
            ("Automotive sales platform",
             "Architecture of **10–12 NestJS microservices** behind a GraphQL gateway with RabbitMQ events and permission-based access. Integrated Authorize.net, DocuSign, Twilio, FCM, VinAudit and Google Places; deployed on Azure VMs and on-premises with Docker and Nginx."),
            ("Real-time ride-hailing platform",
             "React Native rider and driver apps with **live tracking**, a real-time React admin portal, geospatial matching with PostGIS, and **Stripe** payments with cards, Apple Pay and Google Pay. Production on AWS (EC2, RDS, S3, ALB, ACM)."),
            ("Voice AI agents",
             "Scalable **voice chatbots on LiveKit**, a reusable LiveKit voice and video widget, and **RAG** pipelines over live database data using Qdrant. NestJS, React, PostgreSQL, Redis, AWS."),
            ("Pet safety app with on-device AI",
             "R&D on background distress-sound detection with **TensorFlow Lite** in React Native native modules; **led GPS collar integration** from vendor evaluation to protocol, with real-time tracking and geofencing; PostGIS-based nearby search and chat; n8n content automation."),
        ],
    ),
    dict(
        role="Technical Operations Lead",
        org="Google Developer Student Club, COMSATS University Islamabad",
        place="Islamabad, Pakistan",
        dates="Sep 2022 – Aug 2023",
        bullets=[
            "Ran technical operations and workshops; supported teaching tracks in web development, Flutter and data science (with DataCamp).",
        ],
    ),
    dict(
        role="Backend Developer",
        org="Authornate",
        place="Islamabad, Pakistan (hybrid)",
        dates="Oct 2022 – Dec 2022",
        bullets=[
            "Built backend services for a blockchain-based book marketplace with NestJS, TypeScript, JWT and refresh-token authentication, WebSockets, MongoDB, Redis and Firebase, and migrated data from Firebase to MongoDB.",
            "Developed React Native features including real-time chat, encrypted NFT minting and Ethereum wallet creation and recovery; set up local and cloud private IPFS nodes.",
        ],
    ),
    dict(
        role="Backend and Blockchain Developer (Intern)",
        org="Ideofuzion",
        place="Islamabad, Pakistan",
        dates="Jul 2022 – Sep 2022",
        bullets=[
            "Built REST APIs with NestJS and TypeScript; deployed and tested Hyperledger Fabric networks with Docker; wrote and tested Solidity contracts with Hardhat; deployed Node.js apps on AWS EC2 with Nginx.",
        ],
    ),
    dict(
        role="Freelance Web and Blockchain Developer",
        org="Self-employed",
        place="Remote, international clients",
        dates="Aug 2019 – Jul 2022",
        bullets=[
            "Built websites, stores and web apps for international clients with WordPress, WooCommerce, Elementor and Divi, React, Next.js, Node.js, NestJS, Strapi and Laravel, and set up hosting, Nginx reverse proxies, SSL, firewalls and DNS.",
            "Built blockchain applications: React and Next.js front ends with Web3, Ethers, Moralis and The Graph; smart contract event listeners; Solidity contracts with Hardhat; Hyperledger Fabric chaincode; private IPFS nodes on AWS.",
        ],
    ),
]

OTHER_PROJECTS = [
    ("Luxury rental app (2023)", "iOS and Android app with admin panel for a luxury smart-home rental service: butler chat, member benefits, live expense tracking. React Native, Node.js, Stripe, AWS."),
    ("Video NFT minting platform (2023)", "Images to video NFTs with audio (FFmpeg), stored on Arweave, minted with Solidity; MERN on AWS EC2."),
    ("saas-support-backend (open source)|https://github.com/Th3Un1qu3M4n/saas-support-backend", "Multi-tenant NestJS API with Clerk organisation roles; customer API keys encrypted with **AES-256-GCM** and never returned; redacted structured logging."),
    ("voice-chat-websockets (open source)|https://github.com/Th3Un1qu3M4n/voice-chat-websockets", "Self-hosted voice loop: browser audio over WebSockets, Whisper speech-to-text and Piper text-to-speech on FastAPI."),
    ("Home lab", "Proxmox server running Home Assistant, camera monitoring and Ubuntu services, with ESP8266 home automation."),
    ("Independent bug bounty hunting on Bugcrowd (2015–2016)", "Hunted for vulnerabilities in public programs; where my security mindset began."),
]

EDUCATION = [("Bachelor of Science in Computer Science", "COMSATS University Islamabad", "2023")]

CERTS = [
    ("AWS Certified AI Practitioner", "Amazon Web Services", "Aug 2025", "https://www.credly.com/badges/d6c02c1e-f8cf-40a7-99b2-1142b3179965/public_url"),
    ("Introduction to Cybersecurity", "Cisco", "Feb 2025", "https://www.credly.com/badges/e6acc33c-e3e0-49a7-9f0a-c27aac26e986"),
    ("OpenShift Developer I: Introduction to Containers with Podman (DO188)", "Red Hat", "Jan 2025", "https://www.credly.com/badges/2a891071-fc25-4707-8ff5-5bad0b9f1eae"),
    ("Foundations of Project Management", "Google", "Nov 2022", "https://coursera.org/share/409dbb3793503c3bd733af94b0e0189d"),
    ("Create and Manage Cloud Resources", "Google Cloud", "Dec 2021", "https://www.qwiklabs.com/public_profiles/e5f17ab7-5fc7-4ff5-883d-8c3c1c68aa62/badges/1606633"),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def fmt(s):
    """Escape, then turn **text** into bold."""
    import re
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(s))


def html():
    contact = [esc(LOCATION),
               '<span class="pf">Contact: message me on <a href="https://www.linkedin.com/in/th3un1qu3m4n">LinkedIn</a></span>']
    links = " | ".join(f'{esc(n)}: <a href="{u}">{esc(u.replace("https://", ""))}</a>' for n, u in LINKS)

    skills = "\n".join(f"<li><strong>{esc(a)}:</strong> {esc(b)}</li>" for a, b in SKILLS)

    exp = []
    for e in EXPERIENCE:
        bl = "".join(f"<li>{fmt(b)}</li>" for b in e["bullets"])
        proj = ""
        if e.get("projects"):
            proj = ('<p class="sublabel">Key projects (client names withheld under NDA; system diagrams at <a href="https://th3un1qu3m4n.github.io/">th3un1qu3m4n.github.io</a>)</p><ul>'
                    + "".join(f"<li><strong>{esc(t)}:</strong> {fmt(d)}</li>" for t, d in e["projects"]) + "</ul>")
        exp.append(f"""<div class="job">
<h3>{esc(e['role'])}, {esc(e['org'])}</h3>
<p class="meta">{esc(e['dates'])} | {esc(e['place'])}</p>
<ul>{bl}</ul>
{proj}
</div>""")
    exp = "\n".join(exp)

    other = "\n".join(
        (f'<li><strong><a href="{t.split("|")[1]}">{esc(t.split("|")[0])}</a>:</strong> {fmt(d)}</li>' if "|" in t
         else f"<li><strong>{esc(t)}:</strong> {fmt(d)}</li>")
        for t, d in OTHER_PROJECTS)
    edu = "\n".join(f"<p><strong>{esc(d)}</strong>, {esc(s)}, {esc(y)}</p>" for d, s, y in EDUCATION)
    certs = "\n".join(f'<li><a href="{u}">{esc(n)}</a>, {esc(i)}, {esc(d)}</li>' for n, i, d, u in CERTS)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{NAME} Resume, {esc(TITLE)}</title>
<meta name="description" content="Resume of {NAME}, {esc(TITLE)}.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/Carlito-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/Carlito-Bold.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face {{ font-family: "ResumeSans"; src: url("fonts/Carlito-Regular.woff2") format("woff2"); font-weight: 400; font-style: normal; font-display: block; }}
@font-face {{ font-family: "ResumeSans"; src: url("fonts/Carlito-Bold.woff2") format("woff2"); font-weight: 700; font-style: normal; font-display: block; }}
:root {{ --ink: #111; --muted: #444; --rule: #999; --accent: #1F3F7A; }}
* {{ box-sizing: border-box; }}
html {{ background: #E9EAEE; }}
body {{ margin: 0; font-family: "ResumeSans", Calibri, Carlito, Arial, Helvetica, sans-serif; color: var(--ink); font-size: 10pt; line-height: 1.32; }}
.toolbar {{ position: sticky; top: 0; z-index: 2; display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap; padding: 0.7rem 1.25rem; background: #0F1626; color: #E6E9F0; font-size: 0.95rem; }}
.toolbar a {{ color: #E6E9F0; }}
.toolbar .actions {{ display: flex; gap: 0.6rem; flex-wrap: wrap; }}
.toolbar [hidden] {{ display: none; }}
.toolbar .btn {{ display: inline-block; padding: 0.45rem 1rem; border-radius: 999px; background: #F2B84B; color: #0F1626; font-weight: 700; text-decoration: none; border: 0; cursor: pointer; font: inherit; }}
.toolbar .btn.ghost {{ background: transparent; color: #E6E9F0; border: 1px solid #3B4A6B; }}
.page {{ background: #fff; width: min(210mm, 100%); margin: 1.5rem auto; padding: 14mm 15mm; box-shadow: 0 1px 3px rgba(0,0,0,0.12); }}
h1 {{ font-size: 21pt; margin: 0; letter-spacing: 0.01em; }}
.title {{ font-size: 12pt; color: var(--accent); font-weight: 700; margin: 1pt 0 4pt; }}
.contact, .links {{ margin: 0; color: var(--muted); font-size: 9.5pt; }}
a {{ color: var(--accent); text-decoration: none; }}
h2 {{ font-size: 11pt; color: var(--accent); margin: 9pt 0 3pt; padding-bottom: 2pt; border-bottom: 1px solid var(--rule); }}
h3 {{ font-size: 10.5pt; margin: 7pt 0 0; }}
p {{ margin: 0 0 3pt; }}
.meta {{ color: var(--muted); font-size: 9.5pt; margin-bottom: 2pt; }}
.sublabel {{ font-weight: 700; margin: 4pt 0 1pt; font-size: 10pt; }}
ul {{ margin: 1pt 0 3pt; padding-left: 14pt; }}
li {{ margin-bottom: 1pt; }}
.job {{ break-inside: auto; }}
.job h3, .job .meta {{ break-after: avoid; }}
li {{ break-inside: avoid; }}
.field {{ display: inline-block; min-width: 9em; padding: 0 3px; border-bottom: 1px dashed var(--accent); color: var(--ink); outline: none; }}
.field:empty::before {{ content: attr(data-empty); color: #999; }}
.edit-note {{ color: #F2B84B; font-size: 0.875rem; }}
@media (max-width: 40rem) {{
  .page {{ margin: 0; padding: 1.25rem 1rem; box-shadow: none; }}
  body {{ font-size: 11pt; }}
}}
@page {{ size: A4; margin: 10mm 12mm 9mm; }}
@media print {{
  html {{ background: #fff; }}
  .toolbar {{ display: none; }}
  .page {{ width: auto; margin: 0; padding: 0; box-shadow: none; }}
  a {{ color: var(--accent); }}
  .field {{ border: 0; padding: 0; min-width: 0; }}
  .field:empty::before {{ content: ""; }}
}}
</style>
</head>
<body>
<div class="toolbar" role="navigation" aria-label="Resume actions">
  <a href="./">Back to the portfolio</a>
  <span class="edit-note" hidden>Private mode: type your email and phone in the contact line, then choose Save as PDF in the print dialog. Nothing is saved or sent.</span>
  <span class="actions"><a class="btn" href="resume.pdf" download="Muhammad-Ahmed-Resume.pdf">Download PDF</a><button class="btn ghost" type="button" onclick="(document.fonts ? document.fonts.ready : Promise.resolve()).then(() => window.print())">Print</button></span>
</div>
<main class="page">
<header>
<h1>{NAME}</h1>
<p class="title">{esc(TITLE)}</p>
<p class="contact">{" | ".join(contact)}</p>
<p class="links">{links}</p>
</header>

<section>
<h2>Summary</h2>
<p>{fmt(SUMMARY)}</p>
</section>

<section>
<h2>Skills</h2>
<ul>
{skills}
</ul>
</section>

<section>
<h2>Experience</h2>
{exp}
</section>

<section>
<h2>Other Projects</h2>
<ul>
{other}
</ul>
</section>

<section>
<h2>Education</h2>
{edu}
</section>

<section>
<h2>Certifications</h2>
<ul>
{certs}
</ul>
</section>

<section>
<h2>Recommendations</h2>
<ul>
<li><a href="https://www.linkedin.com/in/osama-mahmood/">Osama Mahmood</a>, Senior Security Engineer, Catawiki (OSCP+); <a href="https://www.linkedin.com/in/arslanabid94/">Arslan Abid</a>, ISO 27001 Lead Auditor (CEH, CHFI, CySA+).</li>
</ul>
</section>
</main>
<script>
(() => {{
  if (!new URLSearchParams(location.search).has('edit')) return;
  document.body.classList.add('editing');
  const pf = document.querySelector('.pf');
  pf.innerHTML = 'Email: <span contenteditable="true" spellcheck="false" class="field" data-empty="type your email"></span> | Phone: <span contenteditable="true" spellcheck="false" class="field" data-empty="type your phone"></span>';
  document.querySelector('.edit-note').hidden = false;
  document.querySelector('.toolbar a[download]').hidden = true;
  const pr = document.querySelector('.toolbar button');
  pr.textContent = 'Save as PDF';
  const fields = [...pf.querySelectorAll('.field')];
  const kinds = ['mailto:', 'tel:'];
  let saved = null;
  function linkify() {{
    if (saved) return;
    saved = pf.innerHTML;
    fields.forEach((f, i) => {{
      const v = f.textContent.trim();
      if (!v) return;
      const a = document.createElement('a');
      a.href = kinds[i] + (i === 1 ? v.replace(/[^+0-9]/g, '') : v);
      a.textContent = v;
      f.replaceWith(a);
    }});
  }}
  function restore() {{
    if (!saved) return;
    const vals = fields.map(f => f.textContent);
    pf.innerHTML = saved; saved = null;
    pf.querySelectorAll('.field').forEach((f, i) => {{ f.textContent = vals[i]; fields[i] = f; }});
  }}
  window.addEventListener('beforeprint', linkify);
  window.addEventListener('afterprint', restore);
  pr.onclick = () => (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => {{ linkify(); window.print(); setTimeout(restore, 500); }});
  pr.classList.remove('ghost');
  pf.querySelector('.field').focus();
}})();
</script>
</body>
</html>
"""


def build(out_dir):
    with open(os.path.join(out_dir, "resume.html"), "w") as f:
        f.write(html())


if __name__ == "__main__":
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"))
    print("resume built")
