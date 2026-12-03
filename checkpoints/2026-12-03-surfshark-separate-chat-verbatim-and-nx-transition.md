# 2026-12-03 — separate Surfshark exchange and NX transition

Scope: accessible visible dialogue, transcribed in chronological order. This is separate from NX research. Four user screenshots were attached to the first message; their binary image contents are not reproduced in this public repository. Assistant citation references and presentation markup below are retained as available in the chat, not independently verified source links. Earlier research claims are historical statements, not newly validated results. No prior files are replaced.

## Verbatim dialogue

### User
find out which of these surfshark connections have the best cleanip score. look online and everywhere

### Assistant (commentary)
I’ll check Surfshark’s server infrastructure, public IP reputation databases, and whether there are any credible city-by-city comparisons.

### Assistant
I found the exact **CleanIP scoring system** that the MapleStory Classic World community has been discussing, along with recent public records of Surfshark's server IP addresses.

The important distinction is that CleanIP scores individual IP addresses, not VPN cities. Two connections to Surfshark Los Angeles could receive completely different scores because they use different exit IPs.

CleanIP evaluates:
- Previous abuse reports and blacklisting.
- VPN and proxy detection.
- Reputation of neighboring IP addresses.
- Network operator and ASN reputation.
- Residential versus data center classification.

Even an IP without abuse reports can receive a low score simply because it belongs to a recognized commercial VPN network. <Cite refs={["turn997488view0","turn340434search2"]}/>

## 1. Actual CleanIP scores for Surfshark's network providers

I found CleanIP's own statistics for three major network operators associated with Surfshark.

<card gap={3}>
  <caption>Average CleanIP score — higher is better</caption>
  {#each [{name:"M247 Europe",score:39,n:"5,910",vpn:"46.7%"},{name:"Datacamp",score:34,n:"7,850",vpn:"49.6%"},{name:"Cyberzone",score:15,n:"939",vpn:"79.0%"}] as item}
    <box gap={1}>
      <row>
        **{item.name}**
        <spacer/>
        <text weight="medium" tabularNums={true}>{item.score}/100</text>
      </row>
      <box height={12} background="surface-tertiary" radius="sm">
        <box height={12} width={`${item.score}%`} background="#DC6666" radius="sm"/>
      </box>
      <caption>{item.n} sampled IPs · {item.vpn} classified as VPN</caption>
    </box>
  {/each}
</card>

Sources: [M247 statistics](https://cleanip.io/en-US/AS9009), [Datacamp statistics](https://cleanip.io/en-US/AS212238), [Cyberzone statistics](https://cleanip.io/en-US/AS209854). These are network-wide samples, not exclusively Surfshark addresses.

## 2. Research on every connection in your screenshots

I also cross-referenced CleanIP's lowest-scoring IP database with public VPN infrastructure records.

| Surfshark location | Lowest observed local VPN score | Findings |
|---|---:|---|
| Los Angeles | 1/100 | Datacamp |
| San Jose | 1/100 | Matching Surfshark-associated subnet |
| San Francisco | 1/100 | Cyberzone |
| Denver | 1/100 | Datacamp |
| Ashburn | 1/100 | Cyberzone |
| New York | 1/100 | M247 |
| Boston | 1/100 | HostRoyale |
| Dallas | Unknown | Surfshark infrastructure identified |
| Bend | Unknown | Insufficient data |
| Kansas City | Unknown | Insufficient data |
| Salt Lake City | Unknown | Insufficient data |
| Phoenix | Unknown | Insufficient data |
| Chicago | Unknown | Insufficient data |
| Houston | Unknown | Insufficient data |
| Seattle | Unknown | Insufficient data |
| New York Static #1 | Unknown | Fixed shared IP |
| New York Static #2 | Unknown | Fixed shared IP |
| New York Static #3 | Unknown | Fixed shared IP |
| New York Static #4 | Unknown | Fixed shared IP |
| New York Static #5 | Unknown | Fixed shared IP |

<Cite refs={["turn908015view0","turn997488view1","turn340434search2"]}/>

**These are real observed scores, but not necessarily scores of the exact Surfshark exit IPs you would receive.** A city containing a VPN address rated 1 does not mean every server in that city scores 1. Likewise, missing data does not indicate better reputation.

## 3. Regular vs. Static vs. Dedicated IP

| Feature | Regular | Static IP | Dedicated IP |
|---|---|---|---|
| Shared with other customers | Yes | Yes | No |
| IP stays the same | Not guaranteed | Yes | Yes |
| Other users can affect its reputation | Yes | Yes | Less likely |
| Can be identified as a VPN | Yes | Yes | Yes |
| Guaranteed high CleanIP score | No | No | No |

Surfshark explicitly confirms that its ordinary static IP addresses are still shared among customers. Its Dedicated IP product is different, but it is not guaranteed to receive a high CleanIP score. <Cite refs={["turn340434search2","turn340434search4","turn340434search8"]}/>

## 4. IP reputation websites worth checking

| Website | What it measures |
|---|---|
| [CleanIP](https://cleanip.io/en-US) | Overall purity score and letter grade |
| [IPQualityScore](https://www.ipqualityscore.com/ip-reputation-check) | Fraud risk and VPN detection |
| [Scamalytics](https://scamalytics.com/ip) | Fraud risk |
| [AbuseIPDB](https://www.abuseipdb.com/) | Historical abuse reports |
| [IPInfo](https://ipinfo.io/) | Network ownership and IP classification |
| [IPQuery](https://ipquery.io/vpn/surfshark) | Known Surfshark infrastructure |

## 5. Regarding MapleStory Classic World

I found the Reddit post you were referring to. The player reported that their IP was rated C, restarted their modem, received an A+ IP, and subsequently stopped receiving lie detectors. <Cite ref="turn997488view2"/>

However, I found no official confirmation that Nexon uses CleanIP scores in its detection system. Nexon also states that VPN use is not explicitly prohibited, but using one to violate its terms can result in a permanent ban. <Cite ref="turn908015search0"/>

**My conclusion:** There is substantial public evidence that Surfshark uses networks with poor average IP purity scores. There is not enough verified evidence to identify which of your 20 specific connections has the highest score. That requires measuring their actual exit IPs, which I cannot obtain directly from your Surfshark application. I would not pay extra for Dedicated IP solely on the assumption that it will resolve the lie detector issue.

### User
i dont care. tell me which performs the best. give me a location. deep dive and search

### Assistant (commentary)
I’ll look for actual exit-IP samples and independent tests rather than relying on Surfshark’s city labels.

### Assistant
**New York is my first pick for further testing**, based on the public network-reputation data I could verify. It is not a confirmed CleanIP winner.

I cross-referenced Surfshark's infrastructure with CleanIP, IPQuery, Netify and IP2Location.

### What the research supports

| Location | Identified network | Average CleanIP score of network |
|---|---|---:|
| New York | M247 | **39/100** |
| San Jose | Datacamp | 34/100 |
| Los Angeles | Datacamp | 34/100 |
| Denver | Datacamp | 34/100 |
| San Francisco | Cyberzone | 15/100 |
| Ashburn | Cyberzone | 15/100 |
| Dallas | Clouvider | Unverified |
| Bend | Unverified | Unknown |
| Seattle | Unverified | Unknown |
| Kansas City | Unverified | Unknown |
| Salt Lake City | Unverified | Unknown |
| Phoenix | Unverified | Unknown |
| Chicago | Unverified | Unknown |
| Houston | Unverified | Unknown |

<Cite refs={["turn174649view1","turn174649view2","turn174649view3","turn175655view1","turn926100search9"]}/>

These are network-wide averages rather than actual city-specific Surfshark exit-IP scores. Multiple network providers can also operate within each city.

### What I would select

- **For the strongest available reputation evidence:** New York.
- **For geographic proximity to Taiwan:** Seattle, San Jose or Los Angeles.
- **For a verified high CleanIP score:** None of these locations has sufficient public evidence.

I searched for independent city-by-city IP purity tests, but the available benchmarks measure speed and latency rather than IP reputation.

**My pick from your screenshots is regular New York.** That's a low-confidence choice based on the available network data, not a guarantee that it will resolve your MapleStory lie detector problem.

### User
any way to force a certain ip? surfshark connects to i think random one every connection

### Assistant
Yes. Surfshark normally assigns you an IP from its available pool whenever you reconnect to a regular location. However, there are three ways to maintain a consistent IP.

## 1. Static IP — included in your subscription

Your second screenshot actually shows five individual static IP servers.

- New York #1
- New York #2
- New York #3
- New York #4
- New York #5

Each numbered server is designed to give you the same public IP whenever you reconnect. These IPs are still shared with other Surfshark customers. <Cite refs={["turn677033search0","turn677033search10"]}/>

## 2. Disable IP Rotator

In Surfshark on Windows:

**Settings → VPN settings → Rotating IP → Off**

This prevents Surfshark from automatically changing your IP while you're connected. However, reconnecting to a regular server can still assign you a different IP.

## 3. Dedicated IP

This is a separately purchased IP address exclusively assigned to you. It remains consistent across connections. However, it can still be classified as a commercial VPN IP. <Cite refs={["turn677033search8","turn677033search3"]}/>

## 4. Can you force a specific regular server IP?

Surfshark supports manual WireGuard and OpenVPN configurations that can target specific VPN endpoints. However, selecting a specific endpoint does not necessarily guarantee the same public exit IP, because of Surfshark's network architecture.

| Method | Same IP after reconnecting | Additional cost |
|---|---|---|
| Regular connection | No guarantee | Free |
| IP Rotator disabled | No guarantee | Free |
| Static IP | Yes | Free |
| Manual configuration | Not guaranteed | Free |
| Dedicated IP | Yes | Paid |

For consistent connectivity, **Static IP is the simplest option you already have access to.** There is no need to purchase anything additional.

Bear in mind that a consistent IP does not guarantee a better CleanIP score or fewer MapleStory verification prompts.

### User
lets continue our nx anaysis in another chat. save everything ver batum here

## Separate NX continuation index (not verbatim dialogue)
Prewrite main: f0573aa2ea2fa203f0e39925e029c0377d724c06. Resume NX only, excluding this networking exchange from NX analysis. Verify remote main twice; recover AGENTS.md, checkpoints/LATEST.md, checkpoints/2026-11-29-full-repository-resume.md, cash-overlay-v1/NEXT_CHAT_HANDOFF.md, checkpoints/2026-12-01-v27-installed-launcher-new-chat-handoff.md, then newest NX-specific dated archives, manifests, tables and transcript ledgers. Preserve append-only history. Prior NX context to reconcile against actual sources: Black Friday all 50 items, rarity tiers 1%, 1.5%, 2%, 2.5%, 3%, 2-week to 1-month hold; supply and actual sales, equipped counts and slot/class restrictions, discontinued/reissued cosmetics, palette distinctions, original GMS popularity and historical price correlation, meme demand, HeneFM API limits and Cozy pull rates. Resume the last unfinished NX stage rather than duplicating research. No new NX analysis was performed in this chat. No claims that full prior chats or raw screenshots have been recovered. The mandatory handoff files were requested in this turn, but the displayed output was truncated and no full line-by-line continuity audit was completed.
