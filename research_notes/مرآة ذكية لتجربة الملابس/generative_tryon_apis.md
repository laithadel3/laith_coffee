# Generative-AI Virtual Try-On Platforms & APIs (FASHN, Alibaba, Google, Kling, Perfect Corp, Pixelcut, Botika, Veesual, Revery, Fit:Match, WeShop, ByteDance/Tencent, Korea/Japan)

Verification date for all links/facts below: **2026-12-01**. "Loaded" = page fetched successfully on 2026-12-01. "(search result; not opened)" = surfaced by web search only; treat as lower confidence. "unconfirmed" = not published / not found.

Bottom line for a smart-mirror project: **none of the generative try-on APIs below do true live, real-time video try-on.** All of them take a still photo of a person plus a garment photo and return a still image after roughly 5–55 seconds (where speed is published at all). Video outputs (Doppl, FASHN Image-to-Video, Kling AI Apparel Replicator, Botika video, Veesual VidCap) are **offline-generated short clips**, not live camera feeds.

---

## Q1. FASHN AI: API pricing, latency, resolution, models, video, HQ, open-weight licence

### Takeaway
FASHN sells a credit-based try-on API at **$0.075 per credit** (min $7.50). It has two try-on endpoints. **Try-On v1.6** costs 1 credit per image and takes about 5, 8 or 12–17 s depending on mode. **Try-On Max** (Preview, released 2026-01-26) costs 1–5 credits per image, outputs up to ~16 MP and takes about 10–55 s. FASHN also released **FASHN VTON v1.5** as Apache-2.0 open weights (972M parameters, 576×864 output, ~5 s on an H100, ~8 GB VRAM), so self-hosting is possible. FASHN has no live video try-on; its "Image to Video" endpoint animates an existing still. HQ is unconfirmed: sources conflict between Tel Aviv and London.

### Cited Findings
**16-criteria profile: FASHN AI**
1. **Country/HQ/parent:** Founded and run by husband-and-wife team Dan Bochman (AI/ML) and Aya Bochman. Self-funded and "building independently since 2023". The About page gives no HQ — [fashn.ai/about](https://fashn.ai/about) (loaded). HQ **conflicts**: StartupHub lists Tel Aviv, Israel (~10 staff) — [startuphub.ai](https://www.startuphub.ai/startups/fashn) (search result; not opened); Startupim lists London, UK — [startupim.com](https://startupim.com/company/fashn) (search result; not opened). **Treat HQ as unconfirmed.**
2. **Technology:** Image-to-image diffusion try-on: a person image plus a garment/product image produce a new image. v1.6 is "maskless" (`segmentation_free` defaults to true) and accepts `flat-lay` or `model` garment photos, with categories `tops`, `bottoms`, `one-pieces` or `auto` — [docs.fashn.ai/api-reference/tryon-v1-6](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded). Try-On Max takes `product_image` + `model_image` plus an optional text `prompt` (e.g., "tuck in shirt") — [docs.fashn.ai/api-reference/tryon-max](https://docs.fashn.ai/api-reference/tryon-max) (loaded).
3. **AI model:** API endpoints are `tryon-v1.6` and `tryon-max` ("Clothing Virtual Try-On (Try-On Max)… recommended for most applications"; "Try-On v1.6… fast, lightweight try-on for real-time, cost-sensitive use"). The open-weight model is **FASHN VTON v1.5**: 972M parameters, an MMDiT-tagged, **pixel-space** diffusion model (it works on RGB pixels with no VAE latent) and runs maskless — [docs.fashn.ai](https://docs.fashn.ai/) (loaded); [HF model card fashn-ai/fashn-vton-1.5](https://huggingface.co/fashn-ai/fashn-vton-1.5) (loaded via HF API; tags include `mmdit`, `pixel-space`, `license:apache-2.0`); [FASHN release blog](https://fashn.ai/blog/fashn-vton-1-5-open-source-release) (loaded).
4. **In-house vs third-party:** In-house; FASHN trains its own models. The release blog says v1.5 "can be trained from scratch for roughly $5,000–$10,000" — [fashn.ai blog](https://fashn.ai/blog/fashn-vton-1-5-open-source-release) (loaded). FASHN models are also resold on fal.ai (`fal-ai/fashn/tryon/v1.5`) — [fal.ai](https://fal.ai/models/fal-ai/fashn/tryon/v1.5) (search result; not opened).
5. **Live video vs images vs recorded video:** **Still images only** for try-on. The separate **Image to Video** endpoint "create[s] short videos from a single image". It animates an existing image (5 or 10 s clips) and **is not a try-on tool** — [docs.fashn.ai/api-reference/image-to-video](https://docs.fashn.ai/api-reference/image-to-video) (loaded). No live/streaming product was found.
6. **Speed (vendor-published, "typical"):**
   - **tryon-v1.6:** performance ≈5 s, balanced ≈8 s, quality ≈12–17 s — [tryon-v1-6 docs](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded).
   - **tryon-max:** fast+1k ≈10 s, balanced+2k ≈25 s, quality+4k ≈55 s, "varies with server load" — [tryon-max docs](https://docs.fashn.ai/api-reference/tryon-max) (loaded).
   - **Open-weight v1.5:** "~5 seconds on NVIDIA H100" — [HF README](https://huggingface.co/fashn-ai/fashn-vton-1.5) (loaded).
   - These are vendor figures, not independent measurements.
7. **Latency:** Same as above. The jobs are async (`POST /v1/run`, then poll for the result). For speed, FASHN recommends `performance` mode with JPEG output; JPEG is described as "faster response… suited to real-time consumer experiences" — [tryon-v1-6 docs](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded). No network round-trip or p95 figures are published.
8. **Output resolution & fidelity:**
   - **v1.6:** inputs are processed at **864×1296 px**; output resolution is not stated — [tryon-v1-6](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded).
   - **Max:** 1k ≈1 MP, 2k ≈4 MP, 4k ≈16 MP — [tryon-max](https://docs.fashn.ai/api-reference/tryon-max) (loaded).
   - **Open-weight v1.5:** output **576×864**. Its README admits this is "lower than some VAE-based architectures that support 1K+" — [HF](https://huggingface.co/fashn-ai/fashn-vton-1.5) (loaded).
   - Fidelity claims (logos, text, patterns) are marketing only; no independent benchmark was found.
9. **Garments from photos only?** Yes. Flat-lay or on-model garment photos are enough (`garment_photo_type: auto | flat-lay | model`) — [tryon-v1-6](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded).
10. **3D models needed?** No. The inputs are 2D images only (same docs).
11. **Client hardware:** For the API, any device that can upload an image over HTTPS. For self-hosting v1.5: a GPU with "~8GB VRAM", bf16 on Ampere+ (RTX 30xx/40xx, A100, H100); a "dedicated GPU [is] recommended"; it falls back to fp32 on CPU or older GPUs — [HF README](https://huggingface.co/fashn-ai/fashn-vton-1.5) (loaded); [GitHub README](https://github.com/fashn-AI/fashn-vton-1.5) (loaded raw).
12. **Pricing:**
    - **On-Demand API:** "$0.075/credit", minimum purchase $7.50 (100 credits), credits expire after 12 months, "Failed requests are never charged", no free credits — [fashn.ai/pricing](https://fashn.ai/pricing) (loaded).
    - **v1.6:** 1 credit per output image, so **$0.075/image** — [tryon-v1-6](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded).
    - **Try-On Max credits** — [tryon-max](https://docs.fashn.ai/api-reference/tryon-max) (loaded):

      | Mode | 1k | 2k | 4k |
      |---|---|---|---|
      | fast | 1 | 2 | 3 |
      | balanced | 2 | 3 | 4 |
      | quality | 3 | 4 | 5 |

      That works out to **$0.075–$0.375 per image**.
    - **Image-to-Video:** 1–12 credits (5 s @480p = 1 credit; 10 s @1080p = 12 credits), i.e. **$0.075–$0.90 per clip** — [image-to-video](https://docs.fashn.ai/api-reference/image-to-video) (loaded).
    - **App (not API) subscriptions:** Basic $19/mo, Pro $49/mo, Agency $99/mo — [fashn.ai/pricing](https://fashn.ai/pricing) (loaded).
13. **API/SDK & docs:** REST API documented at [docs.fashn.ai](https://docs.fashn.ai/) (loaded). Endpoints include Try-On Max, Try-On v1.6, Product to Model, Model Create, Face to Model, Model Swap, Edit, Reframe, Background Remove, Image to Video and Agent Images (Experimental).
14. **Commercial use terms:** On-Demand includes a "Commercial use license". FASHN says it does not train on customer content unless the customer opts in under a separate agreement — [fashn.ai/pricing](https://fashn.ai/pricing) (loaded). With `return_base64`, outputs are kept ≤60 min; CDN URLs last 3 days — [tryon-v1-6](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded).
15. **Offline / self-hosting:** **Yes, for FASHN VTON v1.5 (Apache-2.0)**. The HF card lists `license: apache-2.0`; the model was created on HF 2026-01-18 and last modified 2026-02-01 — [HF model card](https://huggingface.co/fashn-ai/fashn-vton-1.5) (loaded); [GitHub](https://github.com/fashn-AI/fashn-vton-1.5) (loaded raw, Apache-2.0 badge). Weights download is "~2 GB total" (GitHub README). The pipeline also uses **FASHN Human Parser**, which has its own licence link — [github.com/fashn-AI/fashn-human-parser](https://github.com/fashn-AI/fashn-human-parser) (not opened; verify its licence separately). One FASHN comparison guide lists v1.5 as CC BY-NC-SA 4.0, which contradicts the official HF and GitHub Apache-2.0 tags — [fashn.ai blog comparison](https://fashn.ai/blog/comparing-the-top-4-open-source-virtual-try-on-viton-models) (search result; not opened). The production models (v1.6, Max) are **not** open.
16. **Strengths & weaknesses:**
    - Strengths: transparent per-image pricing; published latency per mode; up to 4k output; open-weight fallback for offline or edge-server use; no 3D assets needed; failed calls are free.
    - Weaknesses: still images only; 5–55 s per image is not live; Try-On Max is still "Preview"; HQ and corporate details are thin (small bootstrapped team); open-weight output is low resolution (576×864).

### Inferences
- For a mirror kiosk, **tryon-v1.6 in performance mode + JPEG (≈5 s, $0.075)** is the cheapest and fastest hosted FASHN option. **Try-On Max quality 4k (≈55 s, $0.375)** suits a "print/send to phone" premium shot, not an interactive loop.
- Self-hosting v1.5 on one H100 at ~5 s per image gives roughly 720 images per GPU-hour if run sequentially. The cost per image is the GPU hourly cost divided by about 720. GPU rental prices were not researched here.

### Gaps
- FASHN HQ country (conflicting third-party sources; no official statement found).
- The architecture and parameter count of the production models (v1.6 / Max) are not published.
- No independent benchmark of fidelity or latency was found; all speed figures come from the vendor.
- The FASHN Human Parser licence was not checked.

---

## Q2. Alibaba Cloud: exact product names, pricing, international availability, video, OutfitAnyone status

### Takeaway
Alibaba's dedicated try-on APIs in Model Studio / Bailian (百炼) were **"AI试衣" (OutfitAnyone)**:

| Model | Price |
|---|---|
| `aitryon` (basic) | 0.20 CNY/image |
| `aitryon-plus` | 0.50 CNY/image |
| `aitryon-refiner` | from 0.30 CNY, tiered |
| `aitryon-parsing-v1` | 0.004 CNY |

All four were **scheduled for retirement on 2026-10-10**. As of 2026-12-01, every try-on doc URL redirects to the generic model list. The recommended replacements are general image-editing models: **qwen-image-3.0** at 0.18 CNY/image in China, or **qwen-image-2.0** at $0.035/image in the international (Singapore) list. These are not dedicated try-on endpoints. The try-on APIs were documented as **China (Beijing) region only**. They were image-only; no Alibaba video try-on API was found. OutfitAnyone was **never open-sourced**: its GitHub repo only points to hosted demos.

### Cited Findings
**Retirement / current status (most important)**
- The Qwen/Bailian platform retirement notice lists aitryon (0.2 元/张), aitryon-plus (0.5 元/张), aitryon-refiner ("tiered billing from 0.3 元/张") and aitryon-parsing-v1 (0.004 元/张). All are to be retired at "北京时间 2026-10-10 00:00:00 (以实际变更时间为准)", with recommended replacement **qwen-image-3.0 @ 0.18 元/张** — [platform.qianwenai.com changelog](https://platform.qianwenai.com/docs/changelog/model-deprecations/old-models) (loaded).
- The Alibaba Cloud international notice dated **Jul 09, 2026**: "Model Studio will retire the models listed… on October 10, 2026". It lists **aitryon-parsing-v1 → qwen-image-2.0 ($0.035/image)** and **aitryon-plus → qwen-image-2.0 ($0.035/image)**, priced on a Singapore basis — [alibabacloud.com notice](https://www.alibabacloud.com/en/notice/model_studio_notice_of_retirement_for_selected_legacy_longtail_models_7d4?_p_lc=1) (loaded; page truncated, so aitryon/refiner rows may be in the unread part). **Conflict:** the China page names qwen-image-3.0 as the replacement; the international notice names qwen-image-2.0.
- On 2026-12-01, the following URLs all HTTP-redirect to the generic model-list page (`/model-studio/models`), consistent with removal (verified with curl):
  - [help.aliyun.com/zh/model-studio/billing-for-outfitanyone](https://help.aliyun.com/zh/model-studio/billing-for-outfitanyone)
  - [.../aitryon-plus-api](https://help.aliyun.com/zh/model-studio/aitryon-plus-api)
  - [.../outfitanyone-api](https://help.aliyun.com/zh/model-studio/outfitanyone-api)
  - [.../aitryon](https://help.aliyun.com/zh/model-studio/aitryon)
  - [alibabacloud.com/help/en/model-studio/aitryon-plus-api](https://www.alibabacloud.com/help/en/model-studio/aitryon-plus-api)
- The current Model Studio model list (updated Nov 27, 2026) shows vision models qwen-image-3.0-pro, wan2.7-image-pro, happyhorse-1.1 (t2v/i2v/r2v), happyhorse-1.0-video-edit and wan3.0-video. There is **no try-on model** — [alibabacloud.com/help/en/model-studio/models](https://www.alibabacloud.com/help/en/model-studio/models) (loaded via redirect).

**Historical specs (from search-index snippets of the now-removed pages; cannot be re-verified live)**
- **Free tier and rate limits:** 400 free images per model; 10 RPS task submission; 5 concurrent tasks — search snippets of [help.aliyun.com billing page](https://help.aliyun.com/zh/model-studio/billing-for-outfitanyone) (now redirects).
- **Region:** the docs "only apply to China (Beijing) region" — same snippets; also [aitryon-plus-api](https://help.aliyun.com/zh/model-studio/aitryon-plus-api) (now redirects).
- **International price:** aitryon-plus at $0.071677/image on English/Portuguese pages — snippet of [alibabacloud.com/help/en/model-studio/aitryon-plus-api](https://www.alibabacloud.com/help/en/model-studio/aitryon-plus-api) (now redirects). This conflicts with the "Beijing only" note; international availability is **unconfirmed**.
- **Inputs and behaviour:** a flat-lay garment image plus a front-facing full-body photo; tops, bottoms, sets and dresses supported. Plus had better clarity, fabric texture and logo reproduction but was slower. Async flow: create task → `task_id` → poll — search summaries of the Aliyun docs and a [CSDN tutorial](https://adg.csdn.net/6953368f5b9f5f31781bdd15.html) (search result; not opened).
- **Migration:** "aitryon-plus fully compatible with aitryon calls; change `model` field only" — snippet of the aitryon-plus doc (now redirects).

**OutfitAnyone open-source status**
- The GitHub README (HumanAIGC/OutfitAnyone) only announces "OutfitAnyone v0.9" **demos** on ModelScope (魔搭) and Hugging Face. It also notes the demo was limited to uploading clothing images on preset AI-generated models "to prevent the malicious use of personal photos" — [raw README](https://raw.githubusercontent.com/HumanAIGC/OutfitAnyone/main/README.md) (loaded). No weights or inference code were found, so it is **not open-source** in the usable sense.

**Wan / Qwen-based try-on**
- No dedicated "Wan try-on" API was found. Try-on on Alibaba now means prompting general image-edit models (qwen-image-2.0/3.0, wan2.7-image-pro) with person and garment references. Garment fidelity for this use is **unconfirmed**.

**16-criteria profile: Alibaba Cloud AI试衣 (historical) / successors**
1. **HQ/parent:** Alibaba Cloud (Alibaba Group), China.
2. **Technology:** Generative image try-on: garment image + person image → image.
3. **AI model:** OutfitAnyone-derived `aitryon`, `aitryon-plus`, plus `aitryon-refiner` and `aitryon-parsing-v1` (segmentation).
4. **In-house vs third-party:** In-house (Alibaba research, HumanAIGC).
5. **Live video?** No; still images only.
6. **Speed:** unconfirmed (no published seconds).
7. **Latency:** async task; unconfirmed.
8. **Resolution:** unconfirmed.
9. **Garments from photos only?** Yes (flat-lay).
10. **3D needed?** No.
11. **Client hardware:** any device that can upload photos.
12. **Pricing:** 0.20 / 0.50 CNY per image (retired). Successor qwen-image-3.0 is 0.18 CNY; qwen-image-2.0 is $0.035 international.
13. **API:** DashScope async REST (docs now removed).
14. **Commercial terms:** standard Alibaba Cloud Model Studio terms (not reviewed).
15. **Self-hosting:** No.
16. **Strengths & weaknesses:** Cheapest dedicated try-on per image, but **retired as of 2026-10-10**, Beijing-only, and OutfitAnyone weights were never released.

### Inferences
- For a project starting in December 2026, the Alibaba "AI试衣" API should be treated as **discontinued**. Any Alibaba option now means generic Qwen-Image/Wan image editing at about $0.035/image (international), with no try-on-specific guarantees for garment fidelity.

### Gaps
- Whether the retirement actually executed on 2026-10-10. The notices say "subject to actual change time"; the doc redirects strongly suggest yes, but no "retired" confirmation was found.
- Published latency and resolution for aitryon / aitryon-plus.
- Whether any Alibaba video try-on exists. None was found; the Wan/HappyHorse video models are general-purpose.
- The rows for aitryon and aitryon-refiner in the international notice (page truncated).

---

## Q3. Google: Vertex AI Virtual Try-On, Google Search/Shopping try-on, Doppl

### Takeaway
**Vertex AI `virtual-try-on-001`** is **GA**:

| Item | Value |
|---|---|
| Release date | 2026-01-20 |
| Discontinuation date | 2027-01-20 |
| Price | **$0.06 per image** |
| Inputs | 1 person image + 1 clothing image |
| Outputs | up to 4 images at the same resolution and aspect ratio as the input |
| Quota | 50 requests/min per region |
| Provenance | C2PA Content Credentials and digital watermarking |

It replaced the preview `virtual-try-on-preview-08-04`. **Google Search/Shopping "Try it on"** is a consumer feature in 18 countries (selfie mode is US-only, using Nano Banana) and has no API. **Doppl** is a US-only Google Labs app: it makes still try-ons and **AI-generated (offline) video clips** of you in the outfit, and since Dec 2025 has a shoppable AI-video feed. It has **no live-camera try-on**. Google publishes no latency numbers.

### Cited Findings
**Vertex AI Virtual Try-On (developer API)**
- **Model page facts:** Model ID `virtual-try-on-001`; "Launch stage: GA"; "Release date: January 20, 2026"; "Discontinuation date: January 20, 2027"; prompt language English; quota "Regional online prediction requests per base model per minute: 50". Inputs and outputs are images; max 10 MB; max 4 output images per prompt; aspect ratio and resolution "Same as input image"; PNG/JPEG. Capabilities: digital watermarking and verification, user-configurable safety settings, person generation, Content Credentials (C2PA). Usage type listed: Provisioned Throughput. Page last updated 2026-11-10 — [docs.cloud.google.com virtual-try-on-001](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/virtual-try-on-001) (loaded).
- **Price:** "Virtual Try-On — Create images of people wearing different clothes — 1 image of a person and 1 image of clothing — Image — **$0.06**" (USD), in the Imagen section — [cloud.google.com Vertex AI pricing](https://cloud.google.com/vertex-ai/generative-ai/pricing) (loaded).
- **Request shape:** `POST …/publishers/google/models/virtual-try-on-001:predict` with `personImage`, `productImages[]`, `sampleCount` and optional `storageUri`. The doc describes "an image of a person and an image of a clothing product" — [Generate Virtual Try-On images](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/generate-virtual-try-on-images) (loaded; last updated 2026-11-10).
- **Preview predecessor:** the preview page `virtual-try-on-preview-08-04` still loads — [docs.cloud.google.com preview page](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/virtual-try-on-preview-08-04) (loaded). Release notes say virtual-try-on-001 replaces virtual-try-on-preview-08-04 (GA note around Jan/Feb 2026) — [Vertex AI release notes](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) (search result; not opened; exact GA-announcement date conflicts between Jan 23 and Feb 26, 2026).
- **Regions:** listed across US, Europe, Asia-Pacific and Middle East regions (e.g., us-central1, europe-west1, asia-northeast1) per a search summary of Google docs. **Not verified** on a loaded page; treat the region list as unconfirmed.

**Google Search / Shopping "Try it on" (consumer, no API)**
- **Eligibility:** you must "Be in Argentina, Australia, Brazil, Canada, Chile, Colombia, Hong Kong, India, Indonesia, Japan, Malaysia, Mexico, New Zealand, Philippines, Singapore, South Korea, UK, or the US", be 18+, and be logged in. It works for "any top, bottom, or dress"; "Lingerie, bathing suits, and accessories aren't supported". "If you're in the US, you can also use a selfie with the Nano Banana AI model to generate a digital version of yourself" — [support.google.com Google Shopping Help](https://support.google.com/googleshopping/answer/16253678?hl=en) (loaded).
- **Selfie mode:** launched 2025-12-11 in the US, using Nano Banana (Gemini 2.5 Flash Image) to build a full-body image from a selfie. The try-on feature itself first launched in July 2025 — [TechCrunch 2025-12-11](https://techcrunch.com/2025/12/11/googles-ai-try-on-feature-for-clothes-now-works-with-just-a-selfie/) (search result; not opened).

**Doppl (Google Labs app)**
- **Launch:** 2025-06-26 on iOS and Android, US only. It shows outfits on "a digital, animated version of you" and turns static try-ons into **AI-generated videos**. Users upload a full-body photo and outfit photos or screenshots. Google's disclaimer: "Fit, appearance and clothing details may not always be accurate." The page does not mention a live camera and does not name the model — [blog.google Doppl](https://blog.google/innovation-and-ai/models-and-research/google-labs/doppl/) (loaded).
- **Discovery feed:** 2025-12-08, a shoppable discovery feed of AI-generated product videos; US, 18+ — [blog.google Doppl discovery feed](https://blog.google/innovation-and-ai/models-and-research/google-labs/discover-new-outfits-try-them-on-and-shop-from-doppls-new-discovery-feed/) (search result; not opened); [TechCrunch 2025-12-08](https://techcrunch.com/2025/12/08/googles-ai-try-on-app-doppl-adds-a-shoppable-discovery-feed) (search result; not opened).

**16-criteria profile: Google Vertex AI Virtual Try-On**
1. **HQ/parent:** Google Cloud (Alphabet), USA.
2. **Technology:** Generative image try-on (person + product → image).
3. **AI model:** `virtual-try-on-001`, documented under the Imagen family.
4. **In-house vs third-party:** In-house (Google).
5. **Live video?** No; still images only. Doppl's video is offline-generated.
6. **Speed:** unconfirmed (not published).
7. **Latency:** synchronous `predict` call; no published latency.
8. **Resolution:** same as the input image (max 10 MB); up to 4 samples.
9. **Garments from photos only?** Yes ("image of a clothing product").
10. **3D needed?** No.
11. **Client hardware:** any device that can upload photos; Google Cloud project and auth required.
12. **Pricing:** $0.06/image. Model page lists Provisioned Throughput as the supported usage type.
13. **API/SDK:** Vertex AI REST, Python Gen AI SDK, Colab — [docs](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/generate-virtual-try-on-images) (loaded).
14. **Commercial terms:** Google Cloud service terms (not reviewed). Outputs carry C2PA credentials and a watermark.
15. **Self-hosting:** No.
16. **Strengths & weaknesses:**
    - Strengths: GA status; low price; big-vendor SLA ecosystem; provenance watermarking.
    - Weaknesses: scheduled discontinuation 2027-01-20 (version churn); no latency figures; English prompts only; regional quota of 50 RPM; consumer features (Search try-on, Doppl) have no API and are geo-restricted.

### Inferences
- Vertex VTO is the cheapest GA hosted try-on API verified here ($0.06/image). The 2027-01-20 discontinuation date means an integrator should plan to migrate to a successor model within about 13 months.
- Doppl shows Google can produce "you wearing it, moving" clips, but only as offline generation in a consumer app. This is not exposed as a live or streaming capability.

### Gaps
- Vertex VTO latency (seconds per image) is not published; no independent measurement was found.
- The exact supported region list and garment categories for `virtual-try-on-001` were not verified on a loaded page.
- Whether Doppl uses Veo or another named model (not disclosed).
- Any Doppl or Search try-on expansion beyond the listed countries during 2026 (none found).

---

## Q4. Other notable generative try-on providers (verified)

### Takeaway
There are verified hosted try-on APIs with public per-image pricing:

| Provider | Price per image |
|---|---|
| **Kling AI Solution API "Virtual Try-on"** | $0.112 at 1K |
| **Pixelcut** | $0.10 |
| **Perfect Corp YouCam AI Clothes** | ~$0.092–0.11 |

**Botika** is a brand-content platform (on-model photos and video) with API access only on Enterprise. **Veesual** (Paris) now markets mainly "VidCap AI" image animation. **Revery AI** and **WeShop** offer try-on, but their API pricing is unverified. **Fit:Match** is LiDAR 3D body-scanning for fit and sizing, **not** generative try-on. No official ByteDance (Volcengine) or Tencent dedicated try-on API was found. In Korea, **Samatti "Ottok VTON"** powers Barbour Korea's photo-upload try-on. For Japan, the main verified offering is Perfect Corp's YouCam "AI服試着ツール". No provider offers live video try-on.

### Cited Findings
**Kling AI (Kuaishou; Kling API platform)**
- **New endpoint:** "Virtual Try-on (virtual_try_on)" at `POST /solutions/virtual_try_on`, async with polling or `callback_url`. Inputs are exactly 1 `product_image` and 1 `person_image`. On-model, mannequin and flat-lay garment photos are supported. Toggles: `keep_face`, `keep_pose`, `keep_background` (all default true). Inputs must be JPG/PNG/WebP, longest side ≤2048 px, shortest >300 px, ≤10 MB. Outputs are images; result URLs are "cleared after 30 days" — [kling.ai Solution API Virtual Try-on](https://kling.ai/document-api/api/ecommerce-replication/virtual-try-on.md) (loaded).
- **Price:** "Virtual Try-On | Per image | 1K | **32 Units ($0.112) / image**" — [kling.ai e-commerce solution pricing](https://kling.ai/document-api/pricing/solutions/ecommerce.md) (loaded).
- **Same price table, video products (recorded/generated, not live):**
  - "AI Apparel Replicator": $0.238/s (720p) – $0.28/s (1080p) for narration; $0.182–$0.238/s for talking head.
  - "Video Commerce": $0.14–$0.224/s.
  - Source: [kling.ai e-commerce pricing](https://kling.ai/document-api/pricing/solutions/ecommerce.md) (loaded).
- **Legacy Kolors try-on:** the older `kolors-virtual-try-on-v1` / `v1-5` image API no longer appears in Kling's doc index ([llms.txt](https://kling.ai/document-api/llms.txt), loaded). A search summary claimed Kling's docs set its retirement for **2026-09-15**, recommending Kling Image 3.0/3.0 Omni; **not verified** on a loaded page. Resellers listed it at about $0.07/image — [PiAPI](https://piapi.ai/en/kling-api), [CometAPI](https://www.cometapi.com/models/kling/kling-virtual-try-on/) (search results; not opened).
- **Kling Image 3.0 (general model):** $0.028/image — [kling.ai image pricing](https://kling.ai/document-api/pricing/base/image.md) (loaded).
- **Parent company:** Kling is Kuaishou's AI platform (widely known). Not re-verified on an official page this session.
- **Unpublished:** latency/seconds per image; any self-hosting option (none found).

**Perfect Corp (YouCam API; "AI Clothes Virtual Try-On" / "AI Clothes Changer API")**
- **Pricing:**
  - "2 units per generated result".
  - $24/month subscription for 500 units, i.e. 250 try-ons at **$0.096 each**.
  - Pay-as-you-go: $27.50 for 500 units, **$0.11 per result**.
  - Higher volume: ≈$0.092 per result at $0.046/unit.
  - 40 free trial units.
  - The blog warns that pricing "may change".
  - Source: [perfectcorp.com blog: virtual-try-on-api-pricing](https://www.perfectcorp.com/business/blog/ai-clothes/virtual-try-on-api-pricing) (loaded; vendor blog).
- **Launch:** genAI clothes try-on for websites, apps and API, May 2025 — [Business Wire 2025-05-23](https://businesswire.com/news/home/20250523976398/en/Available-Now---Perfect-Corp.-Debuts-New-GenAI-Clothes-Virtual-Try-On-for-Brand-and-Retailer-Websites-Apps-and-API) (search result; not opened).
- **Jan 2026:** nine new modular fashion APIs — [Business Wire 2026-01-15](https://www.businesswire.com/news/home/20260115898437/en/Perfect-Corp.-Unveils-Range-of-New-Modular-APIs-to-Power-Next-Generation-of-Fashion-Virtual-Try-On-Experiences-Powered-by-Generative-AI/) (returned HTTP 403 to automated fetch; not verified).
- **Japan release (2025-06-20):** "AI服試着ツール", one photo, try-on "数秒以内に" (within seconds; **marketing claim**), delivered via app, web and API — [commercepick.com](https://www.commercepick.com/archives/67925) (loaded).
- **Aug 26, 2026 update:** adds outerwear layering and standalone shoe try-on. Pricing is by sales contact. The company lists bases in Japan, North America, Europe, China, Taiwan and India — [netshop.impress.co.jp PR](https://netshop.impress.co.jp/r/prtimes/items/000000274.000066482) (loaded).
- **API product page:** [yce.perfectcorp.com AI Clothes Changer API](https://yce.perfectcorp.com/ai-api/products/ai-clothes-changer-api) (loaded HTTP 200; specs not extracted).
- **Unconfirmed:** HQ (widely reported as Taiwan / NYSE-listed; not verified this session); resolution; measured latency.

**Pixelcut**
- **Try-On API:** "10 Credits per image = **$0.1 per image**". Claims: realistic draping, detail preservation, garment transfer from one person to another. Privacy: "Zero input image data retention", "Output images deleted from CDN within 24 hours", "never used for model training" — [pixelcut.ai/api/try-on](https://www.pixelcut.ai/api/try-on) (loaded).
- **Credits and plans:** credits cost $0.01 each, with 100 free credits on signup. Monthly plans run from $10 (1,000 credits) to $10,000 (1,000,000 credits). "Credit costs can change over time" — [Pixelcut API pricing docs](https://www.pixelcut.ai/docs/developer-guide/getting-started/pricing.md) (loaded).
- **Unconfirmed:** HQ (pixelcut.ai/about returned 404); model used; latency; resolution.

**Botika**
- **Product:** "AI operating system for fashion content" that turns flat lays, ghost-mannequin and product photos into **on-model images and video** with "150+ AI models". It is aimed at brand catalog content, not shopper try-on.
- **Plans (billed yearly):** $20/mo Personal (10,080 credits upfront), $48/mo Pro (26,400 credits), $80/mo (48,000 credits).
- **Credits per action:** on-model photo 20 (Fast 1K), 30 (Standard 2K), 40 (High 4K) or 80 (Max 4K); a 5-second video from any image costs 130 credits.
- **API and rights:** "Enterprise adds… API access". The page states "Commercial use of your generated content across every channel".
- Source: [botika.io/pricing](https://botika.io/pricing) (loaded).
- **HQ conflict:** Israel per directories vs US per the Shopify listing — [stork.ai](https://www.stork.ai/en/botika), [apps.shopify.com/botika](https://apps.shopify.com/botika) (search results; not opened).

**Veesual**
- **Company:** Paris, founded 2020 by Maxime Patte and Damien Meurisse; raised a $7.5M seed in 2024, led by AXA Venture Partners with Techstars. Mix&Match lets shoppers style outfits **on preset models** using 2D garment images — [FashionUnited 2024-04-18](https://fashionunited.com/executive/management/veesual-raises-7-5-million-us-dollars-and-announces-us-expansion/2024041859477) (search result; not opened).
- **Current homepage (2026-12-01):** leads with "**VidCap AI by Veesual** — Image Animation At Scale… turn static visuals into short… videos" — [veesual.ai](https://www.veesual.ai/) (loaded). This suggests a product pivot toward offline image-to-video.

**Revery AI**
- Virtual dressing room / try-on API that works "using only 2-D images" — [Product Hunt](https://www.producthunt.com/p/revery/revery) (search result; not opened). Linked to the University of Illinois Research Park — [researchpark.illinois.edu](https://researchpark.illinois.edu/?p=20872) (search result; not opened).
- Pricing is **unconfirmed**: a third party lists $50/month (yearly) — [spotsaas.com](https://spotsaas.com/product/revery) (search result; not opened; possibly stale).

**Fit:Match (FIT:MATCH): not generative try-on**
- Fort Lauderdale, FL. Uses LiDAR and computer vision (Intel RealSense L515) to build a 3D body model for size and fit recommendations. Pilots include Savage X Fenty and Macy's bra-fitting — [Intel Network Builders PDF](https://builders.intel.com/docs/networkbuilders/revolutionizing-the-fitting-room-experience-with-3d-body-mapping-fit-match-ai-1717497998.pdf) (search result; not opened); [Glossy](https://www.glossy.co/fashion/the-new-iphone-and-interest-from-brands-like-savage-x-fenty-are-boosting-fit-technology) (search result; not opened).
- Relevant to a mirror as a **fit/size** layer, not as image generation. It requires a depth sensor or LiDAR.

**WeShop AI**
- AI studio for product and model images. Plans (annual billing) reportedly: Pro $7.99/mo, Ultra $36/mo, Enterprise $365.6/mo. "Standard Agents API" comes with Ultra and "Premium Agents API" with Enterprise — [weshop.ai member page](https://www.weshop.ai/hi/member) (search result; not opened).
- WeShop's blog announced a "lower cost" virtual try-on price change, with figures not retrieved — [weshop.ai blog](https://www.weshop.ai/blog/?p=10681) (search result; not opened).
- Per-try-on API price: **unconfirmed**.

**ByteDance / Tencent**
- **ByteDance:** no official dedicated Volcengine (火山引擎/方舟) try-on API was found. Try-on is done by prompting **Seedream 5.0 Pro Edit** with person and garment references via third-party reseller Atlas Cloud (`bytedance/seedream-v5.0-pro/edit`) — [atlascloud.ai blog](https://www.atlascloud.ai/blog/tips/virtual-try-on) (search result; not opened). Dreamina (CapCut) has a consumer "AI virtual try-on" page — [dreamina.capcut.com](https://dreamina.capcut.com/zh-tw/create/ai-virtual-try-on) (search result; not opened).
- **Tencent:** no official try-on API was found. A Tencent Cloud developer article builds try-on with the **open-source IDM-VTON** model — [cloud.tencent.com developer article](https://cloud.tencent.com/developer/article/2461008) (search result; not opened).

**Korea / Japan**
- **Korea (Korea Times, 2026-05-22):** LF launched an AI virtual fitting service for **Barbour Korea** in April 2026 using **Ottok VTON** by fashion-AI firm **Samatti**. Shoppers upload their own photo, click "AI fitting" and get a "simulated image" showing patterns, textures and silhouette. Musinsa Used uses "AI image fitting" on models. API availability and pricing are not stated — [koreatimes.co.kr](https://www.koreatimes.co.kr/amp/business/companies/20260522/ai-reshapes-koreas-fashion-retail-manufacturing-landscape) (loaded).
- **Japan:** Perfect Corp's Japanese unit (パーフェクト株式会社) offers the AI服試着ツール via API — [commercepick.com](https://www.commercepick.com/archives/67925) (loaded). Silver Egg Technology reportedly launched a SaaS "Try-oooon!!" (selfie → try-on image) on 2026-03-30 — [ecnomikata.com](https://ecnomikata.com/ecnews/50077/) (search result; not opened; **unverified**).

**16-criteria quick profiles (other providers)**

| Criterion | Kling Solution VTO | Perfect Corp AI Clothes | Pixelcut Try-On | Botika |
|---|---|---|---|---|
| 1 HQ/parent | Kuaishou (China); parent attribution not re-verified | HQ unverified; bases in JP/NA/EU/CN/TW/IN | unconfirmed | Israel vs US (conflict) |
| 2 Technology | generative image try-on | generative image try-on | generative image try-on | generative on-model images and video |
| 3 Model | unnamed ("virtual_try_on") | unnamed | unnamed | unnamed |
| 4 In-house? | in-house (presumed) | in-house (presumed) | unconfirmed | unconfirmed |
| 5 Live video? | No; images | No; images | No; images | No; images + 5 s offline clips |
| 6–7 Speed / latency | unpublished; async | "within seconds" (marketing) | unpublished | unpublished |
| 8 Resolution | 1K | unconfirmed | unconfirmed | 1K / 2K / 4K |
| 9 Garment photos only? | yes (flat-lay, mannequin, on-model) | yes (worn, alone or flat) | yes | yes |
| 10 3D needed? | no | no | no | no |
| 11 Client hardware | any uploader | any uploader | any uploader | any uploader |
| 12 Price | $0.112/image | $0.092–0.11/result | $0.10/image | ~$0.69 per 2K photo (see Inferences) |
| 13 API docs | kling.ai/document-api | yce.perfectcorp.com | pixelcut.ai/docs | Enterprise only |
| 14 Commercial terms | not reviewed | not reviewed | no training; outputs deleted in 24 h | commercial use stated |
| 15 Self-host? | no | no | no | no |

### Inferences
- **Botika effective price:** $20/mo billed yearly is $240 for 10,080 credits, about $0.024 per credit. A Standard 2K on-model photo at 30 credits therefore costs about **$0.71**. This is an inference from the pricing page; Botika targets catalog content, not per-shopper try-on.
- The market has converged on **$0.06–$0.11 per hosted try-on image**:
  - Google: $0.06
  - FASHN v1.6: $0.075
  - Perfect Corp: $0.092–0.11
  - Pixelcut: $0.10
  - Kling: $0.112
- Generic image-edit models are cheaper but not try-on-specialised: Alibaba qwen-image-2.0 at $0.035, Kling Image 3.0 at $0.028.
- Several 2026 events signal **churn**: Alibaba retired its try-on models, Kling's Kolors try-on was apparently replaced, Google VTO has a 2027 end date, and Veesual pivoted. Abstracting the provider behind an adapter layer is prudent.

### Gaps
- No provider in this group publishes seconds-per-image or measured latency.
- WeShop and Revery API per-call prices are unconfirmed.
- Silver Egg "Try-oooon!!" details are unverified.
- Samatti / Ottok VTON API availability and pricing are unknown.
- Pixelcut and Perfect Corp HQs were not verified this session.
- Kolors try-on retirement date (2026-09-15) is not verified on a loaded page.
- Licence and commercial terms of each provider were not reviewed in depth.

---

## Q5. Is ANY of these real-time live video?

### Takeaway
**No.** Every verified provider is **image-in → image-out**: one person photo plus one garment photo, processed asynchronously or synchronously in seconds. A few add **offline-generated video clips**: Doppl (AI-generated video of you), FASHN Image-to-Video (5/10 s), Kling AI Apparel Replicator and Video Commerce (billed per output second), Botika 5 s videos, and Veesual VidCap. None offers a live, frame-by-frame camera try-on.

### Cited Findings
- FASHN "Try-On v1.6" is marketed as "for real-time… use", yet its own docs show ≈5 s (performance) to 12–17 s (quality) per image — [docs.fashn.ai](https://docs.fashn.ai/); [tryon-v1-6](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded). "Real-time" here means interactive e-commerce latency, **not** live video.
- FASHN Image to Video "create[s] short videos from a single image", 5 or 10 s at 480p–1080p, and is "not a try-on tool" — [image-to-video](https://docs.fashn.ai/api-reference/image-to-video) (loaded).
- Google Vertex VTO is images in and images out — [virtual-try-on-001](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/virtual-try-on-001) (loaded). Doppl generates "AI-generated videos" from static try-ons, and no live camera is mentioned — [blog.google Doppl](https://blog.google/innovation-and-ai/models-and-research/google-labs/doppl/) (loaded).
- Kling video e-commerce products are billed "Per second (Total duration = Output duration)", i.e. generated clips — [kling.ai e-commerce pricing](https://kling.ai/document-api/pricing/solutions/ecommerce.md) (loaded).
- Botika: "Video 5 seconds, from any image — 130 credits" — [botika.io/pricing](https://botika.io/pricing) (loaded).
- Veesual: "VidCap AI… turn static visuals into short… videos" — [veesual.ai](https://www.veesual.ai/) (loaded).

### Inferences
- A smart mirror built on these APIs would work as **"capture still → wait ~5–60 s → show photoreal still (optionally a pre-rendered clip)"**. Live mirror-style overlay at 25–30 fps would need a different technology class, such as AR/3D garment rendering or body-tracking overlays, which is outside this scope.
- At about 5 s per image, even the fastest option (FASHN v1.6 performance mode, or self-hosted v1.5 on an H100) runs at ≈0.2 images/s. That is about 150× slower than 30 fps video.

### Gaps
- No vendor publishes frames-per-second figures, because none offers streaming.
- No independent latency measurements were found for Google, Kling, Pixelcut or Perfect Corp.

---

## Q6. Typical seconds-per-image and cost per customer session

### Takeaway
The only vendor-published speeds are FASHN's: **≈5–17 s** (v1.6) and **≈10–55 s** (Try-On Max); the open-weight v1.5 takes ≈5 s on an H100. Other vendors publish nothing, or only "within seconds" marketing. Hosted prices run **$0.06–$0.11 per image** for standard quality, so a typical **5–10 try-on session costs about $0.30–$1.10**, and up to ~$3.75 for ten 4k FASHN Max images.

### Cited Findings
**Published speed per image**

| Provider / mode | Seconds per image | Source |
|---|---|---|
| FASHN v1.6 performance | ≈5 | [docs.fashn.ai tryon-v1-6](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded) |
| FASHN v1.6 balanced | ≈8 | same |
| FASHN v1.6 quality | ≈12–17 | same |
| FASHN Max fast 1k | ≈10 | [docs.fashn.ai tryon-max](https://docs.fashn.ai/api-reference/tryon-max) (loaded) |
| FASHN Max balanced 2k | ≈25 | same |
| FASHN Max quality 4k | ≈55 | same |
| FASHN VTON v1.5 self-hosted (H100) | ≈5 | [HF](https://huggingface.co/fashn-ai/fashn-vton-1.5) (loaded) |
| Perfect Corp | "数秒以内" (within seconds; marketing) | [commercepick](https://www.commercepick.com/archives/67925) (loaded) |
| Google, Kling, Pixelcut, Alibaba | unpublished | — |

**Price per image (hosted)**

| Provider | Price | Source |
|---|---|---|
| Google Vertex VTO | $0.06 | [Vertex pricing](https://cloud.google.com/vertex-ai/generative-ai/pricing) (loaded) |
| FASHN v1.6 | $0.075 | [fashn.ai/pricing](https://fashn.ai/pricing) + [v1.6 docs](https://docs.fashn.ai/api-reference/tryon-v1-6) (loaded) |
| FASHN Max | $0.075–$0.375 | [tryon-max](https://docs.fashn.ai/api-reference/tryon-max) (loaded) |
| Perfect Corp | $0.092–$0.11 | [perfectcorp blog](https://www.perfectcorp.com/business/blog/ai-clothes/virtual-try-on-api-pricing) (loaded) |
| Pixelcut | $0.10 | [pixelcut.ai/api/try-on](https://www.pixelcut.ai/api/try-on) (loaded) |
| Kling Solution VTO (1K) | $0.112 | [kling.ai pricing](https://kling.ai/document-api/pricing/solutions/ecommerce.md) (loaded) |
| Alibaba aitryon / aitryon-plus (retired) | 0.20 / 0.50 CNY | [qianwenai](https://platform.qianwenai.com/docs/changelog/model-deprecations/old-models) (loaded) |

### Inferences
**Cost per customer session (arithmetic on the cited prices; no taxes or volume discounts)**

| Option | 1 try-on | 5 try-ons | 10 try-ons | Approx. wait per try-on |
|---|---|---|---|---|
| Google Vertex VTO | $0.06 | $0.30 | $0.60 | unpublished |
| FASHN v1.6 (any mode) | $0.075 | $0.375 | $0.75 | 5–17 s |
| FASHN Max fast 1k | $0.075 | $0.375 | $0.75 | ~10 s |
| FASHN Max balanced 2k | $0.225 | $1.125 | $2.25 | ~25 s |
| FASHN Max quality 4k | $0.375 | $1.875 | $3.75 | ~55 s |
| Perfect Corp (subscription → PAYG) | $0.096–0.11 | $0.48–0.55 | $0.96–1.10 | "seconds" (marketing) |
| Pixelcut | $0.10 | $0.50 | $1.00 | unpublished |
| Kling Solution VTO 1K | $0.112 | $0.56 | $1.12 | unpublished |
| Add a 5 s clip (FASHN I2V 1080p) | +$0.45 | — | — | unpublished |

- **Session time:** a 5-garment session at 5–10 s per image means roughly 25–50 s of cumulative waiting if run one after another. Parallel requests can cut this, e.g. FASHN `num_samples`/`num_images` up to 4, or Google `sampleCount` up to 4, though each extra output is billed.
- **Self-hosting (FASHN VTON v1.5):** at ~5 s per image, one H100 handles ≈720 images/hour sequentially. Cost per image ≈ (GPU $/hour) ÷ 720. The quality ceiling is 576×864. Hourly GPU prices were not researched.
- **Mirror UX:** any of these APIs implies a "photo-booth" flow (pose → capture → wait → reveal), not a live mirror.

### Gaps
- No independent, like-for-like latency or quality benchmark across providers was found.
- Session-length assumptions (5–10 try-ons) are illustrative, not sourced.
- Network round-trip, upload time and the cost of failed or moderated requests are not included. FASHN does not charge failed requests ([fashn.ai/pricing](https://fashn.ai/pricing)); Pixelcut charges only successful calls ([Pixelcut docs](https://www.pixelcut.ai/docs/developer-guide/getting-started/pricing.md)).
