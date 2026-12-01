# Alternatives to Decart (real-time video generation / try-on) and evidence on accelerating diffusion try-on to 15/24/30 fps

Research date / link verification date: **2026-12-01**. Every URL below was either fetched (WebFetch) or HTTP-checked (curl) on 2026-12-01. Notes: GitHub, TechCrunch, MBZUAI and research.nvidia.com/cosmos returned HTTP 403 to curl (bot blocking), but the GitHub pages loaded through WebFetch; links that returned 404/410 were dropped or flagged.

Terminology used throughout (important — do NOT conflate):
- **LIVE-V2V** = takes a live camera/video stream as input and outputs transformed frames continuously (what Decart Lucy / Lucy VTON does).
- **LIVE-GEN** = streams generated frames in real time from text / actions / audio (world models, talking avatars) but does **not** transform the user's camera feed.
- **OFFLINE** = generates a clip or image from uploaded media; result arrives after seconds-minutes (recorded/batch).
- **AR** = classic real-time tracking + rendering (3D/2D overlays), not generative diffusion.
- "fps" in papers is usually **throughput**; **latency** (time from input to output on screen) is a separate number and often much larger for chunked models.

---

## Q1. Which alternatives to Decart exist worldwide, what do they actually do, and which are truly live?

### Takeaway
Only a handful of offerings are genuinely LIVE-V2V like Decart: Decart itself (also resold on fal.ai), Krea Realtime 14B (open weights), Daydream/Livepeer (hosted open-source StreamDiffusion), and open-source research stacks (StreamDiffusion/V2, StreamV2V, Live2Diff, Self-Forcing/LongLive + VACE). For **garment try-on specifically**, the only commercial live product found is **Decart Lucy VTON** (720p, $0.02/s); live try-on otherwise exists only as research (LiveVVT – China, no code; LiveMirror – India, async keyframes). Most Chinese "video" leaders (Kling, Seedance, Vidu, Hailuo) are OFFLINE clip APIs; Chinese real-time work (Tencent HY-World/GameCraft, Skywork Matrix-Game 2.0, Alibaba Live Avatar, ByteDance APT2) is LIVE-GEN (world models/avatars), not camera-to-try-on. No Japanese, Korean or Arab-region real-time generative video try-on provider was found.

### Cited Findings

**Baseline: Decart (Israel)**
- Decart realtime pricing (720p, billed per second of active generation): Lucy 2.6 / Lucy 2.5 / **Lucy VTON 3.6 / 3.5** = **$0.02/s standard, $0.04/s "fast" mode**; Lucy Restyle 2 = $0.01/s; Oasis 3 Preview = $0.02/s; batch (video) models $0.04/s at 720p; FPS not specified on pricing page — [Decart pricing docs](https://docs.platform.decart.ai/getting-started/pricing)
- Lucy VTON realtime: input = live camera feed + text prompt + optional garment reference image (JPEG/PNG/WebP, ≥512×512 recommended); WebRTC sessions (`client.realtime.connect`), raw WebSocket `wss://api.decart.ai/v1/stream`; outfit can be changed mid-session; batch mode accepts MP4 ≤200 MB, outputs 1280×720 / 720×1280 etc.; **no numeric fps or latency is published** on the page ("minimal latency") — [Decart VTON docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on)
- MirageLSD (Decart, launched 2025): Diffusion-Forcing per-frame denoising + "history augmentation" against drift; Hopper-optimized "mega kernels", architecture-aware pruning, shortcut distillation; target <40 ms per frame for 24 fps; press measured/reported **20 fps at 768×432** — [The Decoder](https://the-decoder.com/decart-launches-miragelsd-an-ai-model-that-transforms-live-video-feeds-in-real-time); eWeek reports ~**100 ms** input-to-output delay including system overhead — [eWeek](https://www.eweek.com/news/decart-mirage-ai-live-video-rea-time-changes/). Limitation: small history window, consistency decreases over longer videos — [The Decoder](https://the-decoder.com/decart-launches-miragelsd-an-ai-model-that-transforms-live-video-feeds-in-real-time)
- fal.ai markets Lucy 2.5 as "30fps with near-zero latency" (vendor marketing, measurement point undefined) — [fal.ai Lucy 2.5](https://fal.ai/lucy-2.5)

**Category 1 — Commercial API services / engines that are LIVE-V2V (camera in → video out)**
- **fal.ai (USA, hosting/marketplace)**: resells Decart "Lucy 2.1 VTON" realtime at **$0.02 per second**, inputs prompt + frame + reference image, over **WebSocket** (`fal.run/decart/lucy2-vton/realtime`) — [fal llms.txt](https://fal.ai/models/decart/lucy2-vton/realtime/llms.txt). fal realtime endpoints use a persistent WebSocket (msgpack) to avoid per-frame queue/connection overhead; only models built for realtime have such endpoints — [fal realtime quickstart](https://docs.fal.ai/model-apis/real-time/quickstart); fal states WebRTC gives lower latency for media than msgpack frames — [fal learn](https://fal.ai/learn/serverless/real-time-gpu-inference-websockets)
- **Krea Realtime 14B (USA, Krea)**: 14B, distilled from Wan 2.1 14B T2V via Self-Forcing; **11 fps text-to-video, 4 steps, single NVIDIA B200**; ~1 s to first frames; supports video-to-video, webcam input and "canvas primitives"; released Oct 2025 (byline 20 Oct; metadata 15 Oct) — [Krea blog](https://www.krea.ai/blog/krea-realtime-14b). Hugging Face card: **License apache-2.0**, H100-class GPUs recommended for optimizations (torch.compile, SageAttention, FP8); v2v example uses strength 0.3, 6 steps — [HF model card](https://huggingface.co/krea/krea-realtime-video). Conflict: a Japanese report states the GitHub *code* is CC BY-NC-SA 4.0 — [CGWorld](https://cgworld.jp/flashnews/01-202511-Krea-Realtime-14B.html). Independent: on 1×H100 at 320×576 Krea 14B ran **16.2 fps** baseline, **13.5 fps with depth control**, per-chunk latency 741–887 ms — [Fosdick/Daydream, arXiv 2602.14381](https://arxiv.org/abs/2602.14381). Pricing of Krea's hosted realtime: not found (unconfirmed).
- **Daydream / Livepeer (USA)**: hosted real-time AI video (style transfer, image-to-video, StreamDiffusion pipelines) routed to Livepeer's decentralized GPU network, "sub-second latency" — [Livepeer Daydream gateway docs](https://docs.livepeer.org/v2/gateways/using-gateways/gateway-providers/daydream-gateway); described as an open-source toolkit for world models and real-time AI video — [Livepeer Daydream overview](https://docs.livepeer.org/v2/solutions/daydream/overview). Pricing: set per capability by orchestrators; no official rate card found (a $0.008/min figure appeared only on a staging page — treat as **unconfirmed**). Nov 2025 press release: "Daydream Launches Scope and Expands StreamDiffusion with SDXL Support" — [Business Wire](https://www.businesswire.com/news/home/20251106860538/en/Daydream-Launches-Scope-and-Expands-StreamDiffusion-with-SDXL-Support-Advancing-the-Open-Source-Real-Time-AI-Video-Ecosystem) (link timed out on my HTTP check; title from search index).

**Category 2 — Open-source (OSI-style license: code + weights) real-time models / pipelines (self-hostable)**
- **StreamDiffusion** (Apache-2.0): RTX 4090 + i9-13900K, **SD-Turbo 1 step: 106.16 fps txt2img / 93.897 fps img2img; LCM-LoRA+KohakuV2 4 steps: 38.0 / 37.1 fps** — [GitHub README](https://github.com/cumulo-autumn/StreamDiffusion). Per-frame image model; no temporal model; ICCV 2025 — [arXiv 2312.12491](https://arxiv.org/abs/2312.12491)
- **StreamDiffusionV2** (UC Berkeley, MIT, Stanford et al., MLSys 2026): live video-to-video on Wan-based causal models; authors report **58.28 fps (14B) and 64.52 fps (1.3B) on 4×H100**, first frame <0.5 s, without TensorRT/quantization — [arXiv 2511.07399](https://arxiv.org/abs/2511.07399). Independent re-measurement by Runway on 4×H100: 14B @480×832 4 steps **20.6 fps, not real time, 3.20 s latency**; @512×512 4 steps **30.2 fps but 2.18 s latency**; @512×512 1 step **57.2 fps, 0.34 s** — [Runway Characters, arXiv 2611.05642](https://arxiv.org/abs/2611.05642)
- **StreamV2V** (ICLR 2025): **20 fps at 512×512 on one A100** — [arXiv 2405.15757](https://arxiv.org/abs/2405.15757)
- **Live2Diff**: 512×512 on RTX 4090: **16.43 fps with TensorRT, 6.91 fps without** — [HF model card](https://huggingface.co/Leoxing/Live2Diff)
- **Self-Forcing** (Huang, Li, He, Zhou, Shechtman; NeurIPS 2025; Apache-2.0; Wan2.1-T2V-1.3B base): **17 fps, sub-second latency, single H100** — [arXiv 2506.08009](https://arxiv.org/abs/2506.08009); README claims real-time streaming on a single RTX 4090 (no number), needs ≥24 GB; torch.compile, TAEHV-VAE, FP8 linear suggested for speed — [GitHub](https://github.com/guandeh17/Self-Forcing)
- **Matrix-Game 2.0** (Skywork AI, **China**): 1.8B, derived from Wan / SkyReels-V2-I2V-1.3B-540P, **MIT license**, **25 fps on a single H100**, interactive world model (mouse/keyboard actions, not camera v2v) — [arXiv 2508.13009](https://arxiv.org/abs/2508.13009); [HF card](https://huggingface.co/Skywork/Matrix-Game-2.0)
- **Live Avatar** (Alibaba Quark, **China**): 14B on Wan2.2-S2V, audio-driven avatar (LIVE-GEN), **Apache-2.0**; paper: **20 fps on 5×H800, 4-step**; project page later claims 45 fps on 5×H800 — [arXiv 2512.04677](https://arxiv.org/abs/2512.04677); [project page](https://liveavatar.github.io/); [HF](https://huggingface.co/Quark-Vision/Live-Avatar). Runway's re-run on 4×H100: 21.3 fps (not real time, 1.43 s latency), 42.3 fps only with an undistilled 3-step schedule — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)

**Category 3 — Open-weight (downloadable weights, restrictive or unspecified license) real-time models**
- **LongLive** (NVIDIA + MIT, ICLR 2026; Wan2.1-T2V-1.3B base, 832×480): **20.7 fps on 1×H100**; table: Self-Forcing chunk-wise 17.0, frame-wise 8.9, CausVid 17.0, SkyReels-V2 0.49, MAGI-1 0.19 fps; on **RTX 5090: 12.6 fps BF16 → 16.4 fps INT8** — [arXiv 2509.22622](https://arxiv.org/abs/2509.22622); FP8 = **24.8 fps on H100** "with marginal quality loss"; up to 240 s videos — [MIT Han Lab](https://hanlab.mit.edu/projects/longlive). Weights/code license not stated on those pages (unconfirmed). LongLive-2.0-5B (May 2026): **45.7 fps** with W4A4 NVFP4 on Blackwell; GPU type/count not stated — [NVIDIA Research](https://research.nvidia.com/labs/eai/publication/longlive-2.0/)
- **Tencent (China)**: Hunyuan-GameCraft (2025) ~**6.6 fps**, 720p, <5 s latency per action — [The Decoder](https://the-decoder.com/tencents-hunyuan-gamecraft-transforms-single-images-into-interactive-gaming-videos/); Hunyuan-GameCraft-2 (Nov 2025): **16 fps**, 480p (eval 832×448), Self-Forcing distillation, FP8, SageAttention, sequence parallelism across GPUs (GPU count unstated) — [arXiv 2511.23429](https://arxiv.org/abs/2511.23429); **HY-World 1.5 / WorldPlay**: streaming at **24 fps**, released 17 Dec 2025 under "Tencent HY-WorldPlay Community License" — [Gitee mirror](https://gitee.com/hf-models/HY-WorldPlay); [Tech report PDF](https://3d-models.hunyuan.tencent.com/world/world1_5/HYWorld_1.5_Tech_Report.pdf). All are LIVE-GEN world models, not try-on.
- **ByteDance Seed (China) — Seaweed APT2**: 8B, one network evaluation per latent frame, **24 fps at 736×416 on 1×H100**; 1280×720 needs **8×H100**; demos include pose-conditioned virtual humans — [arXiv 2506.09350](https://arxiv.org/abs/2506.09350). Weight release: not stated (unconfirmed).
- **Meta + UC Berkeley — StreamDiT**: 4B, **16 fps at 512p on one H100**, 8 steps distilled — [arXiv 2507.03745](https://arxiv.org/abs/2507.03745); code/weights not stated.
- **NVIDIA Cosmos (USA)**: OFFLINE world foundation models under NVIDIA Open Model License (commercial use permitted); Cosmos-Predict1 Video2World 5B ~73 s end-to-end on one H100 — [build.nvidia.com model card](https://build.nvidia.com/nvidia/cosmos-predict1-7b/modelcard). Not real-time.
- **MBZUAI (UAE) — PAN / PAN2**: LLM latent dynamics + video diffusion decoder world model — [arXiv 2511.09057](https://arxiv.org/abs/2511.09057); PAN2 card: videos up to 20 s at 704×1248, 24 fps output — [HF IFM/PAN2](https://huggingface.co/IFM/PAN2). **Real-time inference not confirmed** (24 fps is an output frame-rate spec, not throughput).

**Category 4 — Commercial LIVE-GEN engines (stream generated video, but do not transform the user's camera)**
- **Odyssey**: Odyssey-2 (byline 27 Oct 2025) streams at **20 fps, each frame <50 ms**, text-prompt steering — [Odyssey-2](https://odyssey.systems/introducing-odyssey-2); Odyssey-2 Pro (byline 23 Jan 2026) **720p at 22 fps**, developer API with Interactive Streams / Viewable Streams / Simulations endpoints, JS + Python SDKs; pricing not stated; live camera input not mentioned — [Odyssey "GPT-2 moment"](https://odyssey.systems/the-gpt-2-moment-for-world-models). Country: not stated on pages (unconfirmed).
- **Runway (USA)**: GWM-1 announced 11 Dec 2025, autoregressive on Gen-4.5, real-time; GWM Worlds/Avatars/Robotics — [Runway](https://runwayml.com/research/introducing-runway-gwm-1); 24 fps / 720p per [TechCrunch](https://techcrunch.com/2025/12/11/runway-releases-its-first-world-model-adds-native-audio-to-latest-video-model) and [DeepLearning.AI](https://www.deeplearning.ai/the-batch/runways-gwm-1-models-generate-videos-with-consistent-physics-for-robots-and-entertainment). Runway Characters: 57B model, **704×1088 at 24 fps on 4×H100** (later 4×B200), production averaged >23.5 fps in 99.5% of sessions — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)
- **Pika (USA)**: PikaStream 1.0 (2 Apr 2026): 9B DiT distilled to causal AR student, **24 fps at 480p on a single H100**, ~1.5 s end-to-end speech-to-video, used for AI "selves" in Google Meet; API/pricing not stated — [Pika blog](https://pika.art/blog/introducing-real-time-video-chat)
- **PixVerse R1** (dateline Singapore; teams across Asia and US; 12 Jan 2026): "real-time world model generating continuous interactive 1080P AI video"; fps/latency not stated; enterprise API only to qualified partners — [PixVerse blog](https://pixverse.ai/en/blog/pixverse-launches-r1-real-time-world-model)
- **Google DeepMind Genie 3 (UK/USA)**: 24 fps, 720p, consistent for a few minutes — [DeepMind blog](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/); Project Genie (Jan 2026) only for US Google AI Ultra subscribers, 60 s cap; no developer API found — [Google blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/project-genie/)
- **Dynamics Lab — Mirage / Mirage 2**: browser-based generative game world (Aug 2025) from image/text — [The Decoder](https://the-decoder.com/mirage-2-allows-users-to-turn-sketches-and-photos-into-interactive-game-worlds/); [Gigazine](https://www.gigazine.net/gsc_news/en/20250825-ai-generative-world-mirage-2); Mirage 1 ran at 16 fps SD — [CGWorld](https://cgworld.jp/flashnews/01-202507-Mirage.html); Mirage 2 fps and company country: unconfirmed.
- **Luma**: no real-time/streaming product found in search (unconfirmed absence).

**Category 5 — OFFLINE API services (recorded/clip generation — NOT live)**
- **Kling (Kuaishou, China)** official API, billed per output second: Kling 3.0 (no audio) 0.6 / 0.8 / 3.0 units/s = **$0.084 / $0.112 / $0.42 per s**; Kling 2.6 $0.042–$0.07/s; 1 unit = $0.14 list — [Kling API pricing](https://kling.ai/document-api/pricing/base/video.md)
- **Seedance (ByteDance), Vidu (Shengshu), Hailuo (MiniMax)**: clip APIs; reseller blog reports ~25 s (Vidu Q3) and ~40 s (Hailuo 2.3) per clip, 5-s clip ≈ $0.11 (Seedance 2.0 Fast), $0.35 (Vidu Q3), $0.40 (Hailuo 2.3) — [Atlas Cloud blog](https://www.atlascloud.ai/blog/tips/cheapest-ai-video-generation-api-2026) (reseller, low reliability; figures conflict across sources)
- **Google Vertex AI Virtual Try-On (USA)**: still-image try-on API (up to 4 outputs per prompt) — [Google docs](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/virtual-try-on-api?hl=en); ~$0.06/image per aggregator, not confirmed on Google pricing page — [Maxim](https://www.getmaxim.ai/bifrost/model-library/compare/vertex_ai/virtual-try-on-001)
- **Perfect Corp (Taiwan)**: GenAI Clothes Try-On (May 2025) from one photo + flat garment image; API available — [Perfect Corp](https://www.perfectcorp.com/business/news/ai-clothes-virtual-try-on); its *real-time* AR covers makeup/eyewear/jewelry, clothes try-on is photo-based (per search summary of Perfect pages); pricing not found.
- **Decart batch VTON**: MP4 in → 720p out, $0.04/s — [Decart pricing](https://docs.platform.decart.ai/getting-started/pricing)
- Open offline try-on research (e.g., MagicTryOn video DiT) — not real-time — [arXiv 2505.21325](https://arxiv.org/abs/2505.21325)

**Category 6 — Live garment try-on research (closest to the target product)**
- **LiveVVT** (Tsinghua Univ., Zhongguancun Academy, SCUT, Beijing Jiaotong — **China**; v2 28 Aug 2026): student = Wan2.1-Fun-V1.1-1.3B-Control distilled from 14B; **512×384, first chunk 1.56 s, then 22.39 fps sustained, ~0.5 s per-update latency**, 4 denoising steps, cached garment KV + temporal KV memory; trained on 8×A100; **inference GPU not specified; no code/weights release mentioned** — [arXiv 2608.26714](https://arxiv.org/abs/2608.26714)
- **LiveMirror** (KIIT, **India**; 23 Nov 2026): CatVTON + LCM-LoRA on **one RTX 4080 16 GB**, generation at 384×512, camera at 1280×720; synchronous diffusion = **2–3 fps**; keyframe every **370–490 ms** (≈330 ms gen, ≈550 ms keyframe age); display kept at **25–29 fps** by optical-flow (DIS, CPU) warping of the latest keyframe + 6-frame cross-fade; Table 2: 4 steps + TAESD 305 ms, 6 steps + full VAE 408 ms; torch.compile only 1.03–1.11×, fp16 = bf16 speed; TensorRT and 1–2-step student listed only as future work; code "on request" — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461)

**Category 7 — Real-time AR try-on / AR SDKs (non-generative; truly live, but render 3D/2D assets)**
- **Snap Camera Kit (USA)**: free SDK bringing Snap Lenses to apps, websites and AR mirrors; >68M MAU in Q3 2025 — [Snap Lens Fest 2025](https://newsroom.snap.com/lens-fest-2025?lang=en-US). Snap shut its AR Enterprise Services (try-on for brands) in Sept 2023 (~170 staff) — [Snap newsroom](https://newsroom.snap.com/ar-enterprise-strategic-review); Spiegel said generative AI made try-on easier for everyone and harder for Snap to differentiate — [PYMNTS](https://www.pymnts.com/technology/2023/snap-says-ai-virtual-try-on-helped-kill-augmented-reality-unit/)
- **Banuba**: try-on categories = makeup, skincare, eyewear, contact lenses, hair dye, headwear, jewelry (**no clothing**) — [Banuba](https://www.banuba.com/solutions/e-commerce/virtual-try-on); Face AR SDK priced by quote (per device / MAU / annual) — [Banuba FAQ](https://www.banuba.com/faq/banuba-sdk-pricing); Shopify app has a free tier (≤1,000 try-ons/month) — [Shopify](https://apps.shopify.com/tint-virtual-try-on-by-banuba); paid ranges conflict between Banuba pages — [Banuba TINT guide](https://www.banuba.com/blog/banuba-tint-virtual-try-on-pricing-guide). Country of HQ: unconfirmed here.
- **DeepAR**: SDK priced by MAU; free watermarked license for development — [DeepAR docs](https://docs.deepar.ai/deepar-sdk/pricing); third-party: $25/month up to 1,000 MAU, and reportedly acquired by Zalando in April 2025 (unverified secondary) — [Gappsy](https://gappsy.com/tools/deepar/)
- **NVIDIA Maxine AR SDK**: real-time body pose (77 keypoints 2D/3D; legacy 34), face tracking from webcam — building block for try-on, not a try-on product — [GitHub MAXINE-AR-SDK](https://github.com/NVIDIA/MAXINE-AR-SDK)

**Regional scan (Japan / Korea / Arab region)**
- **Korea**: Samatti's "Ottok VTON" on Barbour Korea's site = photo upload → AI images (not video) — [Korea Times, May 2026](https://www.koreatimes.co.kr/business/companies/20260522/ai-reshapes-koreas-fashion-retail-manufacturing-landscape); Stylebot = generative "real-time virtual try-on images" on avatars (KOCCA profile covering 2019–2023) — [KOCCA](https://welcon.kocca.kr/en/directory/company/stylebot-coltd--3956). No Korean real-time generative video try-on found.
- **Japan**: AIdeaLab (Tsukuba spinout) builds lightweight video-generation models under METI GENIAC; no real-time streaming claim — [NEDO PDF](https://www.nedo.go.jp/content/800036435.pdf). No Japanese real-time generative video try-on vendor found.
- **Arab region**: Apparel Group (UAE) AIVI app across GCC: try-on from a photo/selfie — [Entrepreneur ME](https://mena.entrepreneur.com/?p=42413); Max Fashion (Landmark Group) try-on built on Google Cloud's VTO API, UAE — [Communicate Online](https://communicateonline.me/news/max-fashion-launches-ai-powered-virtual-try-on-feature-with-google-cloud-in-uae/); MBZUAI PAN (research world model, above). No UAE/Saudi provider of real-time generative video found.

### Inferences
- **Direct functional substitutes for Decart Lucy VTON (live camera → dressed person)**: (1) Decart via fal.ai (same model, different billing/infra), (2) self-hosted research stack (Krea Realtime 14B or LongLive/Self-Forcing 1.3B + VACE-style control + a try-on-trained adapter — the try-on adapter has to be trained in-house because no open real-time VTON weights were found), (3) LiveMirror-style async keyframe + flow-warp on a consumer GPU (pseudo-live), (4) classic AR (Snap Camera Kit) with 3D garments (truly live, but not generative). Everything in Categories 4–5 is not a substitute for live mirror try-on.
- Practical country map: USA (fal.ai, Krea, Daydream/Livepeer, Runway, Pika, Odyssey?, NVIDIA, Google, Snap); China (Tencent, Alibaba Quark, ByteDance Seed, Skywork, Kuaishou, Shengshu, MiniMax, Tsinghua LiveVVT); Taiwan (Perfect Corp); Singapore dateline (PixVerse); UAE (MBZUAI research, retail deployments using Google API); India (LiveMirror research); Japan/Korea: image-based or production-content tools only.
- Real-time numbers from China are overwhelmingly **H100/H800-class, often multi-GPU** (Live Avatar 5×H800, APT2 720p on 8×H100), which is relevant for cost planning.

### Gaps
- Decart does not publish fps/latency for Lucy VTON 3.6; MirageLSD "24 fps / <40 ms" is a vendor claim vs. press "20 fps 768×432, ~100 ms".
- Odyssey, Dynamics Lab, Banuba headquarters country not confirmed from fetched sources. PixVerse is dated "Singapore"; its corporate origin not verified.
- Krea hosted realtime API price, Daydream price, Odyssey price, PixVerse R1 price, PikaStream API: not published/found.
- APT2, StreamDiT, LiveVVT weights: not released per fetched pages (unconfirmed); LongLive license not stated on fetched pages.
- Hunyuan-GameCraft-2 GPU count for 16 fps not stated. Genie 3 has no public API.
- Luma: no real-time product found (absence not proven). No Saudi/UAE/Japanese/Korean real-time generative video vendor found.

---

## Q2. Why do companies pay for commercial real-time engines (Decart etc.) instead of running open source?

### Takeaway
The best primary evidence (Runway's production paper and Decart's own technical claims) shows that turning an open model into a reliable 24-fps service required **custom kernels, cache/RoPE/FP8 rewrites, multi-GPU layout, a dedicated decoder GPU, CUDA-graph discipline and production monitoring** — work that gave 1.5–1.6× speedups and halved GPUs per session. Open-source systems run on the same hardware missed real time or added >1 s latency. On top, live try-on quality requires training/distillation runs costing tens to hundreds of H100-GPU-days, and no open real-time try-on weights exist. Economically, an API converts this fixed engineering + idle-GPU cost into a per-second fee ($72/stream-hour at Decart standard rate), which wins at low/spiky volume and loses at high, sustained volume.

### Cited Findings
**Technical reasons (custom distillation, kernels, serving infra, temporal consistency, hardware)**
- Runway Characters (57B, 704×1088, 24 fps): budget = **166.7 ms per 4-frame chunk at batch size 1**; optimizations (ring KV cache, RoPE + FP8 quantization applied once per write, fused AdaLN, separate decoder GPU) cut the diffusion step **240.9 → 159.3 ms (1.51×, 24.5 fps)**; a fused FP8 GEMM + tensor-parallel all-reduce with NVLink SHARP in-switch reduction reached **147.4 ms (1.63×, 43% of FP8 peak)** — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)
- Same paper: optimizations **halved GPUs per session** (launched on 8×H100/session, then 4×H100, then 3–4×B200); the fused kernel had to be **rolled back once in production** on unseen input variety; a single `.item()` sync per step took a step **168.5 → 278 ms**; CUDA graphs + torch.compile used; one H100's dense FP8 peak (1.98 PFLOP/s) is below the 2.24 PFLOP/s the session needs, so ≥3 diffusion GPUs are needed on H100 — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)
- Same paper, open-source on the same 4×H100 box: StreamDiffusionV2 and Live Avatar (14B, Wan-based) "miss real time or add over a second of latency … at a third to half of our resolution"; Live Avatar at 704×1088 ran 6.3 fps — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)
- Decart MirageLSD stack: Hopper-optimized mega kernels, architecture-aware pruning, shortcut distillation, plus Diffusion Forcing and history augmentation to fight error accumulation/drift — [The Decoder](https://the-decoder.com/decart-launches-miragelsd-an-ai-model-that-transforms-live-video-feeds-in-real-time)
- Temporal consistency is a hard, unsolved part even for vendors: MirageLSD keeps only a small window and consistency decreases in long videos — [The Decoder](https://the-decoder.com/decart-launches-miragelsd-an-ai-model-that-transforms-live-video-feeds-in-real-time); VACE control in causal real-time pipelines gives reference fidelity "severely degraded compared to batch VACE" — [arXiv 2602.14381](https://arxiv.org/abs/2602.14381)
- Training/distillation cost to get a real-time model: Krea Realtime pretraining on **128 H100** (3k steps) + Self-Forcing DMD on **64 H100** — [Krea blog](https://www.krea.ai/blog/krea-realtime-14b); LongLive fine-tuning: **32 H100 GPU-days** — [arXiv 2509.22622](https://arxiv.org/abs/2509.22622); LiveVVT trained on **8×A100 80GB** — [arXiv 2608.26714](https://arxiv.org/abs/2608.26714)
- Kernel availability gaps in open source: Krea needs Flex Attention for block-causal masks, which trails Flash Attention 4 / SageAttention in performance — [Krea blog](https://www.krea.ai/blog/krea-realtime-14b)
- Prototype-to-production gap in try-on specifically: an academic live try-on on RTX 4080 reached only 2–3 fps synchronous (305–408 ms per result) and had to fake 25–29 fps display with optical-flow warping; torch.compile gave 1.03–1.11×; TensorRT and a 1–2-step distilled student were left as "future" — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461)

**Economic reasons (GPU cost, engineering time, utilization)**
- Decart realtime list price: $0.02/s (= $1.20/min = **$72 per stream-hour**), fast mode $0.04/s (= $144/h) — [Decart pricing](https://docs.platform.decart.ai/getting-started/pricing)
- Decart claims its stack cuts video-diffusion serving cost to **well under $0.25 per hour** (vs hundreds/thousands of $/h) — company claim reported by [Contrary Research](https://research.contrary.com/company/decart) and [Calcalist](https://www.calcalistech.com/ctechnews/article/m7yk4c4e3); not independently audited.
- Third-party estimate: a 10-minute Decart-style session ≈ $0.12–0.18 of H100 time assuming $2/h and 15–20% utilization (assumption-based) — [GMI Cloud blog](https://www.gmicloud.ai/en/blog/decart-real-time-video-webrtc)
- Cloud GPU list prices on 2026-12-01 (RunPod, Secure / Community): RTX 4090 $0.89 / $0.34 per h; RTX 5090 $1.39 / $0.69; L40S $1.09 / $0.79; H100 SXM $4.39 / $2.69; H100 PCIe $2.89 / $1.99; B200 $8.99 / $5.98 — [RunPod pricing](https://www.runpod.io/pricing)
- Market signal: Snap exited enterprise AR try-on because generative AI commoditized try-on and growth required significant capital — [Snap newsroom](https://newsroom.snap.com/ar-enterprise-strategic-review); [PYMNTS](https://www.pymnts.com/technology/2023/snap-says-ai-virtual-try-on-helped-kill-augmented-reality-unit/)

### Inferences
- **Cost arithmetic (engineering estimate)**: Decart standard = $72 per active stream-hour. Self-hosting one stream on one RTX 4090 at $0.89/h = **~1.2%** of that at 100% utilization; at 20% utilization (idle mirrors) the effective cost is $0.89/0.20 = **$4.45 per active hour**. Even a Runway-class 4×H100 session ($4.39×4 = $17.56/h) is < $72/h. So raw GPU cost is *not* why companies buy APIs; the reasons are (a) **no equivalent open model exists** for live try-on quality, (b) the engineering effort shown above (custom kernels, distillation runs, multi-GPU serving, reliability), and (c) zero fixed cost for pilots. Break-even formula: engineering + training cost ÷ (API $/active-hour − self-host $/active-hour). Illustration (pure arithmetic, not a sourced cost): every $100k of in-house engineering is recovered after ≈ $100,000 / ($72 − $4.45) ≈ **1,480 active stream-hours** — e.g., ~10 mirrors × 6 active h/day ≈ 25 days.
- The API price ($72/h) vs Decart's claimed serving cost (<$0.25/h) implies a very large gross margin if both numbers are true — consistent with "pay for the engineering moat", but both are vendor-side numbers.
- For a smart-mirror product with predictable, sustained in-store usage, self-hosting becomes economical only after a working model exists; the critical path is model/distillation R&D, not GPUs.

### Gaps
- No published total engineering cost (person-months) for building a real-time video engine; no public utilization data from Decart/fal.
- Decart's actual GPU type per stream and concurrency per GPU are not disclosed.
- Volume discounts/enterprise pricing for Decart are not public.

---

## Q3. What do published benchmarks show for each acceleration technique?

### Takeaway
Big, well-documented multipliers come from **step reduction (distillation: 25–60× vs 50-step pipelines)** and **pipeline engineering (StreamDiffusion stream batch 1.5×, R-CFG up to 2.05×, TensorRT ~2× vs PyTorch)**. **Quantization adds a smaller 1.1–1.5× on top** (8-bit), up to ~3× for 4-bit SVDQuant on a 12B image model. Caching (DeepCache 2.3×) only helps multi-step pipelines. Optical-flow methods are either slow (FlowVid ≈0.75 s/frame offline) or used as cheap interpolation/warping. Real end-to-end streaming latency over WebRTC adds roughly 150–200 ms on its own.

### Cited Findings
**TensorRT / compilation / CUDA graphs**
- StreamDiffusion Table 1 (img2img, avg per-image ms): 1 step **10.65 ms with TensorRT vs 21.34 ms without vs 634.40 ms Diffusers AutoPipeline (59.6×)**; 4 steps 26.93 / 48.15 / 695.20 ms (25.8×); 10 steps 62.00 / 96.94 / 803.23 ms — [arXiv 2312.12491v2](https://arxiv.org/html/2312.12491v2) (GPU named as RTX 4090 in paper's setup; resolution not stated in text)
- Live2Diff 512×512 RTX 4090: TensorRT **16.43 fps vs 6.91 fps** without (2.38×) — [HF card](https://huggingface.co/Leoxing/Live2Diff)
- NVIDIA (Mar 2024): SDXL 1024², 50 steps, RTX 6000 Ada: TensorRT **INT8 1.72×, FP8 1.95×** vs PyTorch torch.compile FP16 — [NVIDIA blog](https://developer.nvidia.com/blog/tensorrt-accelerates-stable-diffusion-nearly-2x-faster-with-8-bit-post-training-quantization)
- NVIDIA Model Optimizer (May 2024), SDXL 1024², 30 steps, TensorRT 9.3, batch 1, speedup vs FP16: **RTX 4090 INT8 1.20× (2,058 ms) / FP8 1.14× (2,161 ms); L40S 1.25× (2,339 ms) / 1.35× (2,168 ms); RTX 6000 Ada 1.43× / 1.45×** — [NVIDIA blog](https://developer.nvidia.com/blog/?p=81860)
- NeMo SDXL INT8 docs (H100): ~1.23–1.33× INT8 vs TensorRT FP16 across batch 1–4; ~2.17× vs uncompiled framework FP16 at batch 1 (from search extraction of the doc) — [NVIDIA NeMo docs](https://docs.nvidia.com/nemo-framework/user-guide/25.09/nemotoolkit/multimodal/text2img/sdxl_quantization.html)
- CUDA graphs: used in production by Runway with torch.compile (device-side positions so the graph replays) — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642); LiveMirror: torch.compile only **1.03–1.11×** for CatVTON on RTX 4080 — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461)

**FP16 / FP8 / INT8 / INT4 quantization**
- LongLive: H100 **20.7 → 24.8 fps with FP8 (1.20×)** "marginal quality loss" — [MIT Han Lab](https://hanlab.mit.edu/projects/longlive); RTX 5090 **12.6 → 16.4 fps INT8 (1.30×)** at 832×480 — [arXiv 2509.22622](https://arxiv.org/abs/2509.22622)
- SVDQuant/Nunchaku (FLUX.1 12B): ~**3.0× vs NF4 weight-only** on RTX 4090; **8.7×** vs 16-bit on 16 GB laptop 4090 (mostly from removing CPU offload); 3.1× on RTX 5090 with NVFP4 vs W4A16 — [MIT Han Lab blog](https://hanlab.mit.edu/blog/svdquant); [arXiv 2411.05007](https://arxiv.org/abs/2411.05007). Per-step table (desktop 4090 per caption; appendix text says laptop — label conflict): **BF16 657 ms, INT8 282 ms, naive INT4 212 ms, SVDQuant+Nunchaku 218 ms** — [arXiv PDF](https://arxiv.org/pdf/2411.05007)
- Runway: FP8 KV cache saved **17.0 ms/step on H100** but cost 2.4–6.7 ms on B200; NVFP4 matmuls made 2×B200 real-time (141.4 ms) but output ≈3 dB PSNR below run-to-run floor → treated only as a speed bound — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)
- LiveMirror: fp16 and bf16 ran at the same speed — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461)
- LongLive-2.0: NVFP4 W4A4 → 1.84× inference speedup (baseline not stated), 45.7 fps (hardware not stated) — [NVIDIA Research](https://research.nvidia.com/labs/eai/publication/longlive-2.0/)

**Distillation (consistency/LCM, ADD/Turbo, DMD/DMD2, self-forcing, adversarial post-training)**
- SDXL Turbo (ADD): 512² on A100 fp16 = **207 ms total** (text encode + 1 step + decode), of which **67 ms** is the single UNet evaluation — [Stability AI](https://stability.ai/news/stability-ai-sdxl-turbo)
- DMD2: one-step FID 1.28 (ImageNet-64), 8.35 (zero-shot COCO 2014), "**500× reduction in inference cost**" vs teacher; SDXL distilled to 4-step 1024² generator — [arXiv 2405.14867](https://arxiv.org/abs/2405.14867); code/weights at [GitHub DMD2](https://github.com/tianweiy/DMD2) (license reported as non-commercial in search extraction — verify)
- LCM-LoRA 4-step: 38.0 fps txt2img / 37.1 fps img2img on RTX 4090 in StreamDiffusion — [GitHub README](https://github.com/cumulo-autumn/StreamDiffusion)
- Video: Self-Forcing / CausVid-style few-step causal distillation gives 17 fps (1.3B, H100) vs 0.49 fps (SkyReels-V2) and 0.19 fps (MAGI-1) for non-distilled AR models — [arXiv 2509.22622](https://arxiv.org/abs/2509.22622); APT2 one NFE per latent frame → 24 fps 736×416 on 1 H100 — [arXiv 2506.09350](https://arxiv.org/abs/2506.09350); Runway: StreamDiffusionV2 at 1 step 57.2 fps / 0.34 s vs 4 steps 30.2 fps / 2.18 s (512², 4×H100) — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)

**StreamDiffusion pipeline tricks**
- Stream Batch: **1.5×** throughput vs sequential denoising — [arXiv 2312.12491](https://arxiv.org/abs/2312.12491)
- Residual CFG (Table 2): Self-Negative R-CFG 11.04 ms vs CFG 16.74 ms at 1 step (1.52×); **26.19 vs 49.71 ms at 4 steps (1.90×)**; up to **2.05×** at 5 steps; Onetime-Negative up to 1.79× — [arXiv 2312.12491v2](https://arxiv.org/html/2312.12491v2)
- Stochastic Similarity Filter (power, not fps): RTX 4090 static scene **238.68 W → 119.77 W (1.99×)**; dynamic 1000-frame scene 236.13 → 199.38 W; RTX 3060 85.96 → 35.91 W (2.39×) — [arXiv 2312.12491v2](https://arxiv.org/html/2312.12491v2)
- img2img vs txt2img overhead: 10.98 vs 9.42 ms (1 step) — [arXiv 2312.12491v2](https://arxiv.org/html/2312.12491v2)

**Feature caching / temporal consistency**
- DeepCache: **2.3×** on SD v1.5 (50 PLMS steps) with −0.05 CLIP score; 4.1× on LDM-4-G — [arXiv 2312.00858](https://arxiv.org/abs/2312.00858)
- StreamV2V (feature bank, "looking backward"): 20 fps 512² on A100 — [arXiv 2405.15757](https://arxiv.org/abs/2405.15757); Live2Diff (uni-directional temporal attention + KV cache): 16.43 fps 512² RTX 4090 with TRT — [HF](https://huggingface.co/Leoxing/Live2Diff)
- KV-cached causal video (Self-Forcing/LongLive/Krea) uses rolling caches; Krea uses 3 latent context frames (12 RGB frames) as the consistency/speed trade-off — [Krea blog](https://www.krea.ai/blog/krea-realtime-14b)
- Control overhead in real-time AR video (VACE): depth control +20–30%, inpainting +29–30% per-chunk latency; LongLive 1.3B on RTX 5090 368×640: **22.3 fps → 17.2 fps** with depth/inpainting; chunk latency 539 → 698 ms — [arXiv 2602.14381](https://arxiv.org/abs/2602.14381)

**Optical flow (RAFT, FlowVid, warping)**
- RAFT: **10 fps at 1088×436 on GTX 1080 Ti**; small RAFT (1/5 params) 20 fps — [arXiv 2003.12039](https://arxiv.org/abs/2003.12039)
- FlowVid: 120 frames (4 s @30 fps) at 512² in **1.5 min on one A100** (≈0.75 s/frame) → offline; baselines 3.1–10.5× slower — [arXiv 2312.17681](https://arxiv.org/abs/2312.17681)
- LiveMirror uses CPU DIS dense flow to warp each display frame from the last diffusion keyframe, sustaining 25–29 fps display — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461)

**VAE / decoder**
- PikaStream FlashVAE streaming decoder: 441 fps decode, 1.1 GB on one GPU (vendor) — via search summary of [Pika blog](https://pika.art/blog/introducing-real-time-video-chat); Runway decoder takes **114–117 ms per step** and gets its own GPU; channels-last cuDNN cut decode 117 → 96 ms — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642); LiveMirror rejected TAESD (tiny decoder) because it degraded prints/florals — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461)

**WebRTC / end-to-end latency**
- Typical total remote WebRTC streaming latency **150–180 ms** (robotics analysis) — [Open Robotics Discourse](https://discourse.openrobotics.org/t/where-does-latency-in-webrtc-video-streaming-come-from-an-analysis/54566)
- Runway Characters: per-chunk p50 latency 293 ms at 24 fps; production stage medians include **74 ms playout**; browser connects via WebRTC/LiveKit; pipeline takes 0.49 s of a 2.1 s median conversational turn — [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)
- MirageLSD ~100 ms input-to-output (press) — [eWeek](https://www.eweek.com/news/decart-mirage-ai-live-video-rea-time-changes/); Krea ~1 s to first frames — [Krea blog](https://www.krea.ai/blog/krea-realtime-14b); LiveVVT first chunk 1.56 s, ~0.5 s per update — [arXiv 2608.26714](https://arxiv.org/abs/2608.26714)

### Inferences
- Speedups are **not multiplicative at face value**: e.g., TensorRT INT8's 1.72–1.95× is vs torch.compile FP16, but only 1.14–1.20× vs TensorRT FP16 on an RTX 4090. Stacking should use the conservative baseline (vs best FP16 engine).
- Step reduction dominates: going from ~50 to 1–4 steps is 12–50×; everything else together is typically 2–4×.
- Feature caching (DeepCache) assumes many steps; with 1–4-step distilled models its gain is likely small (inference, not measured).
- Fps throughput can be raised by pipelining (stream batch, multi-GPU), but latency stays ≥ one full denoise pass + chunk size; for a mirror, chunked models (0.3–2 s) feel laggy even at 24 fps.

### Gaps
- No standalone published ONNX Runtime benchmark for SD-Turbo/try-on was retrieved; no isolated CUDA-graph speedup number found.
- No published L40S numbers for any real-time video diffusion model.
- No independent glass-to-glass measurements of Decart or fal realtime endpoints.
- StreamDiffusion paper text doesn't state benchmark resolution (README examples use 512²).

---

## Q4. Can combined acceleration realistically give 15 / 24 / 30 fps for live garment try-on at 512–768 px on RTX 4090/5090, L40S, H100?

### Takeaway
**Published evidence**: live try-on research reaches **22.4 fps at 512×384** (LiveVVT, GPU unstated, 0.5 s update latency) and a consumer GPU (RTX 4080) reaches only **~2.5–3 generated frames/s** at 384×512 without heavy engineering. General real-time video models reach **20–25 fps at ~416–480p on one H100** and **12.6–16.4 fps at 832×480 on an RTX 5090**. **Engineering estimate**: 15 fps at ~512 px is realistic on RTX 4090/5090/L40S with a distilled 1.3B causal video model or a 1-step image pipeline; 24 fps at 512 px is plausible on H100 and borderline on RTX 5090; **30 fps at 768 px on any single GPU is not supported by published evidence** — it needs 1-step adversarial distillation + FP8/INT8 + TensorRT/custom kernels, multi-GPU, or the LiveMirror-style trick of displaying warped frames at 30 fps while generating keyframes at ~2–10 Hz.

### Cited Findings (published anchors only)
Frame budgets: 15 fps = **66.7 ms**, 24 fps = **41.7 ms**, 30 fps = **33.3 ms** per frame (throughput).

| System (published) | GPU | Resolution | fps → ms/frame | Latency | Source |
|---|---|---|---|---|---|
| StreamDiffusion SD-Turbo 1 step, TRT (image, no try-on) | RTX 4090 | ~512² (not stated) | 10.65 ms → ~94 fps | 1 frame | [arXiv 2312.12491v2](https://arxiv.org/html/2312.12491v2) |
| StreamDiffusion 4 steps, TRT | RTX 4090 | ~512² | 26.93 ms → ~37 fps | 1 frame | same |
| Live2Diff (video v2v), TRT | RTX 4090 | 512² | 16.43 fps → 60.9 ms | — | [HF](https://huggingface.co/Leoxing/Live2Diff) |
| StreamV2V | A100 | 512² | 20 fps → 50 ms | — | [arXiv 2405.15757](https://arxiv.org/abs/2405.15757) |
| LiveMirror CatVTON+LCM 4 step + TAESD (**try-on**) | RTX 4080 | 384×512 | 305 ms/keyframe (~3.3 Hz); display 25–29 fps via flow warp | ≈550 ms garment age | [arXiv 2611.30461](https://arxiv.org/abs/2611.30461) |
| LiveVVT (**try-on**, Wan 1.3B distilled, 4 steps) | not stated | 512×384 | 22.39 fps → 44.7 ms | 1.56 s first, ~0.5 s/update | [arXiv 2608.26714](https://arxiv.org/abs/2608.26714) |
| LongLive 1.3B BF16 / FP8 | H100 | 832×480 | 20.7 → 24.8 fps (48.3 → 40.3 ms) | — | [arXiv 2509.22622](https://arxiv.org/abs/2509.22622), [Han Lab](https://hanlab.mit.edu/projects/longlive) |
| LongLive 1.3B BF16 / INT8 | RTX 5090 | 832×480 | 12.6 → 16.4 fps (79.4 → 61.0 ms) | — | [arXiv 2509.22622](https://arxiv.org/abs/2509.22622) |
| LongLive 1.3B + VACE depth control | RTX 5090 | 368×640 | 22.3 → 17.2 fps (44.8 → 58.1 ms) | 539 → 698 ms/chunk | [arXiv 2602.14381](https://arxiv.org/abs/2602.14381) |
| Krea 14B + depth control | H100 | 320×576 | 16.2 → 13.5 fps | 741 → 887 ms/chunk | same |
| Self-Forcing 1.3B | H100 | ~832×480 (Wan2.1-1.3B default per LongLive paper; not stated on SF pages) | 17 fps → 58.8 ms | sub-second | [arXiv 2506.08009](https://arxiv.org/abs/2506.08009) |
| Matrix-Game 2.0 1.8B | H100 | (540p base) | 25 fps → 40 ms | — | [arXiv 2508.13009](https://arxiv.org/abs/2508.13009) |
| Seaweed APT2 8B, 1 NFE/frame | H100 | 736×416 | 24 fps → 41.7 ms | — | [arXiv 2506.09350](https://arxiv.org/abs/2506.09350) |
| StreamDiT 4B, 8 steps | H100 | 512p | 16 fps → 62.5 ms | — | [arXiv 2507.03745](https://arxiv.org/abs/2507.03745) |
| Runway Characters 57B, 4 steps | 4×H100 (TP-3 + decoder) | 704×1088 | 24.5 fps (159.3 ms / 4 frames) | 293 ms p50 chunk | [arXiv 2611.05642](https://arxiv.org/abs/2611.05642) |
| StreamDiffusionV2 14B, 1 step | 4×H100 | 512² | 57.2 fps | 0.34 s | same |

- L40S vs RTX 4090 for diffusion UNet inference (SDXL TensorRT, 1024², 30 steps): INT8 **2,339 vs 2,058 ms**, FP8 **2,168 vs 2,161 ms** — i.e., roughly the same class — [NVIDIA blog](https://developer.nvidia.com/blog/?p=81860)

### Inferences (ENGINEERING ESTIMATES — not published results)
Pixel scaling used: 512² = 262,144 px; 768² = 589,824 px (**2.25×** of 512²); 832×480 = 399,360 px (1.52×); 768×432 = 331,776 px (1.27×); 512×384 = 196,608 px (0.75×). Attention cost grows faster than linearly, so pixel ratios are a *lower bound* on extra compute.

**Path A — per-frame image diffusion try-on (StreamDiffusion-style, SD1.5/SD-Turbo-class, CatVTON-style person+garment concatenation), RTX 4090 / L40S**
- 512², 1 step + TRT: 10.65 ms × ~2 (concatenated garment roughly doubles latent tokens; assumption) ≈ 21 ms + person masking/pose ~5–10 ms (unconfirmed) ≈ **26–31 ms → ~32–38 fps ⇒ 30 fps budget (33.3 ms) just met.**
- 512², 4 steps + TRT: 26.93 × 2 ≈ 54 ms + 5–10 ≈ **59–64 ms → ~16 fps ⇒ meets 15 fps only.**
- 768², 1 step: 21 ms × 2.25 ≈ 48 ms + 5–10 ≈ **53–58 ms → ~17–19 fps ⇒ 15 fps yes, 24/30 no.**
- 768², 4 steps: ≈121 ms + → **~8 fps ⇒ fails all targets.**
- Reality check: LiveMirror's measured 305 ms (4 steps, 384×512, RTX 4080, no TRT) is **~5–6× slower** than this estimate, i.e., the estimate assumes full TensorRT + stream-batch + R-CFG/no-CFG + a 1-step try-on student that **does not exist publicly** (must be trained). Per-frame image models also have no temporal model → flicker on garments (needs feature banks/flow, adding cost).
- RTX 5090: no StreamDiffusion number found; expect ≥ 4090 (unconfirmed). L40S ≈ 4090 per NVIDIA SDXL table.

**Path B — causal video diffusion try-on (LiveVVT / LongLive / Self-Forcing class, Wan 1.3B, 4 steps, KV cache)**
- **H100**: LongLive 24.8 fps FP8 at 832×480; try-on conditioning overhead assumed like VACE control (+20–30%): 24.8 / 1.25 ≈ **~20 fps at 480p**. To reach 24 fps need ≈1.2× more → 3-step schedule or kernel work → **24 fps at ~480–512 px plausible**. 768² is 1.48× the pixels of 832×480 → ≈20 / 1.48 ≈ **~13–14 fps** → **15 fps borderline, 24 fps needs ~1.8×, 30 fps needs ~2.2×** (1-step APT2-style adversarial post-training or 2 GPUs). APT2 (24 fps, 736×416, 1×H100, 8B, 1 NFE) shows the 1-step route works at ~416p.
- **RTX 5090**: published LongLive+control 17.2 fps at 368×640 (≈0.9× of 512²) ⇒ **15 fps at ~512 px: met (published-adjacent)**. INT8 (+1.30× per LongLive) → ~22 fps; 3-step or TRT → **24 fps borderline-plausible**; 30 fps needs ≈1.75× over 17.2 → **not evidenced**. At 832×480 BF16 baseline is only 12.6 fps (INT8 16.4) → ~13 fps after try-on overhead → **15 fps borderline**; 768² → ~8–10 fps → **fails**.
- **RTX 4090 / L40S**: no published fps for these video models (gap). Assuming ≤ RTX 5090 throughput (unconfirmed ratio), expect **~10–15 fps at 368×640–512×384**, **15 fps borderline, 24/30 not realistic** on one card without 1–2-step distillation. L40S adds memory headroom but NVIDIA's SDXL data shows ~4090-class speed.
- **Latency caveat (all of Path B)**: chunked models carry **0.3–0.9 s** generation latency (LiveVVT ~0.5 s/update, VACE 539–698 ms/chunk, Runway 293 ms) plus WebRTC ~150–180 ms if cloud-hosted → **~0.5–1.1 s glass-to-glass** (estimate). For a mirror where the user watches their own motion, this lag is likely noticeable (threshold unsourced).

**Path C — async keyframe + optical-flow warp (LiveMirror) on RTX 4080/4090**
- Published: **display 25–29 fps at 720p**, generated garment refreshed every 370–490 ms (~2–3 Hz) — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461). Estimate: with TRT + 1–2-step student, keyframe rate could rise to ~5–10 Hz on a 4090 (unverified), while display stays 30 fps. This is the only path with published **≥24–30 fps display on a consumer GPU** for try-on, but the garment is not regenerated every frame (warping artifacts on fast motion/occlusion).

**Summary matrix (estimate unless marked "pub")**

| Target @ res | RTX 4090 / L40S | RTX 5090 | H100 (1 GPU) |
|---|---|---|---|
| 15 fps @ 512 px | Yes (Path A 4-step / Path C pub-display) ; Path B borderline | **Yes (pub-adjacent 17.2 fps @368×640)** | **Yes (pub 17–25 fps @416–480p)** |
| 24 fps @ 512 px | Path A 1-step only (needs custom 1-step try-on model) | Borderline (INT8 + fewer steps) | Plausible (FP8 24.8 pub for LongLive; try-on overhead → needs ~1.2×) |
| 30 fps @ 512 px | Path A 1-step borderline; Path C display-only (pub) | Not evidenced for Path B | Needs 1-step/2-step + FP8; not published for try-on |
| 15 fps @ 768 px | Path A 1-step only | Unlikely for Path B | Borderline |
| 24–30 fps @ 768 px | No | No | No on 1 GPU; multi-GPU (Runway-style 3–4 GPUs) or heavy custom engineering |

- Cost of reaching 24 fps on H100-class in the cloud (RunPod Secure $4.39/h SXM) vs Decart $72/h: self-hosting is ~16× cheaper per active hour in GPU terms, but only after the try-on model + engine exist (see Q2).

### Gaps
- No published fps for LongLive/Self-Forcing/Krea on RTX 4090 or L40S; RTX 4090→5090 speed ratio for video DiTs not sourced.
- LiveVVT inference GPU unknown — its 22.39 fps cannot be mapped to hardware.
- Cost of person segmentation/pose/parsing per frame on these GPUs not sourced (assumed 5–10 ms).
- Whether 1-step distillation preserves garment texture/logo fidelity (critical for try-on) is unmeasured in any found source; LiveMirror found even the tiny VAE degraded prints.
- Acceptable mirror lag threshold (ms) for try-on UX not found in sources.
- No independent measurement of Decart Lucy VTON fps/latency to benchmark against.
