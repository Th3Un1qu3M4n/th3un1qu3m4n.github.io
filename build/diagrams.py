"""Generates the system diagrams used in place of screenshots.

Each diagram is a small set of nodes, edges and optional dashed zones
(trust boundaries). Output is inline SVG styled from the page CSS.
"""
from html import escape

W = 150  # default node width
H = 48   # default node height


class D:
    def __init__(self, title, desc, width=760, height=260):
        self.title, self.desc = title, desc
        self.width, self.height = width, height
        self.nodes, self.edges, self.zones = {}, [], []

    def node(self, key, x, y, label, sub="", w=W, h=H):
        self.nodes[key] = dict(x=x, y=y, w=w, h=h, label=label, sub=sub)

    def zone(self, x, y, w, h, label):
        self.zones.append(dict(x=x, y=y, w=w, h=h, label=label))

    def p(self, key, side, t=0.5):
        n = self.nodes[key]
        x, y, w, h = n["x"], n["y"], n["w"], n["h"]
        return {
            "l": (x, y + h * t), "r": (x + w, y + h * t),
            "t": (x + w * t, y), "b": (x + w * t, y + h),
        }[side]

    def edge(self, a, b, flow=False, via=None):
        """a, b are (key, side[, t]) tuples. via is a list of points."""
        a = tuple(a) + (0.5,) * (3 - len(a))
        b = tuple(b) + (0.5,) * (3 - len(b))
        pa = self.p(*a)
        pb = self.p(*b)
        pts = [pa]
        if via:
            pts += via
        else:
            sa, sb = a[1], b[1]
            if pa[0] != pb[0] and pa[1] != pb[1]:
                if sa in "lr" and sb in "lr":
                    mx = (pa[0] + pb[0]) / 2
                    pts += [(mx, pa[1]), (mx, pb[1])]
                elif sa in "tb" and sb in "tb":
                    my = (pa[1] + pb[1]) / 2
                    pts += [(pa[0], my), (pb[0], my)]
                elif sa in "lr":
                    pts += [(pb[0], pa[1])]
                else:
                    pts += [(pa[0], pb[1])]
        pts.append(pb)
        self.edges.append(dict(pts=pts, flow=flow, a=a, b=b))

    def transposed(self):
        """Vertical layout for narrow screens: columns become rows."""
        KX, KY = 180 / 110, 96 / 180  # row pitch -> col pitch, col pitch -> row pitch

        def cx_(y):  # original y -> new x (centre)
            return 107 + (y - 88) * KX

        def cy_(x):  # original x -> new y (centre)
            return 88 + (x - 107) * KY

        t = D(self.title, self.desc)
        for k, n in self.nodes.items():
            ocx, ocy = n["x"] + n["w"] / 2, n["y"] + n["h"] / 2
            w = (n["h"] - H) * KX + W
            h = (n["w"] - W) * KY + H
            ncx, ncy = cx_(ocy), cy_(ocx)
            t.nodes[k] = dict(x=ncx - w / 2, y=ncy - h / 2, w=w, h=h, label=n["label"], sub=n["sub"])
        swap = {"l": "t", "r": "b", "t": "l", "b": "r"}
        for e in self.edges:
            a, b = e["a"], e["b"]

            def conv(end):
                key, side, tt = end
                n, nn = self.nodes[key], t.nodes[key]
                if side in "lr":  # offset along original y -> new x
                    off = (tt - 0.5) * n["h"] * KX
                    nt = 0.5 + off / nn["w"]
                else:
                    off = (tt - 0.5) * n["w"] * KY
                    nt = 0.5 + off / nn["h"]
                return (key, swap[side], min(max(nt, 0.1), 0.9))

            t.edge(conv(a), conv(b), flow=e["flow"])
        for z in self.zones:
            inside = [
                t.nodes[k] for k, n in self.nodes.items()
                if z["x"] <= n["x"] and n["x"] + n["w"] <= z["x"] + z["w"]
                and z["y"] <= n["y"] and n["y"] + n["h"] <= z["y"] + z["h"]
            ]
            x0 = min(n["x"] for n in inside) - 16
            y0 = min(n["y"] for n in inside) - 46
            x1 = max(n["x"] + n["w"] for n in inside) + 16
            y1 = max(n["y"] + n["h"] for n in inside) + 16
            t.zones.append(dict(x=x0, y=y0, w=x1 - x0, h=y1 - y0, label=z["label"]))
        xs = [n["x"] for n in t.nodes.values()] + [z["x"] for z in t.zones]
        ys = [n["y"] for n in t.nodes.values()] + [z["y"] for z in t.zones]
        x2 = [n["x"] + n["w"] for n in t.nodes.values()] + [z["x"] + z["w"] for z in t.zones]
        y2 = [n["y"] + n["h"] for n in t.nodes.values()] + [z["y"] + z["h"] for z in t.zones]
        dx, dy = 16 - min(xs), 16 - min(ys)
        for n in t.nodes.values():
            n["x"] += dx; n["y"] += dy
        for z in t.zones:
            z["x"] += dx; z["y"] += dy
        for e in t.edges:
            e["pts"] = [(x + dx, y + dy) for x, y in e["pts"]]
        t.width = max(x2) + dx + 16
        t.height = max(y2) + dy + 16
        return t

    def svg(self, uid, cls="diagram"):
        o = []
        bx = [n["x"] for n in self.nodes.values()] + [z["x"] for z in self.zones]
        by = [n["y"] for n in self.nodes.values()] + [z["y"] for z in self.zones]
        bx2 = [n["x"] + n["w"] for n in self.nodes.values()] + [z["x"] + z["w"] for z in self.zones]
        by2 = [n["y"] + n["h"] for n in self.nodes.values()] + [z["y"] + z["h"] for z in self.zones]
        vx, vy = min(bx) - 16, min(by) - 16
        self.width, self.height = max(bx2) + 16 - vx, max(by2) + 16 - vy
        o.append(
            f'<svg class="{cls}" viewBox="{vx:.0f} {vy:.0f} {self.width:.0f} {self.height:.0f}" '
            f'role="img" aria-labelledby="{uid}-t {uid}-d" width="{self.width:.0f}" height="{self.height:.0f}" xmlns="http://www.w3.org/2000/svg">'
        )
        o.append(f'<title id="{uid}-t">{escape(self.title)}</title>')
        o.append(f'<desc id="{uid}-d">{escape(self.desc)}</desc>')
        o.append(
            f'<defs><marker id="{uid}-a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L8,4 L0,8 z" class="dg-head"/></marker>'
            f'<marker id="{uid}-f" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L8,4 L0,8 z" class="dg-head-flow"/></marker></defs>'
        )
        for z in self.zones:
            o.append(
                f'<rect class="dg-zone" x="{z["x"]}" y="{z["y"]}" width="{z["w"]}" height="{z["h"]}" rx="6"/>'
            )
            o.append(
                f'<text class="dg-zone-label" x="{z["x"] + 14}" y="{z["y"] + 22}">{escape(z["label"])}</text>'
            )
        for e in self.edges:
            d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in e["pts"])
            cls = "dg-edge dg-flow" if e["flow"] else "dg-edge"
            m = f"{uid}-f" if e["flow"] else f"{uid}-a"
            o.append(f'<path class="{cls}" d="{d}" marker-end="url(#{m})"/>')
        for n in self.nodes.values():
            x, y, w, h = n["x"], n["y"], n["w"], n["h"]
            o.append(f'<rect class="dg-node" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3"/>')
            cx = x + 12
            if n["sub"]:
                o.append(f'<text class="dg-label" x="{cx}" y="{y + 20}">{escape(n["label"])}</text>')
                o.append(f'<text class="dg-sub" x="{cx}" y="{y + 37}">{escape(n["sub"])}</text>')
            else:
                o.append(f'<text class="dg-label" x="{cx}" y="{y + h / 2 + 5}">{escape(n["label"])}</text>')
        o.append("</svg>")
        return "\n".join(o)


C = [32, 212, 392, 572]  # column x positions
R = [64, 174, 284]       # row y positions


def investigation():
    d = D(
        "System diagram: case management for aviation incident investigations",
        "Inside an air-gapped network, investigators use a React app backed by a NestJS API and PostgreSQL. "
        "Reports are written in OnlyOffice. Evidence goes through a resumable upload service to a multi-process "
        "worker pool and into a versioned evidence store.",
        height=258,
    )
    d.zone(16, 18, 728, 228, "Air-gapped network, NIST SP 800-53 controls")
    d.node("web", C[0], R[0], "React app", "Investigators, admins")
    d.node("api", C[1], R[0], "NestJS API", "Roles, audit log")
    d.node("db", C[2], R[0], "PostgreSQL", "Case records")
    d.node("office", C[0], R[1], "OnlyOffice", "Reports, approvals")
    d.node("tus", C[1], R[1], "Evidence upload", "Resumable, large files")
    d.node("work", C[2], R[1], "Worker pool", "Multi-process Node.js")
    d.node("files", C[3], R[1], "Evidence store", "Versioned files")
    d.edge(("web", "r"), ("api", "l"))
    d.edge(("api", "r"), ("db", "l"))
    d.edge(("web", "b"), ("office", "t"))
    d.edge(("api", "b"), ("tus", "t"), flow=True)
    d.edge(("tus", "r"), ("work", "l"), flow=True)
    d.edge(("work", "r"), ("files", "l"), flow=True)
    return d


def estimation():
    d = D(
        "System diagram: on-premises AI for RFQ estimation",
        "RFQ emails and their attachments are ingested by a NestJS API, analysed by a FastAPI service and run "
        "through a local LLM served by vLLM. Estimators use a React app with Active Directory sign-in. Results are "
        "stored in PostgreSQL. Everything runs on the client's own servers.",
        height=258,
    )
    d.zone(16, 18, 728, 228, "On-premises: documents never leave the client's servers")
    d.node("mail", C[0], R[0], "RFQ emails", "With attachments")
    d.node("api", C[1], R[0], "NestJS API", "Projects, files")
    d.node("ai", C[2], R[0], "FastAPI service", "Parsing, extraction")
    d.node("llm", C[3], R[0], "vLLM", "Local LLM inference")
    d.node("ad", C[0], R[1], "Active Directory", "Sign-in, roles")
    d.node("web", C[1], R[1], "React app", "Estimators")
    d.node("db", C[2], R[1], "PostgreSQL", "Structured estimates")
    d.edge(("mail", "r"), ("api", "l"), flow=True)
    d.edge(("api", "r"), ("ai", "l"), flow=True)
    d.edge(("ai", "r"), ("llm", "l"), flow=True)
    d.edge(("ad", "r"), ("web", "l"))
    d.edge(("web", "t"), ("api", "b"))
    d.edge(("ai", "b"), ("db", "t"))
    return d


def automotive():
    d = D(
        "System diagram: microservices for an automotive sales platform",
        "A Next.js web app talks to a GraphQL gateway in front of ten to twelve NestJS services that exchange "
        "events over RabbitMQ. The services call Authorize.net for payments, DocuSign for contracts, Twilio and "
        "FCM for messages, and VinAudit for vehicle history.",
        height=250,
    )
    d.node("web", C[0], R[0], "Next.js web app", "Buyers, dealers")
    d.node("gw", C[1], R[0], "GraphQL gateway", "Permissions")
    d.node("svc", C[2], R[0], "NestJS services", "10–12, split by domain")
    d.node("mq", C[3], R[0], "RabbitMQ", "Async events")
    d.node("vin", C[0], R[1] + 10, "VinAudit", "Vehicle history")
    d.node("pay", C[1], R[1] + 10, "Authorize.net", "Payments")
    d.node("sign", C[2], R[1] + 10, "DocuSign", "Contracts")
    d.node("msg", C[3], R[1] + 10, "Twilio and FCM", "SMS, push")
    d.edge(("web", "r"), ("gw", "l"), flow=True)
    d.edge(("gw", "r"), ("svc", "l"), flow=True)
    d.edge(("svc", "r"), ("mq", "l"))
    bus = 148
    for k in ("vin", "pay", "sign", "msg"):
        a = d.p("svc", "b")
        b = d.p(k, "t")
        d.edge(("svc", "b"), (k, "t"), via=[(a[0], bus), (b[0], bus)])
    return d


def ridehailing():
    d = D(
        "System diagram: real-time ride-hailing platform",
        "Rider and driver apps built in React Native share live locations and trip status through Pusher. "
        "A NestJS API handles trips and pricing, finds nearby drivers with PostGIS, takes payments through Stripe "
        "and runs on AWS.",
        height=250,
    )
    d.node("rider", C[0], R[0], "Rider app", "React Native")
    d.node("driver", C[0], R[1], "Driver app", "React Native, live GPS")
    d.node("rt", C[1], R[0], "Pusher", "Live trips and locations", h=R[1] - R[0] + H)
    d.node("api", C[2], R[0], "NestJS API", "Trips, pricing")
    d.node("pg", C[3], R[0], "PostGIS", "Nearby drivers")
    d.node("pay", C[2], R[1], "Stripe", "Cards and wallets")
    d.edge(("rider", "r"), ("rt", "l", 24 / 158), flow=True)
    d.edge(("driver", "r"), ("rt", "l", 134 / 158), flow=True)
    d.edge(("rt", "r", 24 / 158), ("api", "l"), flow=True)
    d.edge(("api", "r"), ("pg", "l"))
    d.edge(("api", "b"), ("pay", "t"))
    return d


def voice():
    d = D(
        "System diagram: voice AI agents",
        "A caller connects by phone or a web widget to LiveKit, which carries real-time audio to a voice agent. "
        "The agent asks an LLM for answers and actions. Business data from PostgreSQL and Redis is embedded into "
        "Qdrant, which supplies the LLM with context.",
        height=250,
    )
    d.node("caller", C[0], R[0], "Caller", "Phone or web")
    d.node("lk", C[1], R[0], "LiveKit", "Real-time audio")
    d.node("agent", C[2], R[0], "Voice agent", "Speech in, speech out")
    d.node("llm", C[3], R[0], "LLM", "Answers, actions")
    d.node("widget", C[1], R[1], "React widget", "Voice and video embed")
    d.node("db", C[2], R[1], "Business data", "PostgreSQL, Redis")
    d.node("vec", C[3], R[1], "Qdrant", "Vector search")
    d.edge(("caller", "r"), ("lk", "l"), flow=True)
    d.edge(("lk", "r"), ("agent", "l"), flow=True)
    d.edge(("agent", "r"), ("llm", "l"), flow=True)
    d.edge(("widget", "t"), ("lk", "b"))
    d.edge(("db", "r"), ("vec", "l"))
    d.edge(("vec", "t"), ("llm", "b"))
    return d


def petsafety():
    d = D(
        "System diagram: pet safety app with on-device AI",
        "On the phone, the microphone feeds a TensorFlow Lite model that detects distress sounds in the background, "
        "and the camera feeds an image check. Alerts go to a NestJS API with PostGIS for nearby users and geofences. "
        "A GPS collar sends positions through a tracking pipeline to the same API.",
        height=258,
    )
    d.zone(16, 18, 362, 228, "On the phone")
    d.node("mic", C[0], R[0], "Microphone", "Background listening")
    d.node("tfl", C[1], R[0], "TensorFlow Lite", "Distress sounds")
    d.node("cam", C[0], R[1], "Camera", "Pet photo")
    d.node("vis", C[1], R[1], "Image check", "Virtual Leash")
    d.node("api", 412, R[0], "NestJS API", "Alerts, chat")
    d.node("pg", 592, R[0], "PostGIS", "Nearby, geofences", w=152)
    d.node("track", 412, R[1], "Tracking pipeline", "Real-time positions")
    d.node("gps", 592, R[1], "GPS collar", "Vendor protocol", w=152)
    d.edge(("mic", "r"), ("tfl", "l"), flow=True)
    d.edge(("tfl", "r"), ("api", "l"), flow=True)
    d.edge(("cam", "r"), ("vis", "l"))
    d.edge(("api", "r"), ("pg", "l"))
    d.edge(("gps", "l"), ("track", "r"))
    d.edge(("track", "t"), ("api", "b"))
    return d


def saas():
    d = D(
        "System diagram: multi-tenant SaaS backend",
        "A web app calls a NestJS API through a Clerk authentication guard that looks up the user's organisation and role. "
        "Customer API keys are encrypted with AES-256-GCM before they are stored in MongoDB. Logs leave out headers and bodies.",
    )
    d.zone(C[2] - 16, R[1] - 46, 2 * W + 30 + 32, H + 62, "Secrets encrypted at rest")
    d.node("web", C[0], R[0], "Web app", "Admins and members")
    d.node("guard", C[1], R[0], "Clerk auth guard", "Every route by default")
    d.node("api", C[2], R[0], "NestJS API", "Users, voice accounts")
    d.node("logs", C[3], R[0], "Pino logs", "No headers or bodies")
    d.node("clerk", C[1], R[1], "Clerk", "Org and role lookup")
    d.node("enc", C[2], R[1], "AES-256-GCM", "Encrypt before save")
    d.node("db", C[3], R[1], "MongoDB", "Encrypted API keys")
    d.edge(("web", "r"), ("guard", "l"), flow=True)
    d.edge(("guard", "r"), ("api", "l"), flow=True)
    d.edge(("api", "r"), ("logs", "l"))
    d.edge(("guard", "b"), ("clerk", "t"))
    d.edge(("api", "b"), ("enc", "t"), flow=True)
    d.edge(("enc", "r"), ("db", "l"), flow=True)
    return d


def voicews():
    d = D(
        "System diagram: self-hosted voice loop",
        "The browser captures microphone audio with an AudioWorklet and streams it over a WebSocket to a FastAPI server, "
        "which transcribes it with Whisper. Replies are spoken with Piper and streamed back to the React app.",
    )
    d.zone(C[2] - 16, 18, 2 * W + 30 + 32, R[1] + H + 16 - 18, "Self-hosted, no paid speech APIs")
    d.node("mic", C[0], R[0], "Microphone", "In the browser")
    d.node("wk", C[1], R[0], "AudioWorklet", "16 kHz audio")
    d.node("api", C[2], R[0], "FastAPI", "WebSocket server")
    d.node("wh", C[3], R[0], "Whisper", "Speech to text")
    d.node("ui", C[1], R[1], "React app", "Transcript, playback")
    d.node("piper", C[2], R[1], "Piper", "Text to speech")
    d.edge(("mic", "r"), ("wk", "l"), flow=True)
    d.edge(("wk", "r"), ("api", "l"), flow=True)
    d.edge(("api", "r"), ("wh", "l"), flow=True)
    d.edge(("api", "b"), ("piper", "t"))
    d.edge(("piper", "l"), ("ui", "r"))
    return d


def nftvideo():
    d = D(
        "System diagram: video NFT minting platform",
        "Artwork images are combined with audio into videos by FFmpeg, stored permanently on Arweave and minted "
        "through a Solidity contract. Collectors use a React app backed by a Node.js API on EC2 behind Nginx, with MongoDB.",
    )
    d.node("img", C[0], R[0], "Artwork", "Source images")
    d.node("ff", C[1], R[0], "FFmpeg", "Adds audio, makes video")
    d.node("ar", C[2], R[0], "Arweave", "Permanent storage")
    d.node("sc", C[3], R[0], "Solidity contract", "Mints on Ethereum")
    d.node("web", C[1], R[1], "React app", "Collectors")
    d.node("api", C[2], R[1], "Node.js API", "EC2, Nginx, PM2")
    d.node("db", C[3], R[1], "MongoDB", "Mint records")
    d.edge(("img", "r"), ("ff", "l"), flow=True)
    d.edge(("ff", "r"), ("ar", "l"), flow=True)
    d.edge(("ar", "r"), ("sc", "l"), flow=True)
    d.edge(("web", "r"), ("api", "l"))
    d.edge(("api", "r"), ("db", "l"))
    d.edge(("api", "t"), ("ar", "b"))
    return d


def nftbooks():
    d = D(
        "System diagram: NFT book marketplace",
        "A React Native app talks to a NestJS API with real-time chat. Book files are encrypted and stored on a private "
        "IPFS node, then minted as NFTs on Ethereum. Wallets can be created and recovered from a secret phrase.",
    )
    d.node("app", C[0], R[0], "React Native app", "Readers, authors")
    d.node("api", C[1], R[0], "NestJS API", "REST, WebSocket chat")
    d.node("ipfs", C[2], R[0], "Private IPFS node", "Encrypted books")
    d.node("eth", C[3], R[0], "Ethereum", "NFT minting")
    d.node("wallet", C[0], R[1], "Wallet", "Create, recover")
    d.node("db", C[1], R[1], "MongoDB, Redis", "Data, sessions")
    d.edge(("app", "r"), ("api", "l"), flow=True)
    d.edge(("api", "r"), ("ipfs", "l"), flow=True)
    d.edge(("ipfs", "r"), ("eth", "l"), flow=True)
    d.edge(("app", "b"), ("wallet", "t"))
    d.edge(("api", "b"), ("db", "t"))
    return d


ALL = {
    "investigation": investigation,
    "estimation": estimation,
    "automotive": automotive,
    "ridehailing": ridehailing,
    "voice": voice,
    "petsafety": petsafety,
    "saas": saas,
    "voicews": voicews,
    "nftvideo": nftvideo,
    "nftbooks": nftbooks,
}
