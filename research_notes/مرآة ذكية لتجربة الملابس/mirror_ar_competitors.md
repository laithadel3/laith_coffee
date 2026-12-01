# Smart-Mirror and AR/AI Clothing Try-On Competitors: iKawn, ZERO10, Remark and Others

Verification date for every fact below: **2026-12-01**. Publication dates are given next to facts where the source shows one.
Source-status tags: **[fetched]** = page loaded and read on 2026-12-01. **[snippet]** = seen only as a search-result snippet; the page was not fetched or returned 403/503. Treat [snippet] facts as lower confidence.
"Claim" = vendor marketing or press release. "Measured" = an independent or third-party measurement. Most numbers in this space are vendor claims; independent measurements are rare.

---

## Q1. iKawn: who are they, which country, what product, how does it work?

### Takeaway
iKawn is **not a Saudi company**. It is **iKawn Inc., incorporated in Delaware, USA**. Its founder and CEO is Vineet Jaydeo (Sawant). Kiosk delivery and servicing cover **India and the UAE**, and its merchant app launched **invite-only in Singapore**. It sells "iKawn Mirror", a **live, camera-feed, generative-AI-style try-on** (not 3D AR overlay) offered as a browser SDK/API, an app and kiosks. It publishes prices ($0.008/s API; $25–$199/month plans). It does **not** publish its model, fps, latency, resolution or hardware specs.

### Cited Findings

#### iKawn: 16-criteria profile
| # | Criterion | Finding | Source |
|---|---|---|---|
| 1 | Country / HQ / parent | "iKawn Inc.", "Incorporated in USA", 8 The Green, Suite B, Dover, Kent, Delaware 19901. No parent company named. Founder & CEO Vineet Jaydeo ("also known as Vineet Sawant"); llms.txt gives "Vineet Jaydeo Sawant". Founding date not stated. Kiosk delivery/installation/servicing: India and UAE. Mirror for Business: "launched in Singapore", invite-only. Software serves customers globally. NVIDIA Inception member (the company says this is membership, not a partnership). | [About, fetched](https://ikawn.com/about/); [llms.txt, fetched](https://ikawn.com/llms.txt) |
| 2 | Technology | Claim: "realistic, real-time interactive AI virtual try-on" on a **live camera feed**; the preview "updates during the live camera session" as the shopper turns, moves and switches products. The company sets itself apart from (a) static images generated from uploaded photos, (b) prerecorded video and (c) "asset-based AR" that "positions prepared digital products using tracking". It does **not** say whether it uses diffusion, 3D or another generative method. | [Real-time page, fetched](https://ikawn.com/mirror/real-time-virtual-try-on/); [llms.txt](https://ikawn.com/llms.txt) |
| 3 | AI model | **Unconfirmed / not disclosed.** Decart "Lucy VTON" appears on iKawn's site only as a **competitor** it benchmarks prices against, not as a model it says it uses. | [Decart-alternatives page, fetched; "Sources checked 22 November 2026"](https://ikawn.com/decart-alternatives/) |
| 4 | In-house or third-party | Unconfirmed. | same as above |
| 5 | Live video vs image/recorded | Claim: live camera session (live video). Caveat on iKawn's own site: "Website videos demonstrate an experience" and are not live sessions. Sessions are capped at **20 seconds** per live try-on. | [Real-time page](https://ikawn.com/mirror/real-time-virtual-try-on/); [Pricing, fetched](https://ikawn.com/mirror/pricing/) |
| 6 | fps | Not published. | [Real-time page](https://ikawn.com/mirror/real-time-virtual-try-on/) |
| 7 | Latency | Not published. iKawn says: "No fixed latency or zero-delay guarantee is made here." | [Real-time page](https://ikawn.com/mirror/real-time-virtual-try-on/) |
| 8 | Resolution / garment detail | Not published. | [Decart-alternatives](https://ikawn.com/decart-alternatives/) (the only resolution figure there, 720p, refers to Decart) |
| 9 | Garments from photos only? | Implied but **not explicitly confirmed**: "Suitability depends on the category, product images and intended experience". The demo covers "What product images you need to prepare". The merchant plans include "catalog refresh"/"imports". | [Mirror page, fetched](https://ikawn.com/mirror/); [Pricing](https://ikawn.com/mirror/pricing/) |
| 10 | 3D models required? | Not stated. The company presents its approach as unlike asset-based AR, which suggests no 3D assets are needed (inference). | [Real-time page](https://ikawn.com/mirror/real-time-virtual-try-on/) |
| 11 | Hardware | Runs on web, iOS/Android, merchant tablets ("Merchant-supplied tablets can be used where suitable"), and kiosks. Kiosk specs are not published: "Illustrative kiosk configuration. Hardware and location requirements are agreed for each deployment". Quotes cover "display, camera and enclosure decisions" and "power/network". | [Kiosk page, fetched](https://ikawn.com/mirror/virtual-try-on-kiosk/); [Pricing](https://ikawn.com/mirror/pricing/) |
| 12 | Cost | **API:** USD $0.008 per billable second ($0.48/min), prepaid from $10. Volume tiers: $0.007/s from $100; $0.006/s from $500; $0.0055/s from $2,000; $0.005/s from $3,500. New verified developer accounts get 300 free seconds. **Merchant app:** Starter $25/mo (150 live try-ons, 50 live min, 1 device); Growth $75/mo (450, 150 min, 3 devices); Pro $199/mo (1,200, 400 min, 6 devices); Enterprise custom. Allowances do not roll over. **Hardware/kiosk/installation:** quoted per project, no public price. | [Pricing](https://ikawn.com/mirror/pricing/); [llms.txt](https://ikawn.com/llms.txt) |
| 13 | API / SDK | Yes. Self-service signup at platform.ikawn.com with API keys. The current SDK "targets browsers"; native integrations are custom work. Public docs: "Quickstart, browser SDK and API reference". The Shopify app is "on staging", not public. | [llms.txt](https://ikawn.com/llms.txt); [Decart-alternatives](https://ikawn.com/decart-alternatives/) |
| 14 | Commercial terms | API credits are separate from subscriptions. Metering counts "server-observed active session time", and "connected idle time can count". Recording, customer profiles and expanded insights are "in development". Privacy and retention are set by the privacy policy and customer agreement; demo and paid-session recording terms differ. Selected businesses may get 10 free try-ons. | [llms.txt](https://ikawn.com/llms.txt) |
| 15 | Offline | Not stated. iKawn warns not to infer "local-only processing or zero retention", which points to cloud processing (inference). | [llms.txt](https://ikawn.com/llms.txt) |
| 16 | Strengths / weaknesses | **Strengths:** transparent public per-second pricing that is low against Decart's list price ($0.008/s vs $0.02/s); browser SDK; many categories (apparel, wigs, eyewear, jewellery, shoes, watches); kiosk service in UAE and India. **Weaknesses:** no published model, fps, latency or resolution; 20-second session cap; no named customers or dated deployments; Shopify app not launched; iKawn itself says it is "not exact sizing or physical fit prediction"; the website discloses that its demo videos are not live sessions. | [llms.txt](https://ikawn.com/llms.txt); [Mirror page](https://ikawn.com/mirror/); [Real-time page](https://ikawn.com/mirror/real-time-virtual-try-on/) |

#### Other iKawn facts
- Product Hunt describes iKawn as an "AI powered eCommerce OS" for personalizing product creatives. The try-on mirror looks like a later pivot or second product line. — [Product Hunt, snippet](https://www.producthunt.com/products/ikawn)
- A Peerlist project page describes iKawn Mirror for wigs, hairstyles and hair colours on web, phones, tablets at the styling chair, and in-store kiosks, "also apparel and headwear". — [Peerlist, snippet; fetch returned 403](https://peerlist.io/vineetjaydeo/project/ikawn-mirror)
- Partner programmes listed: NVIDIA Inception, AWS, OVHcloud Startup Program, E2B for Startups, Stripe, ElevenLabs Grants. — [About](https://ikawn.com/about/)

### Inferences
- iKawn describes a live camera feed that is re-rendered by AI (not asset-based AR), bills per second of session time, and benchmarks itself directly against Decart's real-time VTON API. This pattern is consistent with a **cloud-GPU, generative real-time video model**. It is unknown whether that model is in-house or a third-party or open model. Treat as **unconfirmed**.
- Per-try-on cost at list price: 20 s × $0.008 = $0.16 (API), or about $0.17 per try-on on the Starter plan ($25/150).
- The site's content is dense and dated late November 2026 (pages say "Sources checked 22 November 2026"). This is a very young or early-access product. There is no third-party press coverage of iKawn deployments.
- The "Saudi/Arab" impression probably comes from the UAE kiosk coverage (and possibly the name). The legal entity is US (Delaware) and the founder appears to be Indian-linked (India kiosk coverage). The founder's location is not confirmed.

### Gaps
- No independent review, measured fps or latency, or named retail customer found for iKawn.
- Founding year, team size, funding: not found.
- Underlying model architecture and provider: not disclosed.
- Kiosk hardware bill of materials and price: quote-only.

---

## Q2. ZERO10: AR fashion platform, AR mirror and store installations, technology, SDK pricing, HQ/ownership

### Takeaway
ZERO10 (founded 2020, CEO and co-founder George Yashin) makes **real-time 3D AR try-on**: 3D body tracking, real-time segmentation, cloth simulation and PBR rendering on **pre-made 3D garment models**. It runs on its own **AR Mirror** and in an iOS SDK. It ran high-profile in-store mirror installations in 2023–2024 (Tommy Hilfiger, Coach, JD Sports/Nike, Macy's x Disney, UGG). HQ is **disputed** (Limassol, Cyprus vs New York). No pricing is published ("more like an offer for big companies"). I found **no 2025–2026 news**.

### Cited Findings

#### ZERO10: 16-criteria profile
| # | Criterion | Finding | Source |
|---|---|---|---|
| 1 | Country / HQ / parent | Founded 2020 (as an iOS digital/AR try-on app); co-founder and CEO George Yashin; ~50 employees (May 2024). HQ **conflicting**: VCBacked says Limassol, Cyprus; CB Insights says 155 East 56th St, New York. No parent company found. In 2024 it targeted the Middle East with Dubai as primary focus. | [Retail Brew, 2024-05-17, fetched](https://www.retailbrew.com/stories/2024/05/17/how-zero10-plans-to-expand-its-fashion-ar-tech-to-independent-retailers); [VCBacked, snippet](https://www.vcbacked.co/company/zero10); [CB Insights, snippet](https://www.cbinsights.com/company/zero10); [The National, 2024-05-17, fetched](https://www.thenationalnews.com/future/technology/2024/05/17/revolutionising-retail-smart-mirrors-provide-a-glimpse-of-future-shopping/) |
| 2 | Technology | Computer vision plus computer graphics: **3D body tracking, real-time multi-class segmentation, cloth simulation, pose estimation (2D joint localization and depth estimation), physically based rendering (PBR) and custom shaders (e.g., fur)**. Digital clothing is fitted to 3D body models in sizes S–XL. Generative AI: a "research feature" tested an AI try-on from one garment photo plus a selfie (date uncertain). | [Retail Insight Network via Yahoo, 2024-07-02, fetched](https://finance.yahoo.com/news/zero10-george-yashin-ar-shaping-083623838.html); [WWD, snippet; paywall redirect](https://wwd.com/business-news/technology/zero10-generative-ai-virtual-fashion-try-on-web-widget-1236028214/) |
| 3 | AI model | Proprietary CV models; names not disclosed. The SDK downloads "Computer Vision models" at startup ("takes up to 5 seconds with a stable internet connection"). | [GitHub SDK, fetched](https://github.com/zero10-app/zero10-sdk) |
| 4 | In-house or third-party | Claimed proprietary ("two years" building "proprietary technology", 2023). | [Mixed News, 2023-03-24, fetched](https://mixed-news.com/en/try-on-clothes-with-ar-effects-at-hilfiger/) |
| 5 | Live video vs image | **Live real-time AR** in the mirror and the SDK. The SDK also offers "photo virtual try-on". | [GitHub SDK](https://github.com/zero10-app/zero10-sdk); [Yahoo/RIN](https://finance.yahoo.com/news/zero10-george-yashin-ar-shaping-083623838.html) |
| 6 | fps | Not published. | — |
| 7 | Latency | Not published. | — |
| 8 | Resolution / detail | Not published. Press calls the try-ons "photorealistic"; some garments carry AR-only animated effects. | [Mixed News](https://mixed-news.com/en/try-on-clothes-with-ar-effects-at-hilfiger/); [XR Today, snippet](https://www.xrtoday.com/?p=45084) |
| 9 | Garments from photos only? | Not for the AR mirror/SDK. A gen-AI photo-based feature was only in research/beta. | [WWD, snippet](https://wwd.com/business-news/technology/zero10-generative-ai-virtual-fashion-try-on-web-widget-1236028214/) |
| 10 | 3D models required? | **Yes.** SDK: garments are 3D models. "We'll help you to develop the 3D models of your garments." The demo includes "10 demo garments". | [GitHub SDK](https://github.com/zero10-app/zero10-sdk) |
| 11 | Hardware | "AR Mirror" (no published screen, camera or PC specs). The AR Store concept (VivaTech, June 2023) is ≤2 m² with an AR Mirror, iPad stand, statistics screen and storage. JD Sports installs paired the mirror with a large LED video wall. | [Retail TechInnovation Hub, 2023-06-14, fetched](https://retailtechinnovationhub.com/home/2023/6/14/zero10-looks-to-rethink-the-future-of-retail-with-augmented-reality-powered-store-concept); [Sixteen:Nine/invidis, 2023-08-04, fetched](https://invidis.com/sixteen-nine/2023/08/04/jd-sports-pairs-ar-virtual-try-on-solution-with-big-video-wall-in-two-us-stores/) |
| 12 | Cost | Not published. CEO (2024): the solution is "more like an offer for big companies", costs relatively high. ZERO10 planned low-margin offers for small brands and preferred year-long store-window contracts over one-week projects. | [Retail Brew, 2024-05-17](https://www.retailbrew.com/stories/2024/05/17/how-zero10-plans-to-expand-its-fashion-ar-tech-to-independent-retailers) |
| 13 | API / SDK | iOS SDK (Swift Package Manager or xcframework); trial API key and demo garments for internal testing only. Production: "send us a message hi@zero10.app". No Android SDK in the repo. A web widget was announced. | [GitHub SDK](https://github.com/zero10-app/zero10-sdk); [WWD, snippet](https://wwd.com/business-news/technology/zero10-generative-ai-virtual-fashion-try-on-web-widget-1236028214/) |
| 14 | Commercial terms | Production key on request; no license text in the repo; no public pricing. | [GitHub SDK](https://github.com/zero10-app/zero10-sdk) |
| 15 | Offline | Unconfirmed. The SDK needs internet to download CV models and fetch garment collections at runtime. | [GitHub SDK](https://github.com/zero10-app/zero10-sdk) |
| 16 | Strengths / weaknesses | **Strengths:** the most-documented in-store AR mirror track record among the three named companies; true real-time body tracking and cloth simulation; marquee brands (Coach, Tommy Hilfiger, Nike/JD Sports, Macy's/Disney, UGG, Warner Bros). **Weaknesses:** every garment needs a 3D model; enterprise-priced; iOS-only SDK; no published performance specs; HQ ambiguity; no 2025–2026 activity found. | [Retail Brew](https://www.retailbrew.com/stories/2024/05/17/how-zero10-plans-to-expand-its-fashion-ar-tech-to-independent-retailers); [The National](https://www.thenationalnews.com/future/technology/2024/05/17/revolutionising-retail-smart-mirrors-provide-a-glimpse-of-future-shopping/) |

#### Dated ZERO10 deployments
- **Tommy Hilfiger x Shawn Mendes** (published 2023-03-24; running "until at least April 16"): AR mirrors in London (Regent St), Berlin (Kurfürstendamm), Milan (Piazza Oberdan). 10 of 28 garments digitized; 3 with AR-only effects. — [Mixed News, fetched](https://mixed-news.com/en/try-on-clothes-with-ar-effects-at-hilfiger/)
- **Coach SoHo NYC** (May 2023), AR mirror for the Tabby bag. — [FashionUnited NZ, snippet](https://fashionunited.nz/news/retail/coach-unveils-interactive-ar-experience-at-new-york-store/2023050827086); [The National](https://www.thenationalnews.com/future/technology/2024/05/17/revolutionising-retail-smart-mirrors-provide-a-glimpse-of-future-shopping/); Fast Company article exists but returned 403: [link](https://www.fastcompany.com/90896757/coachs-ar-mirror-might-be-a-marketing-stunt-but-its-also-the-future-of-retail)
- **AR Store concept**, VivaTech Paris, 14–17 June 2023. — [Retail TechInnovation Hub](https://retailtechinnovationhub.com/home/2023/6/14/zero10-looks-to-rethink-the-future-of-retail-with-augmented-reality-powered-store-concept)
- **JD Sports / Nike** (2023-08-04): New York Times Square and Chicago State Street; mirror plus LED wall. — [Sixteen:Nine/invidis](https://invidis.com/sixteen-nine/2023/08/04/jd-sports-pairs-ar-virtual-try-on-solution-with-big-video-wall-in-two-us-stores/); 18 Nike items per [Decrypt, snippet](https://decrypt.co/151310/zero10-and-jd-sports-offer-virtual-try-on-of-nike-apparel-at-irl-stores)
- **Macy's x Disney**: two-month pilot started 2023, extended twice, ran to end of May 2024. — [The National](https://www.thenationalnews.com/future/technology/2024/05/17/revolutionising-retail-smart-mirrors-provide-a-glimpse-of-future-shopping/)
- **UGG NYC flagship** pop-up AR mirror. — [Retail Dive, snippet](https://www.retaildive.com/news/ugg-introduces-pop-up-ar-mirror-at-nyc-flagship/697722)
- A Brussels company, Mirror Experience (AR EXPERIENCE SRL), has a page titled "Zero10 AR Mirror Cloth Try-On" with a Tommy Hilfiger image labelled Zero10. The page body is generic and does not state a relationship. Its own prices: AR mirror rental "starts at $900/day"; "Standard solutions start around $5,000–$10,000"; it recommends a 55-inch display for full-body tracking and a Mac Mini plus pro webcam for permanent installs. — [Mirror Experience, fetched](https://mirror-experience.com/zero10-ar-mirror-cloth-try-on/)

### Inferences
- ZERO10's approach (3D assets plus body tracking plus cloth sim) gives deterministic, low-latency, on-device-capable rendering. But it scales poorly to large catalogs, because each SKU needs 3D modelling.
- The lack of any 2025–2026 coverage may mean reduced activity, a pivot, or simply less PR. Its status is **unconfirmed as of 2026-12-01**.
- The Mirror Experience prices are a third-party benchmark for AR-mirror hardware rental and purchase, not ZERO10 prices.

### Gaps
- Official ZERO10 website (zero10.ar / zero10.app) is JavaScript-rendered and returned no readable content. Mirror specs, pricing and current product list are not verified.
- Co-founder name(s) other than Yashin, total funding ($1.5M per CB Insights vs $4.3M per VCBacked; both [snippet]) and legal entity are unresolved.
- No published fps, latency or resolution.

---

## Q3. Remark AI: which company, and does it have a try-on or mirror product?

### Takeaway
"Remark AI" refers to **Remark (remark.ai)**, a **Boston, MA** AI commerce platform for luxury fashion brands (CEO and co-founder Theo Satloff; Stripe is an investor). On **2026-08-20** it launched an **online, browser-based "real-time virtual try-on"** on brands' product pages. It claims full-HD, real-time frame rates and garments that move as the shopper moves. It has **no physical smart mirror**. It should not be confused with **Remark Holdings (NASDAQ: MARK) / KanKan AI**, a Chengdu-linked smart-retail and surveillance AI company with no try-on mirror found.

### Cited Findings

#### Remark (remark.ai): 16-criteria profile
| # | Criterion | Finding | Source |
|---|---|---|---|
| 1 | Country / HQ / parent | "headquartered in Boston, MA". PR Newswire dateline New York, 2026-08-20. CEO and co-founder Theo Satloff. Investors include Stripe. No parent. | [Fashion Trendsetter, 2026-08-26, fetched](https://www.fashiontrendsetter.com/v2/2026/08/26/remark-launches-real-time-virtual-try-on-that-moves-as-you-move/); [PR via Yahoo, 2026-08-20, fetched](https://finance.yahoo.com/technology/ai/articles/remark-launches-real-time-virtual-130700270.html); [Retail Insider, 2026-09-22, fetched](https://retail-insider.com/retail-insider/2026/09/ai-virtual-try-on-could-transform-fashion-e-commerce-beyond-static-product-photos/) |
| 2 | Technology | Claim: renders "the actual garment on the shopper's moving body"; "clothes are not stickers and people are not mannequins". The underlying technique (generative video vs 3D) is **not disclosed**. Brands control presentation "down to the drape of the fabric". Bundled with an AI stylist chat ("Camille") and clienteling, returns and recommendations modules. | [PR via Yahoo](https://finance.yahoo.com/technology/ai/articles/remark-launches-real-time-virtual-130700270.html); [remark.ai, fetched](https://remark.ai/) |
| 3 | AI model | Not disclosed. | — |
| 4 | In-house or third-party | Not disclosed ("We built the first try-on…", a company claim). | [PR via Yahoo](https://finance.yahoo.com/technology/ai/articles/remark-launches-real-time-virtual-130700270.html) |
| 5 | Live video vs image | Claim: "click to try on live", rendering continues "as they move". **Whether it uses a live webcam feed or generates a motion video of the shopper is not explicitly stated.** | [Fashion Trendsetter](https://www.fashiontrendsetter.com/v2/2026/08/26/remark-launches-real-time-virtual-try-on-that-moves-as-you-move/) |
| 6 | fps | Claim: "real-time frame rates" (no number). | [PR via Yahoo](https://finance.yahoo.com/technology/ai/articles/remark-launches-real-time-virtual-130700270.html) |
| 7 | Latency | "instantly" (no number). | same |
| 8 | Resolution | Claim: "full HD". | same |
| 9 | Garments from photos? | Renders are "built from the brand's own imagery and product data". The exact inputs are not specified. | [Fashion Trendsetter](https://www.fashiontrendsetter.com/v2/2026/08/26/remark-launches-real-time-virtual-try-on-that-moves-as-you-move/) |
| 10 | 3D required? | Not stated. | — |
| 11 | Hardware | None. Web product page, "no app or downloads required". | same |
| 12 | Cost | Not published ("Request access", "Request a private demo"). | [remark.ai](https://remark.ai/) |
| 13 | API / SDK | Not published. An "Integrations" page exists. | [remark.ai](https://remark.ai/) |
| 14 | Commercial terms | Not published. Enterprise sales to brands (70+ brands incl. Ariat, J.McLaughlin, Veronica Beard). Rollout through fall 2026. | [PR via Yahoo](https://finance.yahoo.com/technology/ai/articles/remark-launches-real-time-virtual-130700270.html) |
| 15 | Offline | No (web/cloud service; inference from web-only delivery). | — |
| 16 | Strengths / weaknesses | **Strengths:** motion-aware try-on claim; embedded in a luxury AI-commerce stack; claimed beta results of "9 to 16% incremental revenue lift" (company claim). Its site also claims 99% CSAT, 20% conversion lift and 9% revenue lift (unsourced). **Weaknesses:** no technical disclosure, no in-store or mirror product, no pricing, no independent verification. | [Retail Insider](https://retail-insider.com/retail-insider/2026/09/ai-virtual-try-on-could-transform-fashion-e-commerce-beyond-static-product-photos/); [remark.ai](https://remark.ai/) |

#### Remark Holdings (to rule out)
- Remark Holdings' KanKan unit sold AI smart-retail tools (e.g., "KanKan Smart Eyes for Retail" SaaS, 2018), facial-recognition supermarket systems (CP Lotus) and edge "Smart Box" hardware (S series up to 8 video streams). **No virtual try-on mirror product found.** — [PR Newswire 2018, snippet](https://prnewswire.com/news-releases/remark-holdings-commences-roll-out-of-ai-driven-retail-solution-in-china-and-southeast-asia-300659775.html); [KanKan Smart Box PR, snippet](https://prnewswire.com/news-releases/kankan-ai-announces-the-release-of-its-s-and-t-series-smart-boxes-301189522.html)

### Inferences
- Remark's motion claim ("drape", "as they move", full HD, real-time frame rates) built from 2D brand imagery points to a **generative video model**, not 3D assets. This is unconfirmed. Remark may license a third-party real-time model (Decart's Lucy VTON is a commercially available option) or build its own. No evidence either way.
- For an in-store smart mirror comparison, Remark is an **online-only competitor**. It belongs in the table as "e-commerce real-time AI try-on, no hardware".

### Gaps
- Whether Remark uses the shopper's live webcam or a short uploaded clip or photo is not stated in any source found.
- No fps, latency, pricing or API documentation.
- Dealroom feed item confirms the launch but was not fetched: [Dealroom, snippet](https://app.dealroom.co/news/feed/remark-launches-real-time-virtual-try-on-with-garments-that-move-as-you-move).

---

## Q4. Other leading smart-mirror / AR / AI fitting-room companies, and which are more advanced

### Takeaway
Verified companies, grouped by approach:
- **Live real-time generative video (most advanced):** **Decart (Israel)**. It has the only fully documented, public, self-serve real-time VTON API, with published price, resolution and SDKs plus an independent fps measurement.
- **Mature real-time 3D AR:** **Snap (Lens Studio Clothing Try-On + Camera Kit + 2023 AR Mirrors)**, ZERO10, **FXGear FXMirror (Korea)**, **MemoMi (US)**, **Kivisense (China)**.
- **Hybrid mirrors (AR live plus gen-AI stills):** **DRESSX Mirror (US)**.
- **Photo-based gen-AI try-on (not live video):** **Perfect Corp/YouCam**, **PointAI**, **Vyu AI**, **3DLOOK**.

I found **no verified Saudi or Arab-founded smart-mirror try-on startup**.

### Cited Findings

#### Decart (Lucy VTON real-time): the strongest "more advanced" candidate for live generative try-on
| # | Criterion | Finding | Source |
|---|---|---|---|
| 1 | Country / parent | Israeli AI lab, Decart.AI, Inc. Founders Dean Leitersdorf (CEO) and Moshe Shalev (CPO). Raised $100M at $3.1B valuation (Aug 2025) and $300M at ~$4B (May 2026, led by Radical Ventures; Nvidia participated; Amazon a strategic customer). | [Fortune, 2025-08-07, snippet](https://fortune.com/2025/08/07/exclusive-decart-raises-100-million-at-a-3-1-billion-valuation-chasing-the-future-of-real-time-creative-ai/); [SiliconANGLE, 2026-05-18, snippet](https://siliconangle.com/2026/05/18/decart-raises-300m-ai-optimization-software-world-models/); [Globes, snippet](https://en.globes.co.il/en/article-1001543260); [TechCrunch 2024-12-19, snippet](https://techcrunch.com/2024/12/19/decart-adds-another-32m-at-a-500m-valuation) |
| 2 | Technology | Real-time generative video-to-video model that re-renders the live camera stream with the garment. Inputs: **text prompt + garment reference image**. Also a batch (recorded video) API. | [Decart VTON docs, fetched](https://docs.platform.decart.ai/models/realtime/virtual-try-on) |
| 3 | AI model | `lucy-vton-3.6` (`lucy-vton-latest`); `lucy-vton-3.5` also available. | same |
| 4 | In-house / third-party | In-house (Decart's own model). | same |
| 5 | Live vs recorded | **True live video** via WebRTC (also raw WebSocket `wss://api.decart.ai/v1/stream`). Separate batch mode for recorded MP4 (≤200 MB). | same |
| 6 | fps | Docs show 30 fps only as the LiveKit publisher max, not a per-model output figure. **Measured (third-party, 2026-08-07, Apple M2 client):** "~17 fps observed, below the model's nominal 30"; 175 frames in a 12 s run. | [Android realtime docs, fetched](https://docs.platform.decart.ai/sdks/android-realtime); [ribincao/virtual-tryon-desktop README, fetched](https://github.com/ribincao/virtual-tryon-desktop) |
| 7 | Latency | No number published: "minimal latency". Fast mode gives "lower latency and higher throughput". Third-party measured connect time is 2.8–3.8 s; camera-to-display latency was not reported. Decart provides a `debugQuality` tool to "measure the real camera→display latency". | [VTON docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on); [Android docs](https://docs.platform.decart.ai/sdks/android-realtime); [GitHub test](https://github.com/ribincao/virtual-tryon-desktop) |
| 8 | Resolution / detail | Capture 1280×720; output 720p default, "Opt into 1080p output from supported models". **Conflict:** the third-party client reported the model as "1088×624 @ 30 fps". The same tester noted "Fit and fine detail are inferred, not measured". | [Android docs](https://docs.platform.decart.ai/sdks/android-realtime); [Pricing](https://docs.platform.decart.ai/getting-started/pricing); [GitHub test](https://github.com/ribincao/virtual-tryon-desktop) |
| 9 | Garments from photos only? | **Yes.** Garment image JPEG/PNG/WebP, "At least 512×512 pixels", clean shots on plain backgrounds recommended. Images of a person wearing the garment "may need extraction first". | [VTON docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on) |
| 10 | 3D required? | No. | same |
| 11 | Hardware | Client needs only a camera plus browser or app. Inference runs on Decart's cloud GPUs. | [GitHub test](https://github.com/ribincao/virtual-tryon-desktop) |
| 12 | Cost | Lucy VTON 3.6/3.5 real-time: **$0.02/s standard, $0.04/s fast mode** (720p), pay-as-you-go, no minimum. Free credits for new accounts. Volume pricing via contact@decart.ai. | [Decart pricing, fetched](https://docs.platform.decart.ai/getting-started/pricing) |
| 13 | API / SDK | JavaScript (`@decartai/sdk`), Python, Android (Kotlin), Swift, raw WebSocket. | [VTON docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on) |
| 14 | Commercial terms | Output carries a **watermark**. Removal requires a Decart application process, and the AUP forbids stripping it (per the third-party README). Client tokens expire 60 s after minting. | [GitHub test](https://github.com/ribincao/virtual-tryon-desktop); [VTON docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on) |
| 15 | Offline | No (cloud WebRTC). | [VTON docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on) |
| 16 | Strengths / weaknesses | **Strengths:** true live generative try-on from a single garment photo; public self-serve API and SDKs; well funded. **Weaknesses:** cloud-only; measured fps below nominal; resolution about 720p; watermark; per-second cost (about $1.20/min standard) is 2.5× iKawn's list rate; fit is not physically simulated. | sources above |

#### Snap Inc. (US): Lens Studio Clothing Try-On, Camera Kit, AR Mirrors
- **AR Mirrors** announced 2023-04-19. A unit was in a Men's Wearhouse store (prom and wedding season); Nike was the "first pilot tester last fall" (2022); Coca-Cola built a gesture-controlled AR vending-machine prototype. Hardware specs and pricing were not given. — [TechCrunch, 2023-04-19, fetched](https://techcrunch.com/2023/04/19/snapchats-ar-technology-comes-to-the-real-world-with-ar-mirrors/)
- **Live Garment Transfer** (2023): retailers "upload 3D assets in Lens Studio"; it "applies a 3D animated garment on top of what users are wearing in real time". This means **3D models are required**. — [TechCrunch](https://techcrunch.com/2023/04/19/snapchats-ar-technology-comes-to-the-real-world-with-ar-mirrors/)
- **2026 tooling:** Lens Studio has a "purpose-built Clothing Try-On feature utilizing 3D Body Mesh and Body Tracking" and a "Cloth Simulation component" so garments "drape and move naturally". **Camera Kit** is "the official SDK for embedding Lens experiences into iOS, Android, and web apps". Lens Studio is free. Camera Kit pricing and licensing terms are **not published** on that page. No fps or latency numbers. — [Snap AR blog, 2026-04-27, fetched](https://ar.snap.com/blog/ar-virtual-try-on-ecommerce-lens-studio)
- In Saudi Arabia, Snap's "Tasawar" exhibition included a mirror for trying on digital pieces from Saudi designer Hindamme (showcase, not a commercial product). — [Arab News, snippet](https://www.arabnews.com/node/2177376/amp)

#### DRESSX (US; legal entity "More Dash Inc. dba DRESSX"): DRESSX Mirror / AR Mirror
- "DRESSX Mirror supports both AR try-on for real garments and AI-generated outfit visualization". "The AI renders the garment or look onto their reflection in real time", and shoppers see it "within seconds". Hardware is a "human-sized interactive screen", plug-and-play, managed by DRESSX. No specs or prices published. Article byline 2026-06-03. — [DRESSX news, fetched](https://dressx.com/news/how-dressx-mirror-is-transforming-virtual-try-on-in-physical-retail)
- The enterprise AR Mirror page says guests "try AR looks in real time", save photos and videos to phone or email, and the screen "can be branded". Garment onboarding and pricing are not stated. — [DRESSX enterprise, fetched](https://enterprise.dressx.com/dressx_ar_mirror)
- Deployment: Governors Ball, NYC, 2026-06-05, styling 300 Depop items. A Coach activation generated **an image** of guests wearing the look. — [Retail TechInnovation Hub, 2026-06-07, snippet](https://retailtechinnovationhub.com/home/2026/6/7/dressx-teams-with-depop-on-series-of-ai-powered-resale-styling-and-virtual-try-on-activations)
- Online Shopify try-on app listed at $19.99/month (not the mirror). — [Shopify App Store, snippet](https://apps.shopify.com/dressx-tryon)

#### Perfect Corp. (YouCam), clothes try-on is photo-based
- 2025-05-23: GenAI Clothes Virtual Try-On, "just one photo", results "in seconds", in YouCam Makeup app, YouCam Online Editor and API. — [BusinessWire, snippet; fetch returned 403](https://businesswire.com/news/home/20250523976398/en/Available-Now---Perfect-Corp.-Debuts-New-GenAI-Clothes-Virtual-Try-On-for-Brand-and-Retailer-Websites-Apps-and-API)
- 2026-01-15: nine new Fashion APIs (watches, bracelets, rings, earrings, necklaces, scarves, hats, shoes, bags) joining existing Clothes and Fabric APIs. — [BusinessWire, snippet](https://secure.businesswire.com/news/home/20260115898437/en/Perfect-Corp.-Unveils-Range-of-New-Modular-APIs-to-Power-Next-Generation-of-Fashion-Virtual-Try-On-Experiences-Powered-by-Generative-AI)
- No evidence found of live-camera **clothing** try-on. Live AR is offered for accessories (scarves, bags, shoes, hats).

#### MemoMi (US, Silicon Valley; offices Paris and Tokyo): Memory Mirror
- Smart mirror platform for eyewear, makeup and apparel. AR plus AI; "real-time 3D renderings" overlaid on the reflection. Claimed in "over one thousand retail locations" (North America, Europe, Asia). Partners named: Walmart, Neiman Marcus, Sephora, L'Oréal, Visionworks. Pricing not mentioned. Article dated 2025-10-06; reads as vendor-sourced. — [RetailBoss, fetched](https://retailboss.co/memomi-smart-mirrors-now-in-over-1000-stores-as-ai-virtual-try-on-reduces-return-rates)
- HQ Silicon Valley with Paris and Tokyo offices. — [memomi.co/about, snippet](https://memomi.co/about)
- Classic MemoMi "Memory Mirror" records try-on sessions for side-by-side comparison (recorded video, not garment overlay). — [Tom's Guide, snippet](https://www.tomsguide.com/uk/us/memomi-memory-mirror,news-21486.html)

#### FXGear (South Korea): FXMirror
- HQ: 5F, 818 Seolleung-ro, Gangnam-gu, Seoul; US branch Gold River, CA. FXMirror is "an augmented reality fitting solution for offline stores". The company also makes Qualoth cloth-simulation VFX software. Website footer shows © 2021, so current activity is unconfirmed. — [fxgear.net, fetched](https://www.fxgear.net/)
- Launched ~2015 (PRWeb Feb 2015, "First Ever Truly Virtual Fitting Room"). Sensors: Microsoft Kinect cameras / infrared + RGB cameras. 3D body and skeleton recreated from height, weight and feature points. 2019 added physics-based S/M/L size fitting. Price **S$45,000** (Straits Times via Vulcan Post, older). — [PRWeb, snippet](https://www.prweb.com/releases/2015/02/prweb12490284.htm); [CGPress, snippet](https://cgpress.org/archives/fx-magic-mirror.html); [Fashnerd 2019, snippet](https://fashnerd.com/?p=27801); [Vulcan Post, snippet](https://vulcanpost.com/550031/singapore-bridal-virtual-fitting-room-la-belle-couture)

#### Kivisense (China): AR try-on including a clothing "magic mirror"
- Self-described "self-innovated" AR clothing try-on for Web, WeChat Mini-program, Shopify and "offline boutique stores". Body tracking designed for low compute on mobile. Magic-mirror demo for ready-to-wear. Exhibited at CIIE Shanghai, Nov 2023. Jewellery mirror for Pomellato. All self-reported. — [Kivisense blog, snippet](https://tryon.kivisense.com/blog/?p=1768); [kivisense.com, snippet](https://www.kivisense.com/)

#### PointAI (markets India, Japan, Korea, US), physics plus gen-AI image try-on
- Claims physics-based simulation combined with deep learning trained on 200,000+ body-type variations; render "under 1 second" at ~1/100th of the per-render cost of generative alternatives (paid press release, Aug 2026). — [Khaleej Times KT Network, snippet](https://www.khaleejtimes.com/kt-network/pointai-launches-physics-based-virtual-try-on-technology-for-fashion-commerce)
- Headline: PointAI, "AI partner to Aditya Birla Fashion", eyes rollout of "one-second virtual try-on" across ABFRL stores. — [ThePrint/ANI, snippet](https://theprint.in/ani-press-releases/pointai-ai-partner-to-aditya-birla-fashion-eyes-rollout-of-one-second-virtual-try-on-technology-across-abfrl-stores/3022239/)

#### Vyu AI (INDE LLC, Los Angeles): in-store AI try-on screen
- 2025-08-22: "photo real, instantly rendered" try-on on a standalone **55-inch screen** unit (indoor or outdoor), "in seconds". Pricing not stated. Output type (photo vs live video) is not stated. — [Marketing Dive press release, fetched](https://www.marketingdive.com/press-release/20250822-vyu-ai-photo-real-ai-clothing-try-on-mirror-goes-live-in-north-america-1/)

#### 3DLOOK (San Mateo, CA): YourFit
- 2021-07-07 launch: virtual try-on combined with size and fit recommendations; 3D versions of the brand's clothes fitted onto a body scan from phone photos. Shopify plans listed ~$999–$1,750/month (page may be outdated). Image-based, not a live mirror. — [Textile World, snippet](https://www.textileworld.com/textile-world/knitting-apparel/2021/07/3dlook-launches-yourfit-the-first-and-only-integrated-solution-that-combines-virtual-try-on-with-size-and-fit-recommendations); [Shopify App Store, snippet](https://apps.shopify.com/yourfit-by-3dlook?locale=nb)

#### Arab region / Gulf
- No Saudi-founded smart-mirror clothing try-on startup was found in English or Arabic searches (2026-12-01).
- Saudi e-commerce platform **Salla** offers a "virtual fitting room" app for merchants (online). — [Salla help centre, snippet](https://help.salla.sa/article/%D8%BA%D8%B1%D9%81%D8%A9-%D9%82%D9%8A%D8%A7%D8%B3-%D8%A7%D9%84%D9%85%D9%84%D8%A7%D8%A8%D8%B3-%D8%A7%D9%84%D8%A7%D9%81%D8%AA%D8%B1%D8%A7%D8%B6%D9%8A%D8%A9-virtual-fitting-room/eywrhzhdv57zi1w0uhtquop7)
- The Dubai store THAT used **Mirandda** smart fitting-room mirrors (request items from the fitting room; not garment overlay). — [Installation International, snippet](https://www.installation-international.com/technology/displays-signage/emirates-store-adds-smart-mirror-to-enhance-shopping)
- ZERO10 targeted Dubai as its primary Middle East market in 2024. — [The National](https://www.thenationalnews.com/future/technology/2024/05/17/revolutionising-retail-smart-mirrors-provide-a-glimpse-of-future-shopping/)
- iKawn offers kiosk delivery and servicing in the UAE (see Q1). — [llms.txt](https://ikawn.com/llms.txt)
- Nearby (India): **Dharpan.ai** (Hyderabad) builds smart-mirror hardware and software in-house. — [YourStory, May 2025, snippet; fetch 403](https://yourstory.com/2025/05/dharpanais-smart-mirrors-are-changing-how-india-shops)
- Cost benchmark: Shopify says an advanced AI smart mirror "could run up to $25,000 per unit". — [Shopify blog, snippet](https://www.shopify.com/blog/ar-mirror)

### Inferences
- **More advanced than iKawn, ZERO10 and Remark?**
  - For **live generative try-on from photos only**, Decart is ahead on transparency and maturity: public API, SDKs, published price and resolution, and an independent fps test. iKawn and Remark make similar "live" claims without specs.
  - For **real-time 3D AR with cloth physics**, Snap's tooling (free Lens Studio, body mesh, cloth sim, cross-platform Camera Kit) is broader and better resourced than ZERO10's iOS-only SDK. ZERO10 has the more visible branded in-store mirror deployments (2023–24).
  - FXGear and MemoMi were earlier pioneers. Their current activity in 2025–2026 is unclear, and MemoMi's store count is vendor-sourced.
- Hardware AR mirrors (ZERO10, Snap, FXMirror, MemoMi, DRESSX) can run on a local PC or GPU and may work offline after content is loaded. Generative live try-on (Decart, iKawn, likely Remark) depends on cloud GPUs and a network connection. This is an inference; no vendor confirms offline operation.

### Gaps
- **Not verified, so excluded from profiles:** Wanna (only a directory listing found), Vyking, Virtusize (a sizing tool, not a try-on mirror; not researched), Haomaiyi (Shanghai mirror start-up, mentioned in an older SCMP article: [snippet](https://www.scmp.com/tech/start-ups/article/2125714/mirror-mirror-wall-how-chinese-start-ups-plan-change-way-shoppers-try)), Japanese "magic mirror" products, Mirandda details.
- No vendor except Decart publishes resolution or price for real-time try-on; **no vendor publishes measured latency**.
- Snap Camera Kit commercial terms and AR Mirror hardware specs and pricing were not found.
- Perfect Corp HQ and ownership (commonly Taiwan, NYSE: PERF) were not verified in this session.

---

## Q5. Which do true real-time live video try-on, and how (3D AR rendering vs generative)?

### Takeaway
Live video try-on comes in two kinds:
- **3D AR rendering** of pre-built 3D garments on a tracked body: ZERO10, Snap, FXMirror, MemoMi, Kivisense, and DRESSX's AR mode. These are real-time by design but need 3D assets.
- **Generative real-time video** from a garment photo: Decart (documented, measured ~17 fps); iKawn and Remark (claimed, with no specs).

Perfect Corp, PointAI, Vyu AI, 3DLOOK and DRESSX's AI mode produce **still images, generated "in seconds"**. That is not live video.

### Cited Findings
| Company | Live video? | Method | Evidence |
|---|---|---|---|
| ZERO10 | Yes (live AR) | 3D garments + 3D body tracking + segmentation + cloth sim + PBR | [RIN/Yahoo 2024-07-02](https://finance.yahoo.com/news/zero10-george-yashin-ar-shaping-083623838.html); [GitHub SDK](https://github.com/zero10-app/zero10-sdk) |
| Snap (Lens Studio / Camera Kit / AR Mirror) | Yes (live AR) | 3D Body Mesh + Body Tracking + Cloth Simulation; 3D assets | [Snap blog 2026-04-27](https://ar.snap.com/blog/ar-virtual-try-on-ecommerce-lens-studio); [TechCrunch 2023-04-19](https://techcrunch.com/2023/04/19/snapchats-ar-technology-comes-to-the-real-world-with-ar-mirrors/) |
| Decart Lucy VTON | Yes (live generative, cloud, WebRTC) | Video-to-video generative model; garment photo + prompt; ~17 fps measured vs 30 nominal | [Decart docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on); [third-party test](https://github.com/ribincao/virtual-tryon-desktop) |
| iKawn | Claimed yes (live camera, 20 s sessions) | AI, not asset-based AR; model undisclosed | [iKawn real-time page](https://ikawn.com/mirror/real-time-virtual-try-on/) |
| Remark | Claimed "live", "real-time frame rates", full HD; webcam use not stated | Undisclosed; built from brand imagery | [PR 2026-08-20](https://finance.yahoo.com/technology/ai/articles/remark-launches-real-time-virtual-130700270.html) |
| DRESSX Mirror | AR mode live; AI mode "within seconds" (image) | Hybrid | [DRESSX](https://dressx.com/news/how-dressx-mirror-is-transforming-virtual-try-on-in-physical-retail); [Depop/Coach image activation, snippet](https://retailtechinnovationhub.com/home/2026/6/7/dressx-teams-with-depop-on-series-of-ai-powered-resale-styling-and-virtual-try-on-activations) |
| FXGear FXMirror | Yes (live, depth camera) | Kinect/IR+RGB, 3D avatar/skeleton, physics fitting | [CGPress, snippet](https://cgpress.org/archives/fx-magic-mirror.html); [PRWeb, snippet](https://www.prweb.com/releases/2015/02/prweb12490284.htm) |
| MemoMi | Live AR overlay claimed; also recorded-session playback | AR + AI | [RetailBoss 2025-10-06](https://retailboss.co/memomi-smart-mirrors-now-in-over-1000-stores-as-ai-virtual-try-on-reduces-return-rates) |
| Perfect Corp (clothes) | No (one photo → image "in seconds") | GenAI | [BusinessWire 2025-05-23, snippet](https://businesswire.com/news/home/20250523976398/en/Available-Now---Perfect-Corp.-Debuts-New-GenAI-Clothes-Virtual-Try-On-for-Brand-and-Retailer-Websites-Apps-and-API) |
| PointAI | No (render "under 1 second") | Physics sim + gen-AI | [Khaleej Times, snippet](https://www.khaleejtimes.com/kt-network/pointai-launches-physics-based-virtual-try-on-technology-for-fashion-commerce) |
| Vyu AI | Unclear; "photo real, instantly rendered", "in seconds" | AI + AR | [Marketing Dive 2025-08-22](https://www.marketingdive.com/press-release/20250822-vyu-ai-photo-real-ai-clothing-try-on-mirror-goes-live-in-north-america-1/) |

### Inferences
- The 3D AR approach gives smooth, low-latency tracking but needs 3D garment production per SKU.
- The generative live approach removes the 3D-asset bottleneck (photo-only onboarding) but brings cloud dependency, per-second GPU cost, lower measured fps, ~720p output, and possible hallucinated fit.
- For a new smart-mirror product, the main technical choice is between these two families. iKawn sits in the generative family.

### Gaps
- No published, independently measured motion-to-photon latency for any vendor.
- Remark's capture mode (live webcam vs uploaded clip) is unknown.

---

## Q6. Real videos of products running in stores (URLs and dates)

### Takeaway
Few verifiable video URLs exist in fetchable sources. The ones I confirmed are linked from official or press pages (Instagram reels). The search tool could not verify any specific YouTube video. Dated in-store deployments (Q2/Q4) are documented in press articles.

### Cited Findings
- **iKawn**: Instagram reel labelled "Live in-store virtual try-on": https://www.instagram.com/reel/Dei4IxPOWX6/ and "Creator spotlight": https://www.instagram.com/reel/Dd839oePxOy/ (linked from iKawn's Mirror page; reel dates not shown). YouTube channel https://www.youtube.com/@iKawnOS (no specific video named). Caution: iKawn's site states its website videos are not live sessions. — [iKawn Mirror page, fetched](https://ikawn.com/mirror/); [Real-time page](https://ikawn.com/mirror/real-time-virtual-try-on/)
- **ZERO10 x Tommy Hilfiger**: embedded ZERO10 Instagram reel https://www.instagram.com/reel/CqIuLt7A0SH/ (article published 2023-03-24; in-store London, Berlin, Milan). — [Mixed News, fetched](https://mixed-news.com/en/try-on-clothes-with-ar-effects-at-hilfiger/)
- **ZERO10 AR Store at VivaTech** (June 2023): the article embeds a ZERO10 tweet (no URL extracted). — [Retail TechInnovation Hub](https://retailtechinnovationhub.com/home/2023/6/14/zero10-looks-to-rethink-the-future-of-retail-with-augmented-reality-powered-store-concept)
- **Snap AR Mirror at Men's Wearhouse** (April 2023): press article only, no video URL verified. — [TechCrunch](https://techcrunch.com/2023/04/19/snapchats-ar-technology-comes-to-the-real-world-with-ar-mirrors/)
- **DRESSX Mirror at Governors Ball NYC** (2026-06-05): press only. — [Retail TechInnovation Hub, snippet](https://retailtechinnovationhub.com/home/2026/6/7/dressx-teams-with-depop-on-series-of-ai-powered-resale-styling-and-virtual-try-on-activations)

### Inferences
- The Instagram reel URLs were taken from the vendor and press pages. They were not opened directly, because Instagram often requires login. Treat them as "linked by source", not independently viewed.

### Gaps
- No YouTube or LinkedIn video URL could be verified for ZERO10, Snap, FXMirror, MemoMi, DRESSX, Remark or Decart in this session. A manual YouTube search is recommended for: "ZERO10 AR Mirror Coach SoHo", "Snap AR Mirror Men's Wearhouse", "FXMirror", "Decart Lucy VTON demo".
- No video evidence of Remark's or iKawn's try-on running in a named retail store.
