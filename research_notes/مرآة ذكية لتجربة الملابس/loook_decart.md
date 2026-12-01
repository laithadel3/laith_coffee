# LOOOK.AI AI smart mirror for clothing try-on, its relationship with Decart AI, and Decart's real-time try-on technology

Verification date for every fact and link below: 2026-12-01, unless a different check date is given. "Unconfirmed / غير مؤكد" means no published source was found. Vendor marketing claims are labelled [VENDOR CLAIM]. Facts measured or inspected by the researcher (code, video files, HTTP headers) are labelled [VERIFIED BY INSPECTION].

Link check (2026-12-01): every cited URL returned HTTP 200 except these:
- github.com links returned 403 to the sandbox's curl. The tryon-examples repository itself was cloned successfully and inspected.
- timesofisrael.com returned 403 to curl, but the article loaded via WebFetch.
- decart.ai/publications/mirage returned 404. It is no longer cited as a live link.

## 1. What the Auganix article and loook.ai actually claim, with dates

### Takeaway
On 24 March 2026, Auganix reported that LOOOK.AI (a smart-mirror platform made by the studio FFFACE.ME) added "real-time AI clothing try-on" by integrating the Decart SDK. The pitch is that the system works from catalogue/product images (no 3D garment modelling), supports an "unlimited" number of items, and is controlled from the shopper's phone via a QR code. The loook.ai site does not mention Decart on its main pages. Decart is named only on the BOSS and H&M case pages and in the mirror privacy policy.

### Cited Findings
- **Auganix article.** Title: "LOOOK.AI Launches Real-Time AI Clothing Try-On for Smart Mirrors". Published 2026-03-24 (page metadata `datePublished: 2026-03-24T00:01:18-04:00`). Byline: Sam Sprigg. — [Auganix](https://www.auganix.org/ar-news-loook-ai-smart-mirror-try-on/)
  - It describes LOOOK.AI as "a smart mirror platform developed by FFFACE.ME" that "has recently announced the introduction of a new real-time AI clothing try-on feature through the integration of Decart SDK."
  - It says the feature lets brands "showcase entire clothing collections on digital screens without the need for traditional 3D modeling or product development."
  - It describes Decart as "an AI research lab backed by Sequoia and Benchmark" that builds "real-time video and world models … for commerce and advertising."
  - [VENDOR CLAIM] "unlimited number of clothing items by uploading product catalogs". Shoppers "control the interface directly from a smartphone by scanning a QR code… switch between pieces, and combine outfits, including tops, bottoms, and footwear, without the use of physical touch or gesture controls."
  - Quote from Dmytro Kornilov, CEO, LOOOK.AI: "…integration of Decart SDK into our Smart Mirror platform, and unlocking a higher-quality real-time AI Clothing Try-on experience, instant addition of an unlimited number of clothing items with no development needed…"
  - Quote from Kfir Aberman, Founding Member, Decart: "Most virtual try-on platforms depend on manually created 3D assets and long production cycles… Decart's real-time generative models allow these experiences to be created directly from simple images, eliminating traditional 3D pipelines and enabling scalable, high-fidelity try-on across entire retail catalogues."
  - The article gives no pricing, no named customers, and no hardware specifications.
- **Earlier press release.** Retail Technology Innovation Hub carried the same announcement. URL date 2026-03-19, page date 20 March 2026, by an "RTIH Staff Writer". It has the same quotes and says "Decart SDK", with no model named and no customers named. — [RTIH](https://retailtechinnovationhub.com/home/2026/3/19/loookai-goes-live-with-real-time-ai-powered-clothing-try-on-feature-for-smart-mirrors)
- **invidis / sixteen:nine.** Published 2026-03-31 by Valentin Klaß. It repeats the claims: "generated directly from simple product photos"; tops, pants, skirts and shoes combined "in real time". It adds editorial scepticism under the heading "Smart mirrors — really so smart?": smart mirrors "haven't yet gone mainstream"; "digital mirrors still can't match the visual quality of traditional ones"; "In premium retail, color accuracy is crucial." It gives no latency, hardware or pricing. — [invidis/sixteen:nine](https://invidis.com/sixteen-nine/2026/03/31/loook-ai-generates-outfits-for-virtual-try-on-directly-from-product-images/) (the old sixteen-nine.net URL 301-redirects there)
- **loook.ai home page.** Slogan: "We Turn Passersby into Customers". It sells AR Mirror, AR Storefront, AR Photobooth, AR Billboards, AI Mirror, Retail Smart Mirror, AI Digital Signage and AI Kiosk.
  - Platform features listed: photo printing, QR sharing, data capture, "offline operation", sound recognition, real-time analytics on "depersonalised" data, and an admin panel for remote launch and updates.
  - Decart is not mentioned on the home page.
  - Case metrics on the home page are for older AR (not AI try-on) activations, e.g. "Bershka Madrid 18,825 activations" and "Sephora NY 2,160". — [loook.ai](https://loook.ai/)
- **loook.ai/products/ai-mirror.** Features listed: "real-time face and body tracking, multi-SDK and API integration, product catalog integration…".
  - Three packages: (1) software only, on the customer's own screens; (2) software plus hardware; (3) a custom AI mirror experience.
  - Hardware is "selected for the venue". Decart is not mentioned. No prices. — [loook.ai AI Mirror](https://loook.ai/products/ai-mirror/)
- **loook.ai/products/retail-smart-mirror FAQ.** The product is "often deployable on existing displays with a discreet camera and a compact processing unit".
  - "Internet: used for remote content updates, monitoring, and analytics. The on-screen experience may run during brief connectivity issues, depending on setup."
  - This is generic and does not say whether AI try-on works offline. — [loook.ai Retail Smart Mirror](https://loook.ai/products/retail-smart-mirror/)

### Inferences
- The March 2026 announcement is a press release syndicated by trade sites (RTIH 19/20 March, Auganix 24 March, invidis 31 March). None of these outlets tested the product.
- loook.ai's generic marketing pages ("offline operation", "may run during brief connectivity issues") describe its older Snap Camera Kit AR effects. They should not be read as applying to the Decart-powered AI try-on, which needs a live cloud connection (see Section 4).

### Gaps
- No technical whitepaper, spec sheet or datasheet from LOOOK.AI was found.
- Auganix's byline (Sam Sprigg) came from the WebFetch summary. It was not re-checked in the raw HTML.

## 2. LOOOK.AI company profile: country, HQ, founders, owner, funding, customers, pricing, hardware

### Takeaway
LOOOK.AI is a product brand of FFFACE.ME, an AR studio founded in 2019 by a team that is mostly Ukrainian. The mirror privacy policy names FULL FUTURE LTD (England, company no. 15861125) as the operator. The team lists offices in New York, London/Harpenden, Paris (STATION F) and Kyiv. No funding has been published. The only price indications come from an October 2025 interview, not from a price list. Hardware is unspecified: "any screen" plus a camera and a "compact processing unit".

### Cited Findings
- **Legal entity.** "FULL FUTURE LTD, registration number 15861125, registered at C/O Fdca-Office 2 Bennet's House, 21 Leyton Road, Harpenden, England, AL5 2HU". Privacy policy effective 01.07.2026, last updated 06.07.2026. — [LOOOK.AI Mirror Privacy Policy](https://loook.ai/loook-ai-mirror-privacy-policy/)
- **Parent studio and team.** loook.ai's About page says LOOOK was created by a team from FFFACE.ME and that "Starting in 2019, we developed hundreds of Smart Mirror experiences".
  - Offices: London, New York, Paris, Berlin, Kyiv.
  - Leaders listed:
    - Dmytro (Dima) Kornilov: CEO, Co-Founder
    - Polina Klekovkina: CEO EMEA, Co-Founder
    - Nika Mantyka: CEO USA, Co-Founder
    - Kostiantyn Paramonov: CTO, Co-Founder
    - Iryna Kurtenko: CBDO, Founding Partner
    - Sofia Roussin: AI Lead
    - plus others
  - Partnerships: "Official Snapchat partner (since 2022)"; "Joined L'Oréal Beauty Tech Atelier (2025)".
  - No investors or funding are mentioned. — [loook.ai About](https://loook.ai/about/)
- **FFFACE.ME About page.** Timeline:
  - March 2019: "Launched FFFACE.ME as an AR innovation studio"
  - July 2025: joined the L'Oréal Beauty Tech Atelier
  - October 2025: "Launched LOOOK.AI, turning any screen into a Smart Mirror"
  - Offices: 55 Water St, New York; Harpenden, England; STATION F, Paris. No HQ is designated. — [FFFACE.ME About](https://ffface.me/about/)
- **Ukrainian origin.** A secondary source (search summary of Wikipedia-mirror content) says FFFACE.ME was founded by Dmytro Kornilov and Yegor Kumachov in June 2019, initially making Instagram filters. It also says FFFACE.ME built a 4,000 m² AR façade at Gulliver Mall in Kyiv. — [wikipedia.com/wiki/FFFACE.ME](https://wikipedia.com/wiki/FFFACE.ME). This conflicts on the month (March vs June 2019) and on the co-founder list with [FFFACE.ME About](https://ffface.me/about/). Treat the founding details as partly unconfirmed.
- **Business model and price indications (Lenslist interview with Kornilov, published 8 Oct 2025, five months before the Decart integration).** — [Lenslist blog](https://blog.lenslist.co/?p=24766)
  - Subscription model, with the fee tied to the management hours per activation. Exact fees are not disclosed.
  - A software-only licence is possible.
  - Hardware can be sold or rented. The interview mentions a booth set at about $5,000–6,000 and rental at about $1,000–3,000.
  - Client budgets start around $15,000. AR filters cost about $5–15k; custom mirror software about $5–10k.
  - Snap Camera Kit is the primary engine. The platform is a "multi-engine hub" (Snap Camera Kit, 8th Wall, Modiface, plus AI APIs such as Stable Diffusion).
  - At that time "current AI transformations are not real-time".
  - These figures are interview statements, not a published price list. No AI-try-on-specific price was found.
- **Pricing on loook.ai.** No public price list, subscription tier or AI try-on price was found on loook.ai, loook.ai/loook-ai-app/, the AI Mirror page or the Retail Smart Mirror page. Pricing for AI try-on is therefore unconfirmed. — [loook.ai app](https://loook.ai/loook-ai-app/), [AI Mirror](https://loook.ai/products/ai-mirror/)
- **Customers for AI clothing try-on.** Only two cases say "AI Clothing Try-On":
  - **BOSS** (BOSS Golf collection), "Powered by Decart.ai". — [loook.ai BOSS case](https://loook.ai/cases/boss-ai-clothing-try-on-mirror/), [FFFACE BOSS case](https://ffface.me/cases/boss-ai-try-on-mirror/)
  - **H&M x Stella McCartney** collection launch in Lima, Peru. Partners: "Decart.ai and Proyecto Tregua". "40+" pieces. [VENDOR CLAIM] "260+ minutes of active usage", "hundreds of virtual try-ons". — [loook.ai H&M case](https://loook.ai/cases/hm-stella-mccartney-ai-clothing-try-on/)
  - Other listed fashion cases (Nike x JD Sports, Bershka, Victoria's Secret Dubai, Fendi, Burberry and others) are AR/Snap-style, not AI try-on. — [loook.ai fashion cases](https://loook.ai/cases/industry/fashion/)
  - A third-party guide says Nike ran an AR mirror at JD Sports Oxford Street with LOOOK.AI/FFFACE.ME. That is AR, not Decart. — [mirror-experience.com](https://mirror-experience.com/ar-mirror-beauty-fashion-brand-complete-guide/)
- **Hardware.** Never specified on any LOOOK page: no screen size, camera model, PC or GPU. The FAQ says "a screen, camera, and software", "discreet camera and a compact processing unit", and hardware "selected for the venue". — [Retail Smart Mirror](https://loook.ai/products/retail-smart-mirror/), [AI Mirror](https://loook.ai/products/ai-mirror/)
  - What the BOSS video shows [VERIFIED BY INSPECTION of frames from the BOSS video]:
    - a white free-standing portrait kiosk with a small camera mounted above the display
    - a printer/photo-output slot below the screen
    - a phone used as the controller
    - Screen size is not measurable from the video.

### Inferences
- The company is effectively a Ukrainian-founded AR agency (FFFACE.ME) that productised its mirror software as LOOOK.AI around October 2025. It operates through a UK limited company, with sales presence in the US, UK and France.
- With no funding disclosed, it is most likely bootstrapped or agency-funded. This is an inference only.
- Earlier in 2026 the commercial model was agency/turnkey activations (events, pop-ups, brand campaigns) plus software subscriptions. The AI try-on cases (BOSS, H&M) are both brand activations or events, not permanent retail installations.

### Gaps
- Funding: none found.
- Revenue, headcount, number of AI try-on mirrors deployed: unconfirmed.
- AI try-on pricing (per mirror, per month, per Decart-second pass-through): unconfirmed.
- Exact hardware bill of materials: unconfirmed.
- Crunchbase and LinkedIn were not directly accessible. The LOOOK YouTube channel (@loook_ai) showed no listed videos and 2 subscribers when fetched on 2026-12-01.

## 3. The relationship with Decart: what LOOOK built vs what Decart supplies

### Takeaway
All published evidence describes an integration in which LOOOK calls Decart's cloud SDK/API. It is not an investment and not a white-label. Decart supplies the generative try-on model (camera video in, transformed video out, over WebRTC). LOOOK supplies the hardware kiosk, screen UX, QR phone controller, catalogue management, consent flow, photo capture and printing, analytics, and activation/agency services. LOOOK names no specific Decart model. The timing and Decart's own code samples suggest it was `lucy_2_rt` at launch (March 2026) and the `lucy-vton` family afterwards, but this is an inference.

### Cited Findings
- **Announced as integration.** The announcement says "through the integration of Decart SDK". — [Auganix](https://www.auganix.org/ar-news-loook-ai-smart-mirror-try-on/), [RTIH](https://retailtechinnovationhub.com/home/2026/3/19/loookai-goes-live-with-real-time-ai-powered-clothing-try-on-feature-for-smart-mirrors)
- **Privacy policy.** Decart AI models and APIs "may be used to process images, videos, live streams or prompts" and generate transformed output. Decart may act "as our processor or sub-processor".
  - Other listed processors: Snap Camera Kit and "Nano Banana" (Google's image model), "depending on the integration".
  - The policy also says "we do not intentionally store the live video stream or facial images on our servers".
  - Emailed outputs are deleted from active systems within 1–2 days.
  - Effective 01.07.2026. — [LOOOK.AI Mirror Privacy Policy](https://loook.ai/loook-ai-mirror-privacy-policy/)
- **Case credits.** The BOSS case reads "FFFACE x LOOOK.AI, powered by decart.ai" / "Powered by Decart.ai". The BOSS video end card reads "Loook.ai AR Mirror Powered by decart" [VERIFIED BY INSPECTION]. — [FFFACE BOSS case](https://ffface.me/cases/boss-ai-try-on-mirror/), [loook.ai BOSS case](https://loook.ai/cases/boss-ai-clothing-try-on-mirror/), [video](https://loook.ai/wp-content/uploads/2026/09/BOSS-AI-clothing-try-on.mp4)
- **H&M case.** "developed with Decart AI"; partners "Decart.ai and Proyecto Tregua". — [loook.ai H&M case](https://loook.ai/cases/hm-stella-mccartney-ai-clothing-try-on/)
- **Model name.** No LOOOK or press source names the Decart model.
- **Decart's public try-on model timeline.** — [Decart changelog](https://decart.mintlify.app/changelog)
  - January 2026: "Lucy 2 RT Preview" at 720p / 20 FPS
  - April 2026: `lucy-2.1-vton` launched
  - May 2026: `lucy-vton-2`
  - June 2026: `lucy-vton-3`
  - August 2026: `lucy-vton-3.5`
  - October 2026: `lucy-vton-3.6`, the current target of `lucy-vton-latest`
- **Decart's own example code.** Decart's tryon-examples repo used model `lucy_2_rt` until commit fecca05 (2026-04-09), which switched to `lucy-vton-latest` [VERIFIED BY INSPECTION of git history].
  - Its "Digital Mirror" example was added 2026-03-18, one day before LOOOK's press release. It implements the same UX pattern LOOOK markets: a display plus a phone controller via QR code, and portrait cropping for vertical screens. — [DecartAI/tryon-examples](https://github.com/DecartAI/tryon-examples)
- **Investment or white-label.** No source describes Decart investing in LOOOK, or LOOOK being a white-label of Decart. Decart's May 2026 funding announcement names no retail-mirror partner. — [Decart $300M post](https://decart.ai/publications/decart-raises-300m-tech-leaders-back-the-company-as-both-customers-and-investors)
- **Decart's own competing product.** Decart runs "Anywear", a try-on widget for web stores (Shopify app or a one-line script) "powered by Decart's Lucy model". It does not mention mirrors or LOOOK. — [Anywear one-pager](https://anywear.decart.ai/one-pager)

### Inferences
- **What LOOOK built itself:**
  - kiosk/mirror enclosure and hardware integration
  - the display app (likely a web or WebView app streaming the camera to Decart and showing the returned stream)
  - the QR phone controller with catalogue grid
  - consent screen ("Please confirm the consent form on your phone", seen in the BOSS video)
  - photo countdown, capture, print and email
  - analytics, remote admin and catalogue upload
  - creative and event services
- **What Decart supplies:** the generative model, GPU inference, the WebRTC media servers and the SDK. LOOOK has no published model or ML research of its own.
- LOOOK announced "real-time AI try-on" in March 2026, before Decart's public `lucy-2.1-vton` launch in April 2026. So LOOOK either used the general `lucy_2_rt` model (as Decart's own samples did until 9 April) or had early access. Unconfirmed.
- The near-identical QR/phone-controller mirror architecture in Decart's reference code (published 18 March 2026) means a competitor could reproduce LOOOK's software layer quickly on top of Decart. LOOOK's defensible layer is therefore hardware, sales, brand relationships and activation services, not model IP.
- The privacy policy lists "Nano Banana" as a processor. LOOOK may also use Google's still-image model for some experiences (e.g. photo-booth AI transformations). Unconfirmed whether it is used in clothing try-on.

### Gaps
- Commercial terms between LOOOK and Decart (revenue share, volume pricing, exclusivity): unconfirmed.
- Whether LOOOK uses Decart's JS (web) SDK, Python, Android or Swift SDK: unconfirmed.
- Which exact Decart model or version runs in the mirrors today: unconfirmed.

## 4. Live video vs recorded/stills; fps, latency, resolution; internet dependence

### Takeaway
The Decart-powered mirror is live video-to-video. The camera stream goes to Decart's cloud over WebRTC, and an AI-transformed video stream comes back with the person wearing the selected garment as they move. It is not a recorded clip or a still render. The photo/print is a still captured at the end of a countdown. LOOOK publishes no fps, latency or resolution. Decart's API documents 720p output for VTON models and a 20 fps camera pipeline in its mirror sample. Decart's network guide treats inbound ≥20 fps as "good". The system requires a continuous internet connection (about 4 Mbps up and 4 Mbps down per session, ~8 Mbps recommended at fixed sites).

### Cited Findings
- **Live, not recorded.**
  - The H&M case says the mirror transforms "each guest's reflection live on screen", with instant outfit switching. — [loook.ai H&M case](https://loook.ai/cases/hm-stella-mccartney-ai-clothing-try-on/)
  - The BOSS case says "virtually try on BOSS Golf looks in real time". — [loook.ai BOSS case](https://loook.ai/cases/boss-ai-clothing-try-on-mirror/)
  - The privacy policy says the platform "may process a live camera, photo or video stream" in real time. — [Privacy Policy](https://loook.ai/loook-ai-mirror-privacy-policy/)
- **How Decart's realtime VTON works.**
  - Inputs: "live camera feed, a text prompt, and an optional garment reference image (JPEG, PNG, or WebP)".
  - Transport: WebRTC sessions.
  - Outfits can change mid-session without reconnecting.
  - Latency is described only as "minimal". fps and resolution are read at runtime from `model.fps`, `model.width` and `model.height`; no numbers are printed. — [Decart docs: Virtual Try-On](https://docs.platform.decart.ai/models/realtime/virtual-try-on)
  - The Lucy VTON model page claims [VENDOR CLAIM] "zero perceptible latency" and lists only 720p. — [platform.decart.ai/models/lucy-vton](https://platform.decart.ai/models/lucy-vton)
- **Resolution.**
  - The models page lists `lucy-vton-3.6` and `lucy-vton-3.5` at 720p. — [Decart docs: Models](https://docs.platform.decart.ai/getting-started/models)
  - The changelog (May 2026) says "1080p realtime streams became available through a `resolution` option. Default remains 720p." This option is not listed for VTON on the models or pricing pages, so 1080p VTON is unconfirmed. — [Decart changelog](https://decart.mintlify.app/changelog)
- **fps.**
  - Changelog, January 2026: "Lucy 2 RT Preview offered 720p at 20 FPS". — [Decart changelog](https://decart.mintlify.app/changelog)
  - Decart's digital-mirror sample opens the camera at 1280×720 @ `frameRate: 20`, crops it to 720×1280 portrait, and calls `canvas.captureStream(20)` with the code comment "Capture stream from canvas at model fps" [VERIFIED BY INSPECTION: `examples/digital-mirror/hooks/usePortraitStream.ts`, `useMirrorCamera.ts`]. — [DecartAI/tryon-examples](https://github.com/DecartAI/tryon-examples)
  - Network guide connection-quality thresholds for inbound frame rate: "Good ≥ 20 fps; Fair ≥ 12; Poor ≥ 5; Critical < 5". — [Decart Network Requirements](https://docs.platform.decart.ai/integrations/network-requirements)
  - fal.ai's Lucy 2.1 listing describes VTON at "30fps with near-zero latency" [VENDOR CLAIM]. This is second-hand via a search summary and conflicts with the 20 fps evidence above. — [fal.ai Lucy 2.1](https://fal.ai/lucy-2.1)
- **Latency.**
  - No millisecond figure is published for VTON. Fast mode (`speed: "fast"`) gives "lower latency and higher throughput; output quality unchanged", at 2x price. — [Decart docs: Pricing](https://docs.platform.decart.ai/getting-started/pricing)
  - The JS SDK v0.1.21 (August 2026) "added automatic glass-to-glass latency measurement", so latency is measurable by the integrator. — [Decart changelog](https://decart.mintlify.app/changelog)
- **Internet requirement.** — [Decart Network Requirements](https://docs.platform.decart.ai/integrations/network-requirements)
  - Bandwidth: typical 1.3–2.4 Mbps each way; minimum 3.5 Mbps; "provision 4 Mbps per direction… per concurrent session"; fixed locations about 2× headroom (≈8 Mbps). Wired Ethernet is recommended.
  - Thresholds: RTT ≤150 ms "good", ≤300 ms "fair", ≤500 ms "poor", >500 ms "critical".
  - Required: outbound TCP 443 to api.decart.ai and *.lkc.decart.ai; UDP 7882 for media; UDP 3478 for the TURN relay.
  - Sessions route to the nearest regional media server.
- **What the videos show.** Both the BOSS and H&M videos show a live mirror view with a photo countdown overlay ("CHOOSE YOUR OUTFIT AND GET READY FOR A PHOTO — 7 SECONDS LEFT"; "3, 2…"), and a person shown wearing different outfits [VERIFIED BY INSPECTION of frames]. — [BOSS video](https://loook.ai/wp-content/uploads/2026/09/BOSS-AI-clothing-try-on.mp4), [H&M video](https://loook.ai/wp-content/uploads/2026/05/HM-AI-Clothing-Try-On.webm)
  - The promo files are 720×1280 @ 25 fps, 35 s (BOSS) and 504×896 @ ~23.98 fps, 29.8 s (H&M). These are the edited marketing-video encodes, not model output specs.

### Inferences
- A Decart-based mirror cannot run AI try-on offline. Every second of try-on needs an active cloud WebRTC session, and it is billed per second (Section 9).
- Effective output is most likely 720p portrait at about 20 fps (possibly higher in fast mode or on newer models). This is the main quality ceiling of LOOOK's current product.
- A competitor targeting 1080p, 30 fps or on-premise/offline operation would differentiate on exactly these points.
- Real-world glass-to-glass latency will be at least network RTT plus inference plus encode/decode. Decart's own "good" RTT band goes up to 150 ms, so sub-100 ms end-to-end is unlikely to be guaranteed in stores far from a Decart region. This is an inference; no measurement was found.

### Gaps
- No published glass-to-glass latency (ms) for Lucy VTON, and none for LOOOK mirrors.
- No independent fps measurement of LOOOK installations.
- Whether LOOOK uses fast mode: unconfirmed.

## 5. Garments from photos vs 3D models

### Takeaway
Garments are supplied as ordinary 2D product images (plus a text prompt). No 3D assets are needed. Decart recommends clean flat-lay or packshot images (white or plain background, ≥512×512). Photos of models wearing the garment should first be cleaned with an image-editing model.

### Cited Findings
- [VENDOR CLAIM] "Items are generated directly from simple product photos rather than created as 3D models"; "retailers upload catalogs… without extra development". — [invidis](https://invidis.com/sixteen-nine/2026/03/31/loook-ai-generates-outfits-for-virtual-try-on-directly-from-product-images/), [Auganix](https://www.auganix.org/ar-news-loook-ai-smart-mirror-try-on/)
- **Decart docs on reference images.** "clean garment shots, ideally on a white or plain background, and at least 512×512 pixels". Inputs are a garment image and/or a text prompt. — [Decart docs: Virtual Try-On](https://docs.platform.decart.ai/models/realtime/virtual-try-on)
- **tryon-examples README best practices.** [VERIFIED BY INSPECTION] — [DecartAI/tryon-examples](https://github.com/DecartAI/tryon-examples)
  - Use structured prompts, "Substitute the current top with …" or "Add …", of 20–30 words. The `enhance` flag lets the model expand short prompts.
  - Vision LLMs (the example uses GPT-4o-mini) can generate prompts from garment images.
  - Model photos can be cleaned with an image-editing model (the example uses FAL Flux Klein 4B).
  - For "accessories, bags, hats, jewelry… where the standard real-time model may struggle", an "extreme precision" pre-step makes a still try-on image with Flux Klein 9B plus a try-on LoRA, then sends that to Decart as the reference.
  - The "Outfit Builder" example combines top and bottom garments and uses GPT-4o for "fit validation".
- **Footwear and multi-garment outfits.** The BOSS video shows a visitor wearing black sandals appearing in the mirror wearing white trainers, and a phone menu listing jacket, trousers and trainers [VERIFIED BY INSPECTION]. — [BOSS video](https://loook.ai/wp-content/uploads/2026/09/BOSS-AI-clothing-try-on.mp4)

### Inferences
- Catalogue ingestion for this approach is cheap: images plus a prompt per SKU, optionally LLM-generated. This is the main business advantage over 3D/AR try-on.
- Fit accuracy is not physics- or size-based. The output is a generative "look", not a size or fit recommendation.
- Decart's own examples bolt on third-party models (OpenAI, FAL/Flux) for prompting, extraction and hard items. That signals known weak spots: accessories, small items, and model photos with backgrounds.

### Gaps
- No published measure of garment fidelity (logo, print or colour accuracy) for Lucy VTON.
- invidis flags colour accuracy as crucial in premium retail; no test was found.

## 6. Real videos of the product: URLs, dates, staged vs deployed

### Takeaway
The only product videos found are LOOOK/FFFACE marketing edits hosted on their own WordPress sites: BOSS Golf (September 2026 upload) and H&M x Stella McCartney Lima (May 2026 upload). Both are brand activation or event footage with real guests, edited as promos. Neither is a permanent store deployment, and neither is an independent review. No YouTube, LinkedIn or TikTok upload was found. The LOOOK YouTube channel listed no videos.

### Cited Findings
- **BOSS AI clothing try-on promo** (MP4, 720×1280, 25 fps, 35 s, 3.67 MB). Server `last-modified: Wed, 16 Sep 2026`. — [loook.ai BOSS video](https://loook.ai/wp-content/uploads/2026/09/BOSS-AI-clothing-try-on.mp4)
  - The same file is on FFFACE (identical size, `last-modified 18 Sep 2026`). — [ffface.me BOSS video](https://ffface.me/wp-content/uploads/2026/09/BOSS-AI-clothing-try-on-full.mp4)
  - Shown [VERIFIED BY INSPECTION]:
    - a white kiosk with a top-mounted camera and a print slot
    - a phone controller listing "BLACK THE OPEN JA[CKET]", "PINK TROUSERS", "WHITE TRAINERS"
    - an on-phone consent step
    - a photo countdown
    - garments with The Open championship logo
    - a tent or venue setting
    - end card "Loook.ai AR Mirror Powered by decart"
  - The case page says guests "could enter a prize draw to win tickets to The 155th Open at St Andrews". — [loook.ai BOSS case](https://loook.ai/cases/boss-ai-clothing-try-on-mirror/)
- **H&M x Stella McCartney AI clothing try-on promo** (WebM, 504×896, ~23.98 fps, 29.8 s). `last-modified: Tue, 19 May 2026`. — [loook.ai H&M video](https://loook.ai/wp-content/uploads/2026/05/HM-AI-Clothing-Try-On.webm)
  - Shown [VERIFIED BY INSPECTION]: an evening launch event with mannequins; several red portrait mirror units with a camera on a short post below the screen; a phone showing a garment grid; countdown digits "3, 2"; guests shown in multiple looks. The case page places it in Lima, Peru. — [loook.ai H&M case](https://loook.ai/cases/hm-stella-mccartney-ai-clothing-try-on/)
- **Other.** loook.ai home page "how it works" clip, `last-modified 20 Nov 2026`. Content not reviewed in detail. — [how-it-works.mp4](https://loook.ai/wp-content/uploads/2026/11/how-it-works.mp4)
- All four video URLs above returned HTTP 200 on 2026-12-01.
- LOOOK's YouTube channel (youtube.com/@loook_ai) page showed "2 subscribers" and no parseable video entries when fetched on 2026-12-01.
- Searches for LinkedIn, Instagram, TikTok or YouTube posts of the try-on returned nothing.

### Inferences
- The BOSS activation was most likely at The 154th Open (Royal Birkdale, July 2026), since the prize was tickets to the 155th Open in 2027. Inference only; the date and venue are not stated.
- Both videos are promotional edits. Cuts hide latency, failure cases and start-up time, so they cannot be used to judge fps or latency.

### Gaps
- No independent or third-party footage.
- No unedited continuous capture.
- No permanent in-store (always-on) AI try-on deployment documented.

## 7. Decart AI: company, HQ, founders, funding, and the November 2026 Amazon deal

### Takeaway
Decart is an Israeli-founded real-time generative video and world-model company, founded in September 2023 by Dean Leitersdorf (CEO), Moshe Shalev and Orian Leitersdorf. It has raised over $450M, most recently $300M at about $4B in May 2026. On 23 November 2026 Amazon agreed to acquire Decart's optimisation software (DOS) and hire its founders and R&D teams (reported ≈$7.5B), subject to regulatory approval. Reports say Lucy (including the VTON models) and Oasis are not part of the deal, and nobody has said what happens to Lucy API customers. This is a material dependency risk for anyone building on Decart.

### Cited Findings
- **Founding and founders.** Founded 2023-09-07 by Dean Leitersdorf (CEO), Orian Leitersdorf (CSO) and Moshe Shalev (CPO). Dean Leitersdorf and Shalev met in IDF Unit 8200 reserve duty.
  - HQ: Wikipedia says Tel Aviv, with offices in San Francisco and New York; it listed 60+ staff in August 2025. — [Wikipedia: Decart](https://en.wikipedia.org/wiki/Decart)
  - The Times of Israel says it was "founded in late 2023… San Francisco HQ" with R&D in Tel Aviv and about 120 employees. — [Times of Israel, 23 Nov 2026](https://www.timesofisrael.com/amazon-to-buy-israeli-startup-decart-for-a-reported-7-5-billion-tapping-ai-talent/)
  - The HQ location therefore conflicts between sources: Tel Aviv vs San Francisco.
- **Funding.** — [Wikipedia: Decart](https://en.wikipedia.org/wiki/Decart), [Decart $300M post, 18 May 2026](https://decart.ai/publications/decart-raises-300m-tech-leaders-back-the-company-as-both-customers-and-investors), [Calcalist](https://www.calcalistech.com/ctechnews/article/sjt9ncukgl), [SiliconANGLE](https://siliconangle.com/2026/05/18/decart-raises-300m-ai-optimization-software-world-models/)
  - October 2024: $21M seed (Oren Zeev)
  - December 2024: $32M Series A (Benchmark, Sequoia), $500M valuation
  - August 2025: $100M, $3.1B valuation
  - May 2026: $300M led by Radical Ventures, ~$4B. New investors: NVIDIA, Adobe Ventures, Toyota Ventures, eBay Ventures, Atreides, Valor. Angels include Andrej Karpathy.
  - Total raised: over $450M.
  - Amazon is described as "a strategic customer and partner".
- **Amazon deal.**
  - Amazon agreed on 23 November 2026 to acquire Decart's technology and hire its co-founders and AI researchers/engineers. Price "not officially disclosed"; Hebrew press reports ≈$7.5B. Subject to regulatory clearance. — [Times of Israel](https://www.timesofisrael.com/amazon-to-buy-israeli-startup-decart-for-a-reported-7-5-billion-tapping-ai-talent/)
  - Tech Times (24 Nov 2026, citing Bloomberg and GeekWire): Amazon is buying the Decart Optimization Stack plus the founders and team, "not Decart's Lucy and Oasis models". Amazon "did not say what happens to Lucy, Oasis or existing customers". No closing date reported. — [Tech Times](https://www.techtimes.com/articles/331388/20261124/amazon-decart-acquisition-reported-75b-buys-chip-software-founders-not-lucy-oasis-models.htm), [GeekWire](https://www.geekwire.com/2026/amazon-is-buying-decarts-ai-chip-software-for-a-reported-7-5b-and-bringing-its-founders-aboard/)
  - Earlier reports: WSJ (11 October 2026) reported talks at ~$7B; Bloomberg reported Anthropic explored a ~$6B purchase and walked away. — [Wikipedia: Decart](https://en.wikipedia.org/wiki/Decart), [Ynetnews](https://www.ynetnews.com/article/me39lpkc5)
- **Platform continuity note.** Decart's changelog (October 2026) says `api3.decart.ai` "will keep working indefinitely for existing integrations". This is an endpoint-migration note, not a post-deal guarantee. — [Decart changelog](https://decart.mintlify.app/changelog)
- **Kfir Aberman.** Quoted as "Founding Member at Decart" in the LOOOK release. — [Auganix](https://www.auganix.org/ar-news-loook-ai-smart-mirror-try-on/)

### Inferences
- With founders and R&D teams moving to Amazon, the future roadmap, support and pricing of the Lucy/VTON API are uncertain, even if the API keeps running. This uncertainty is the strongest argument for a competitor to own its own try-on model or use a multi-vendor abstraction.
- Decart's past behaviour adds a further risk. It retired many model IDs within months (`lucy-2.1-vton`, `lucy-vton-2`, `lucy-vton-3` and others; see Section 9), so integrations must track model churn.

### Gaps
- No official statement from Decart or Amazon on the Lucy API, platform.decart.ai or customer contracts after the deal.
- Closing date unconfirmed.

## 8. Decart's models and published performance claims (fps, latency, resolution, hardware, papers)

### Takeaway
Decart's headline claims, all [VENDOR CLAIM]:
- MirageLSD (July 2025): 24 fps with under 40 ms per frame according to Decart, but eWeek reported 20 fps at 768×432 with about 100 ms end-to-end
- Lucy 2.0 (January 2026): "30fps 1080p… near-zero latency", pure diffusion, no 3D/depth
- Lucy 2.5 (July 2026): 1080p, 30 fps, "near-zero latency"

The API actually sells 720p for VTON. No peer-reviewed paper or reproducible benchmark for try-on was found. Hardware: Lucy 2 runs on AWS Trainium3; MirageLSD was tuned for NVIDIA Hopper; NVIDIA GPUs and Google TPUs are also named.

### Cited Findings
- **MirageLSD (July 2025).**
  - Search snippets of Decart's original publication say each frame is generated "under 40 milliseconds, to sustain 24 FPS", with a "16× improvement in responsiveness" over prior models [VENDOR CLAIM]. That page (decart.ai/publications/mirage) now returns HTTP 404, as checked on 2026-12-01, so this wording is not re-verified.
  - eWeek (18 July 2025, updated 22 July) reports 20 fps at 768×432 and about 100 ms input-to-output latency including system overhead. It also reports the per-frame budget of "under 40 milliseconds" and tuning for NVIDIA Hopper with custom low-level GPU code. — [eWeek](https://www.eweek.com/news/decart-mirage-ai-live-video-rea-time-changes/)
  - The Decoder (19 July 2025) also reports Hopper tuning with "architecture-aware pruning" (from a search summary; the article is paywalled). — [The Decoder](https://the-decoder.com/decart-launches-miragelsd-an-ai-model-that-transforms-live-video-feeds-in-real-time)
  - The fps figures conflict: 24 fps (Decart snippet) vs 20 fps (eWeek).
- **Lucy 2.0 (26 January 2026).** "30fps 1080p resolution with near-zero latency"; "a pure diffusion model"; no depth maps, meshes or hybrid 3D; frames processed auto-regressively; streams run for hours without identity collapse. Applications include "virtual try-ons". Serving stack: mega-kernels and a custom WebRTC pipeline. No hardware named on the page, no paper, no open weights stated. — [Decart: Lucy 2 publication](https://decart.ai/publications/lucy-2-introducing-sota-video-generation-in-realtime)
  - Lucy 2 runs on AWS Trainium3; an Amazon executive cited ">80% model FLOPS utilization". — [Wikipedia: Decart](https://en.wikipedia.org/wiki/Decart), [The Decoder on Lucy 2.0](https://the-decoder.com/decarts-lucy-2-0-transforms-live-video-in-real-time-using-text-prompts/)
- **Lucy 2.5 (16 July 2026).** "live at 30 FPS", 1080p, "near-zero latency" with no ms figures.
  - Architecture: autoregressive Transformer, Self-Anchoring, Smart History Augmentation, MXFP8/NVFP4 quantisation, dynamic sparse attention.
  - Listed under Commerce: "live virtual try-ons".
  - No benchmark methodology. — [Decart: Lucy 2.5 publication](https://decart.ai/publications/lucy-2-5-raising-the-bar-for-live-ai)
  - Third-party write-ups cite "sub-40ms" from Decart's product page, not their own tests. — [startuphub.ai](https://www.startuphub.ai/ai-news/artificial-intelligence/2026/lucy-2-5-live-ai-redefines-real-time-video)
- **Hardware partners.** NVIDIA GPUs, AWS Trainium ("Lucy2 runs on Trainium3") and Google TPUs. — [Decart $300M post](https://decart.ai/publications/decart-raises-300m-tech-leaders-back-the-company-as-both-customers-and-investors)
  - The original Oasis (October 2024) was co-developed with chip startup Etched. — [Wikipedia: Decart](https://en.wikipedia.org/wiki/Decart)
- **Current API model list.** — [Decart docs: Models](https://docs.platform.decart.ai/getting-started/models)
  - `lucy-2.6` (latest), `lucy-2.5`, `lucy-vton-3.6` (latest try-on), `lucy-vton-3.5`, `lucy-restyle-2`, `lucy-2.1`: all 720p
  - `oasis-3-preview`: 768×512
  - `lucy-image-2`: 480p/720p
  - No fps is listed for any model.
- **Discrepancy.** Marketing says 1080p/30 fps, while the try-on API lists 720p and Decart's own mirror sample runs the camera at 20 fps. — [Decart docs: Models](https://docs.platform.decart.ai/getting-started/models), [tryon-examples](https://github.com/DecartAI/tryon-examples)

### Inferences
- Headline 1080p/30 fps numbers apply to Decart's flagship editing models in demos. For try-on through the paid API, plan on 720p and roughly 20 fps unless verified otherwise.
- Decart's speed comes from heavy systems work (custom kernels, low-precision formats, Trainium/Hopper tuning) on datacentre accelerators. Replicating a comparable live diffusion try-on on a single in-store GPU would be a substantial R&D effort. This is an inference; no data exists on Decart running on consumer GPUs.

### Gaps
- No arXiv paper or technical report with try-on metrics was found.
- No published GPU count per stream.
- No published per-frame latency for VTON.
- No independent benchmark.

## 9. Decart API: pricing, SDKs, access, commercial terms, self-hosting

### Takeaway
Pricing is public, pay-as-you-go:
- Realtime try-on: $0.02 per second of active generation (≈$1.20/min, ≈$72/hour), or $0.04/s in fast mode.
- Batch (recorded video) try-on: $0.04 per generated second at 720p.

SDKs exist for JavaScript, Python, Android and Swift. There is self-serve signup with free starter credits, enterprise volume pricing via email, and an AWS Marketplace listing. No self-hosted, on-prem or offline option or open weights were found. All inference runs in Decart's cloud.

### Cited Findings
- **Pricing page.** — [Decart docs: Pricing](https://docs.platform.decart.ai/getting-started/pricing)
  - Realtime is "billed per second of active generation".
  - Lucy VTON 3.6 and 3.5 realtime: $0.02/s standard, $0.04/s fast. Video (batch) at 720p: $0.04/s.
  - Lucy 2.6/2.5 realtime: $0.02/s. Lucy Restyle 2: $0.01/s. Lucy Image 2: $0.01–0.02 per image.
  - "$1 = 100 credits"; new accounts get free credits (amount not stated).
  - "No subscriptions and no minimum spend."
  - Enterprise custom volume pricing via contact@decart.ai.
- **Model page pricing.** Lucy VTON: realtime 720p 2 credits/s; fast 4 credits/s; batch 720p 4 credits/s. — [platform.decart.ai/models/lucy-vton](https://platform.decart.ai/models/lucy-vton)
- **Third-party hosting.** fal.ai hosts `decart/lucy2-vton/realtime` at $0.02/s (per a search summary; not re-fetched). — [fal.ai Lucy2 VTON](https://fal.ai/models/decart/lucy2-vton/realtime)
- **AWS Marketplace.** The Decart API Platform became "available on AWS Marketplace" in November 2025. — [Decart changelog](https://decart.mintlify.app/changelog), [AWS Marketplace listing](https://aws.amazon.com/marketplace/pp/prodview-mr3mfxy6fr7c4)
- **SDKs.** — [Decart docs: Virtual Try-On](https://docs.platform.decart.ai/models/realtime/virtual-try-on), [Decart changelog](https://decart.mintlify.app/changelog)
  - JavaScript `@decartai/sdk`, Python, Android (Kotlin), Swift. Fast mode needs JS ≥0.2.2, Python ≥0.2.1, Android ≥0.8.1, Swift ≥0.7.1.
  - Raw WebSocket endpoint: `wss://api.decart.ai/v1/stream`.
  - Batch endpoint: `https://api.decart.ai/v1/jobs/lucy-vton-latest`. Input MP4 (H.264/VP8) up to 200 MB; output 1280×720 or 720×1280.
  - The JS SDK (v0.1.0) and Android SDK moved to LiveKit-backed transport in May 2026; the Python realtime SDK moved to LiveKit in June 2026.
- **Authentication.** A permanent `dct_*` key stays on the server; short-lived client tokens go to the browser.
  - Token TTL conflict: the docs say client tokens expire "60 seconds after minting by default"; the tryon-examples README says "10-minute TTL". Active sessions survive expiry. — [Decart docs: Virtual Try-On](https://docs.platform.decart.ai/models/realtime/virtual-try-on), [tryon-examples README](https://github.com/DecartAI/tryon-examples)
- **Model churn.** — [Decart changelog](https://decart.mintlify.app/changelog)
  - June 2026: "lucy-2.1-vton" and its "lucy-vton" alias were "no longer served", two months after launch.
  - September 2026: `lucy-vton-2`, `lucy-vton-3` and the `lucy-2.1-vton-2` alias were retired.
  - May 2026: LipSync Live, Live Avatar, Lucy Motion, Lucy v1 Realtime and Restyle v1 Realtime were "no longer served".
- **Self-hosting / on-prem / offline.** No such option or open-weight release appears on the docs, models, pricing, network-requirements or publication pages reviewed. Network docs require live connectivity to Decart domains and UDP media ports. decart.ai/enterprise returned 404 on 2026-12-01. — [Decart Network Requirements](https://docs.platform.decart.ai/integrations/network-requirements), [Decart docs: Pricing](https://docs.platform.decart.ai/getting-started/pricing)
- **Licensing.** The example code is MIT-licensed (Copyright 2026 Decart AI). The models themselves are proprietary and API-only. No model licence or weights were found. — [tryon-examples LICENSE](https://github.com/DecartAI/tryon-examples/blob/main/LICENSE)

### Inferences
- **Cost.** At $0.02/s, a mirror actively generating 4 hours a day costs ≈$288/day (≈$8.6k/month) in standard mode, double in fast mode. At 1 hour/day it is ≈$72/day (≈$2.2k/month). Decart's samples stress connecting only when a person or phone is present ("no credits used while idle") for this reason. These figures are calculated from the list price; no source states them.
- A self-hosted competitor shifts this to capex (GPU per mirror or a shared on-prem server) plus R&D. The break-even point depends on daily active minutes per mirror.

### Gaps
- Rate limits, concurrency limits and minimum billable duration: not stated.
- SLA and data-retention terms for Decart as processor: not found.
- The amount of free credits: not stated.

## 10. GitHub: DecartAI/tryon-examples — what the code actually does

### Takeaway
`github.com/DecartAI/tryon-examples` is an MIT-licensed set of eight TypeScript/Next.js 15 / React 19 client apps. Each streams the webcam over WebRTC to Decart's cloud model (`lucy-vton-latest`) and displays the returned AI video. It contains no local model. Optional helpers call OpenAI (prompting, fit validation) and FAL/Flux (garment extraction, "extreme precision"), and MediaPipe runs locally in the browser for person and pose detection. The last commit was 2026-10-06.

### Cited Findings
All points below are [VERIFIED BY INSPECTION] of a clone made on 2026-12-01. — [DecartAI/tryon-examples](https://github.com/DecartAI/tryon-examples)
- **Commit history.** First commit 2026-02-24. Last commit 2026-10-06, `074ee71` "chore: add third-party notices and disable image optimization (#18)".
  - The MIT LICENSE was added 2026-10-04 (`ebb64f8`). The main author is Tomer Shlasky (tomer@decart.ai).
  - The digital-mirror example was added 2026-03-18 (`7159614`).
  - The model switched from `lucy_2_rt` to `lucy-vton-latest` on 2026-04-09 (`fecca05`, SDK bumped to 0.0.59).
- **Examples.** ecommerce, standalone, person-detection, full-featured, digital-mirror, outfit-builder, mobile-fitting-room, mobile.
- **Dependencies** (per package.json):
  - `@decartai/sdk` pinned as "latest"; lockfiles resolve to 0.1.0 (digital-mirror) and 0.2.2 (mobile)
  - `next` 15.1.0, `react` ^19
  - `@mediapipe/tasks-vision` ^0.10.x (person-detection, full-featured, mobile, mobile-fitting-room)
  - `@fal-ai/client` ^1.2.1 (full-featured)
  - `qrcode.react` ^4.2.0 (digital-mirror)
  - THIRD_PARTY_NOTICES lists lightningcss (MPL-2.0) and libvips/sharp (LGPL-3.0).
- **Architecture (README).** "takes a live camera feed and a garment reference image, then streams back video of the person wearing that garment - all through a WebRTC connection".
  - Server routes: `/api/tokens` mints Decart client tokens; `/api/enhance-prompt` (OpenAI GPT-4o-mini); `/api/extract-clothing` (FAL Flux Klein 4B); `/api/extreme-precision` (FAL Flux Klein 9B + try-on LoRA); `/api/outfit-prompt` (GPT-4o-mini); `/api/validate-fit` (GPT-4o).
  - Environment variables: `DECART_API_KEY` (required), `OPENAI_API_KEY`, `FAL_KEY`.
- **Core call pattern.**

  ```ts
  client.realtime.connect(stream, { model: models.realtime("lucy-vton-latest"), onRemoteStream })
  ```

  followed by

  ```ts
  rtClient.setImage(garmentBlob, { prompt, enhance })
  ```

  to switch garments without reconnecting.
- **Digital mirror example.**
  - The display creates a session and shows a QR code; the phone claims the session at `/remote/{id}`.
  - Heartbeat every 5 s; release after 10 s of silence; sessions expire after 30 min idle; session state is kept in memory.
  - It connects to Decart only while a phone controller is active ("no credits used while idle").
  - Camera 1280×720 @ 20 fps is cropped to 720×1280 portrait via canvas `captureStream(20)`.
- **Mobile example.** Uses SDK `checkConnectivity()` before connecting, and an `onConnectionQuality` callback with "good/fair/poor/critical" verdicts and a limiting factor (bandwidth, latency, loss, stall, cpu).

### Inferences
- The repo is a reference client only. The digital-mirror example reproduces roughly 80% of LOOOK's visible software UX (QR phone control, portrait mirror, garment switching), but it depends entirely on the paid Decart cloud model.
- For a Decart-independent competitor, the reusable parts are the UX and session patterns and the MediaPipe presence gating. The MIT licence permits reuse. The generative model must be replaced.

### Gaps
- GitHub API metadata (stars, forks) was not retrievable through the session proxy; the repository was inspected via git clone.

## 11. Independent reviews or tests of Decart real-time try-on quality and latency

### Takeaway
No independent, methodical review or benchmark of Lucy VTON (or of LOOOK's mirror) measuring latency, fps or garment fidelity was found as of 2026-12-01. What exists are vendor claims, an SEO-style third-party page on Lucy 2.0, informal social reactions, and one trade-press opinion piece sceptical of smart-mirror image quality in general.

### Cited Findings
- **AI Founder Kit (third party, low reliability).** Claims edges stayed clean with rapid head movement, but artifacts appeared with sudden lighting changes, and reports "200ms+ latency at 1080p" for Lucy 2.0. The methodology is unclear; the page looks SEO-oriented. — [AI Founder Kit](https://aifounderkit.com/ai-tools/decart-real-time-video-generation/)
- **Lucy 2.5 write-ups** explicitly say their numbers "come from the product page, not our own benchmarks". — [DEV Community](https://dev.to/khuram_youraj_6c4b6780ae1/lucy-25-real-time-ai-video-editing-decarts-40ms-live-stream-revolution-1agl), [XiaoHu](https://best.xiaohu.ai/en/article/decart-lucy-2-5-realtime/)
- **Trade press on smart mirrors in general.** "digital mirrors still can't match the visual quality of traditional ones"; colour accuracy is crucial in premium retail. — [invidis](https://invidis.com/sixteen-nine/2026/03/31/loook-ai-generates-outfits-for-virtual-try-on-directly-from-product-images/)
- **Community projects.** Projects using Lucy VTON exist, e.g. "LiveLook — Real-time virtual try-on with gesture control, powered by Decart's Lucy VTON". They are not reviews. — [github.com/manas15/try-on](https://github.com/manas15/try-on)
- **Decart's own engagement metrics for Anywear (web try-on)** [VENDOR CLAIM, measured on its own network]: average session 7.8 min; 8.7 items tried per visit; 11.3% of try-ers clicked add-to-cart or buy-now. — [Anywear one-pager](https://anywear.decart.ai/one-pager)

### Inferences
- A competitor's report should treat all Decart and LOOOK performance figures as unverified marketing.
- To compare against a self-built system, run your own test: glass-to-glass latency (the Decart JS SDK ≥0.1.21 measures it automatically), delivered fps, garment-logo and print fidelity, colour accuracy, hands and occlusion, and long-session drift, all at a store-realistic network RTT.

### Gaps
- No independent latency or fps measurement.
- No user study or conversion study for LOOOK mirrors.
- No comparison of Lucy VTON against other real-time try-on systems.
