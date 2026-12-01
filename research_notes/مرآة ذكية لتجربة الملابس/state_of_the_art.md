# State of the Art (as of 2026-12-01): Real-Time Virtual Try-On, AI Smart Mirrors, Video VTON, Generative Fitting Rooms, Real-Time Video Diffusion, AR Clothing Try-On, Garment Transfer, Real-Time Cloth Simulation

Verification date for all links and facts: 2026-12-01. arXiv metadata (titles, first-submission dates, abstracts) was pulled from the arXiv API (export.arxiv.org) on that date. Project pages, docs and articles were checked for HTTP 200 on that date. Exceptions: `decart.ai/publications/mirage` returned 404. GitHub URLs returned 403 to plain curl (rate limiting), but the Self-Forcing, StreamDiffusionV2 and SAM 2 READMEs loaded through a fetch tool. TechCrunch and Retail Gazette returned 403 to automated checks (bot blocking). They are cited from search-engine listings and are backed by a second source that loaded.

Tags used below:
- Output type: **[LIVE]** means live or streaming generation, frame by frame as input arrives. **[OFFLINE-VIDEO]** means whole-clip or batch video generation. **[IMAGE]** means still images.
- Evidence type: **[MEASURED]** means a number published in a paper's own benchmark. **[CLAIM]** means a vendor or marketing statement with no published method. **[DERIVED]** means my own arithmetic from published numbers.

---

## Q1. Real-time video diffusion: which systems run live (streaming) video-to-video or world-model generation, and at what fps, latency, resolution and GPU?

### Takeaway
By late 2026, autoregressive "causal" video diffusion has made live generation routine:
- **Single datacenter GPU (H100):** 1.3B models distilled to 1–4 steps (Self-Forcing family) reach ~16–29 FPS at ~480p with ~0.5–1 s time-to-first-frame.
- **Multi-GPU:** 24 fps at 720p and above needs several GPUs (Seaweed-APT2 on 8×H100; Runway's 57B model on 4×H100).
- **Consumer GPU, best result:** Matrix-Game 4.0 runs 480p at 60 FPS on one RTX 5090 with 112 ms key-to-display latency, using 1–2 denoising steps. That is a game-rendering task, not try-on.
- **Evidence quality:** Most commercial "real-time" claims (Decart MirageLSD/Lucy, Krea) are vendor statements. The academic numbers come with stated GPUs.

### Cited Findings

**Foundational, image-based streaming (per-frame img2img, weak temporal consistency)**
- **StreamDiffusion** (Kodaira et al., arXiv 19 Dec 2023) [LIVE][MEASURED]. A pipeline-level method (Stream Batch, residual CFG, stochastic similarity filter) that reaches "up-to 91.07fps on one RTX4090" for image-to-image. It is image-based, so each frame is generated independently. Resolution is not stated in the abstract (unconfirmed). — [arXiv 2312.12491](https://arxiv.org/abs/2312.12491)
- StreamDiffusionV2's authors state that earlier "image-based streaming diffusion models ... have hit limits on temporal consistency." — [arXiv 2511.07399](https://arxiv.org/abs/2511.07399)
- **StreamV2V** (Liang et al., arXiv 24 May 2024, ICLR 2025) [LIVE][MEASURED]. Streaming video-to-video with a "feature bank" of past-frame keys and values, used on image diffusion models without fine-tuning. Runs "20 FPS on one A100 GPU", which the authors put at 15×, 46×, 108× and 158× faster than FlowVid, CoDeF, Rerender and TokenFlow. Resolution is unconfirmed. — [arXiv 2405.15757](https://arxiv.org/abs/2405.15757); [project page](https://jeff-liangf.github.io/projects/streamv2v)

**Autoregressive video diffusion (the current paradigm)**
- **CausVid** (Yin et al., Adobe/MIT, arXiv 10 Dec 2024, CVPR 2025) [LIVE][MEASURED]. Distills a bidirectional DiT into a 4-step causal generator using DMD. Results: "9.4 FPS on a single GPU" with KV caching, and VBench-Long 84.27. Supports zero-shot streaming video-to-video. — [arXiv 2412.07772](https://arxiv.org/abs/2412.07772); [project](https://causvid.github.io/)
- **Self Forcing** (Huang et al., arXiv 9 Jun 2025, NeurIPS 2025 spotlight) [LIVE][MEASURED].
  - Trains with autoregressive self-rollout and a rolling KV cache.
  - Project page: "480P videos with an initial latency of ~0.8 seconds, after which frames are generated ... at ~16 FPS on a single H100 GPU and ~10 FPS on a single 4090 with some optimizations." It also claims 150–400× lower latency than Wan2.1, SkyReels2 and MAGI-1.
  - Sources: [arXiv 2506.08009](https://arxiv.org/abs/2506.08009); [project](https://self-forcing.github.io/)
  - README: base model Wan2.1-T2V-1.3B; needs "Nvidia GPU with at least 24 GB memory"; tested on RTX 4090, A100 and H100. — [GitHub](https://github.com/guandeh17/Self-Forcing)
- **Self-Forcing++** (Cui et al., ByteDance, arXiv 2 Oct 2025) [OFFLINE/AR]. Extends length "up to 20x beyond teacher's capability", up to 4 min 15 s of video. No fps is given in the abstract. — [arXiv 2510.02283](https://arxiv.org/abs/2510.02283)
- **LongLive** (Yang et al., NVIDIA, arXiv 26 Sep 2025) [LIVE][MEASURED].
  - Frame-level autoregressive model with KV re-cache for prompt switches and a frame sink.
  - "Sustains 20.7 FPS on a single NVIDIA H100" with a 1.3B model, and supports videos up to 240 s on one H100.
  - Supports INT8 inference "with only marginal quality loss".
  - Fine-tuning took 32 GPU-days.
  - Sources: [arXiv 2509.22622](https://arxiv.org/abs/2509.22622); code at [github.com/NVlabs/LongLive](https://github.com/NVlabs/LongLive) (link given in the arXiv comment; not loaded directly)
- **Seaweed-APT2 / AAPT** (Lin et al., ByteDance Seed, arXiv 11 Jun 2025, NeurIPS 2025) [LIVE][MEASURED]. Autoregressive adversarial post-training with 1 NFE per latent frame. An 8B model runs at "24fps, streaming video generation at 736x416 resolution on a single H100, or 1280x720 on 8xH100 up to a minute long (1440 frames)." — [arXiv 2506.09350](https://arxiv.org/abs/2506.09350); [project](https://seaweed-apt.com/2)
- **MotionStream** (Shin et al., Adobe/CMU, arXiv 3 Nov 2025, ICLR 2026) [LIVE][MEASURED]. Motion-trajectory-controlled generation, distilled with Self Forcing plus DMD. "Sub-second latency with up to 29 FPS streaming generation on a single GPU." The GPU is not named in the abstract; the Self-Forcing project page describes it as "29 FPS". — [arXiv 2511.01266](https://arxiv.org/abs/2511.01266); [project](https://joonghyuk.com/motionstream-web/)
- **StreamDiffusionV2** (Feng et al., arXiv 10 Nov 2025, MLSys 2026) [LIVE video-to-video][MEASURED].
  - Training-free serving system on top of Wan2.1 1.3B/14B causal-DMD checkpoints.
  - Abstract: "Without TensorRT or quantization, StreamDiffusionV2 renders the first frame within 0.5s and attains 58.28 FPS with a 14B-parameter model and 64.52 FPS with a 1.3B-parameter model on four H100 GPUs." With more steps: 31.62 FPS (14B) and 61.58 FPS (1.3B).
  - Supports 1–4 denoising steps.
  - Project page: prior systems "far exceed the required TTFF (about 1s)" on H100.
  - Sources: [arXiv 2511.07399](https://arxiv.org/abs/2511.07399); [project](https://streamdiffusionv2.github.io/)
  - README: example config is 480×832 at 2 steps; public release 2025-10-06; Blackwell support added 2026-05-17; MLSys 2026 Best Research Paper Award (2026-05-18). It has an offline v2v script and a "Live Stream APP" web UI. — [GitHub](https://github.com/chenfengxu714/StreamDiffusionV2)
- **X-Streamer** (Xie et al., ByteDance, arXiv 25 Sep 2025) [LIVE]. A digital human that runs live video calls from one portrait using a chunk-wise autoregressive diffusion "Actor". It "runs in real time on two A100 GPUs", sustaining hours-long chats. fps and resolution are not in the abstract. — [arXiv 2509.21574](https://arxiv.org/abs/2509.21574); [project](https://byteaigc.github.io/X-Streamer)

**Commercial and vendor systems (treat as claims)**
- **Krea Realtime 14B** (Krea blog, Oct 2025; open weights on Hugging Face) [LIVE][CLAIM by vendor, single-GPU spec given].
  - Distilled from Wan 2.1 14B with Self-Forcing.
  - "Text-to-video inference speed of 11fps using 4 inference steps on a single NVIDIA B200 GPU", and "as little as 1 second of latency to receive the first frames."
  - Supports real-time restyling of video streams.
  - Sources: [Krea blog](https://www.krea.ai/blog/krea-realtime-14b); [HF model](https://huggingface.co/krea/krea-realtime-video)
- **MirageLSD (Decart, "Live-Stream Diffusion", 2025)** [LIVE video-to-video][CLAIM]. Decart claims each frame is generated within "under 40 milliseconds" to sustain 24 FPS, a "16× improvement in responsiveness", and "infinite, real-time video generation with zero latency" (eWeek quoting Decart). Decart's publication URL returned 404 on 2026-12-01, and I found no independent benchmark or arXiv paper. — [eWeek](https://www.eweek.com/news/decart-mirage-ai-live-video-rea-time-changes/)
- **Decart Lucy 2.5** (on fal.ai) [LIVE video editing incl. try-on][CLAIM]. "Real-time at 30fps with near-zero latency", priced at $0.04 per second. No hardware, resolution or method is disclosed. — [fal.ai Lucy 2.5](https://fal.ai/lucy-2.5)
- **Genie 3** (Google DeepMind, 2025) [LIVE world model][CLAIM/blog]. "Dynamic worlds that you can navigate in real time at 24 frames per second, retaining consistency for a few minutes at a resolution of 720p." Hardware is not disclosed. — [DeepMind blog](https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/)

**Late-2026 frontier (arXiv, mostly measured)**
- **Matrix-Game 4.0** (arXiv 20 Oct 2026) [LIVE][MEASURED].
  - Distilled causal renderer that turns low-poly engine frames into detailed video, using 4-frame chunks and 1–2 denoising steps.
  - "480p, 60 FPS gameplay on a single NVIDIA RTX5090 with a key-press-to-display latency of 112ms."
  - Single-step: 83 FPS steady state with 18.2 GiB peak memory. With fixed prompts: 67 FPS on RTX 5080 and 58 FPS on RTX 5070 Ti.
  - Code and weights are released.
  - Sources: [arXiv 2610.27999](https://arxiv.org/abs/2610.27999); [project](https://matrix-game-v4-0.github.io/page/)
- **TriTD** (arXiv 19 Oct 2026) [LIVE][MEASURED]. A distillation method for autoregressive video, "26.8 FPS on a single H100 GPU". — [arXiv 2610.26165](https://arxiv.org/abs/2610.26165)
- **Runway Characters** (arXiv 3 Nov 2026) [LIVE, production][MEASURED].
  - Serves a ~57B autoregressive video DiT (4 denoising passes per chunk) at 704×1088 and 24 fps on four H100s.
  - Diffusion step cut from 240.9 ms to 147.4 ms per 4-frame chunk.
  - In production the worker "averaged above 23.5 fps in 99.5% of sessions".
  - The pipeline takes 0.49 s of a 2.1 s median conversational turn.
  - Source: [arXiv 2611.05642](https://arxiv.org/abs/2611.05642)
- **Streaming-AAA** (arXiv 19 Nov 2026) [LIVE][MEASURED]. "1080p gameplay videos at 43 FPS with 198 ms end-to-end latency ... on merely NVIDIA A800 GPUs". The GPU count is not given in the abstract. — [arXiv 2611.26040](https://arxiv.org/abs/2611.26040)
- **Wave Forcing** (arXiv 31 Oct 2026) [LIVE][MEASURED]. On Wan2.1-T2V-1.3B, 4-step generation reaches "134.8 end-to-end FPS on eight H200 GPUs" (7.07× single-GPU throughput). — [arXiv 2611.00859](https://arxiv.org/abs/2611.00859)
- **SVEET (Streaming Video Editing with Easy Adaptation)** (arXiv 21 Sep 2026) [LIVE video-to-video editing][MEASURED]. Converts a bidirectional video model to streaming editing, "15 FPS on a single H100 GPU without any auxiliary acceleration". — [arXiv 2609.24788](https://arxiv.org/abs/2609.24788)
- **Vidu S2** (ShengShu/Vidu, arXiv 10 Sep 2026) [LIVE].
  - S2-Avatar: "real-time 720p" at "25~42 FPS" (GPU not specified).
  - S2-Editing: "editing a video stream in real time, including style rendering, clothing replacement, character replacement, and background replacement", with no fps or latency reported.
  - Sources: [arXiv 2609.11638](https://arxiv.org/abs/2609.11638); [demo](https://vidu.com/vidu-stream)
- **Waypoint-1.5** (arXiv 29 Sep 2026) [LIVE world model]. "Real-time diffusion world model ... on consumer-grade hardware", with two resolution variants. Numbers are not in the abstract (unconfirmed). — [arXiv 2609.37107](https://arxiv.org/abs/2609.37107)

### Inferences
- **What a single consumer GPU can do:** live generative video-to-video at about 480p and 10–30 fps is achievable with 1.3B-class causal models at 1–4 steps. Self-Forcing reports ~10 FPS on an RTX 4090. Matrix-Game 4.0 reports 60 FPS at 480p on an RTX 5090, but with 1–2 steps on a narrow domain. 720p at 24+ fps with large models still needs datacenter or multi-GPU hardware, or a cloud API.
- **Latency is the binding constraint for a mirror, not throughput.** Chunked autoregressive methods emit 3–4 frames per chunk, so time-to-first-frame of ~0.5–1.6 s and per-update latency of hundreds of ms are typical. The best published end-to-end interactive figure found is Matrix-Game 4.0's 112 ms.
- **The speed tricks are transferable to try-on:** DMD or self-forcing distillation, rolling KV cache with attention sinks, TAEHV-style tiny VAEs, and FP8/INT8. LiveVVT (Q3) is the first try-on paper to apply them.

### Gaps
- No independent benchmark of MirageLSD, Lucy or Krea latency was found, and Decart's own MirageLSD publication page was unreachable (404).
- StreamDiffusionV2's single-RTX-4090 FPS exists as a figure (Fig. 7) on the project page, but I did not extract a numeric value.
- Resolutions for StreamDiffusion v1 and StreamV2V are not stated in their abstracts (unconfirmed).
- Hardware for Genie 3 is not disclosed.

---

## Q2. Video virtual try-on research (2024–2026): methods, inference time, and whether any is real-time

### Takeaway
Video VTON research has moved from U-Net and Stable Diffusion with temporal modules (2024) to large video DiTs built mostly on Wan2.1 (2025–2026). It is now adding mask-free, interactive, multi-garment and camera-controllable variants. Nearly all of these methods are **offline**: they take minutes per clip. For example, 64 frames at 624×832 take ~205–345 s on one H20 for ViViD, CatV2TON and MagicTryOn. The exceptions are distilled variants: MagicTryOn-Turbo (~6.7 s per 64 frames, offline) and **LiveVVT (Aug 2026)**, the first paper to report streaming real-time video try-on (22.39 FPS at 512×384).

### Cited Findings

**2024: U-Net/SD and early DiT**
- **Tunnel Try-on** (Xu et al., arXiv 26 Apr 2024) [OFFLINE-VIDEO]. Diffusion-based. Uses a Kalman-smoothed "focus tunnel" crop around clothing plus an environment encoder. Bills itself "the first attempt toward the commercial-level application of virtual try-on in videos". No speed in the abstract. — [arXiv 2404.17571](https://arxiv.org/abs/2404.17571); [project](https://mengtingchen.github.io/tunnel-try-on-page/)
- **ViViD** (Fang et al., arXiv 20 May 2024) [OFFLINE-VIDEO]. SD-based with a Garment Encoder, Pose Encoder and temporal modules, plus a new large video try-on dataset. — [arXiv 2405.11794](https://arxiv.org/abs/2405.11794); [project](https://becauseimbatman0.github.io/ViViD)
  - Measured speed by others: 204.18 s for 64 frames at 624×832 on one NVIDIA H20, using 62.59 GB (MagicTryOn Table 1) — [arXiv 2505.21325](https://arxiv.org/abs/2505.21325). Also 1.409 FPS on an A100 (SwiftTry re-evaluation) — [arXiv 2412.10178](https://arxiv.org/abs/2412.10178).
- **VITON-DiT** (Zheng et al., arXiv 28 May 2024) [OFFLINE-VIDEO]. Described as the first DiT-based video try-on. Trained on unpaired dance videos and uses Interpolated Auto-Regressive inference for long videos. — [arXiv 2405.18326](https://arxiv.org/abs/2405.18326)
- **WildVidFit** (He et al., arXiv 15 Jul 2024) [OFFLINE-VIDEO]. An image-trained controlled diffusion model with video-MAE guidance for temporal smoothness. — [arXiv 2407.10625](https://arxiv.org/abs/2407.10625)
- **Fashion-VDM** (Karras et al., Google, arXiv 31 Oct 2024, SIGGRAPH Asia 2024) [OFFLINE-VIDEO]. "Single-pass 64-frame, 512px video generation", using split classifier-free guidance and joint image-video training. — [arXiv 2411.00225](https://arxiv.org/abs/2411.00225)
- **PEMF-VTO** (arXiv 4 Dec 2024) [OFFLINE-VIDEO]. Point-enhanced, mask-free. — [arXiv 2412.03021](https://arxiv.org/abs/2412.03021)
- **SwiftTry** (Nguyen et al., arXiv 13 Dec 2024) [OFFLINE-VIDEO][MEASURED].
  - Frames video try-on as conditional video inpainting and uses "ShiftCaching" to avoid recomputing overlapping frames.
  - Reported 2.270 FPS on an A100 40GB, versus ViViD 1.409 FPS (≈0.44 s per frame [DERIVED]).
  - The paper's own tables are internally inconsistent: the "without ShiftCaching" FPS is 1.177 in one table and 1.544 in another.
  - Introduces the TikTokDress dataset.
  - Sources: [arXiv 2412.10178](https://arxiv.org/abs/2412.10178); [project](https://swift-try.github.io/)
- **Dynamic Try-On** (Zheng et al., arXiv 13 Dec 2024, BMVC 2025) [OFFLINE-VIDEO]. DiT backbone reused as the garment encoder, plus limb-aware dynamic attention. — [arXiv 2412.09822](https://arxiv.org/abs/2412.09822); [project](https://zhengjun-ai.github.io/dynamic-tryon-page/)

**2025: video-DiT era**
- **RealVVT** (arXiv 15 Jan 2025) [OFFLINE-VIDEO]. Built on video foundation models with a pose-guided long-video technique. — [arXiv 2501.08682](https://arxiv.org/abs/2501.08682)
- **CatV2TON** (Chong et al., arXiv 20 Jan 2025) [OFFLINE-VIDEO]. One DiT handles both image and video try-on via temporal concatenation, with overlapping-clip inference and AdaCN. Introduces the ViViD-S dataset. Measured by others: 209.13 s for 64 frames at 624×832 on an H20, using 27.66 GB. — [arXiv 2501.11325](https://arxiv.org/abs/2501.11325); timing from [arXiv 2505.21325](https://arxiv.org/abs/2505.21325)
- **3DV-TON** (Wei et al., arXiv 24 Apr 2025) [OFFLINE-VIDEO]. Keyframe image try-on, then a reconstructed and animated textured 3D mesh used as frame-level guidance. Introduces the HR-VVT benchmark (130 videos). — [arXiv 2504.17414](https://arxiv.org/abs/2504.17414)
- **DPIDM** ("Pursuing Temporal-Consistent Video Virtual Try-On via Dynamic Pose Interaction", arXiv 22 May 2025) [OFFLINE-VIDEO]. — [arXiv 2505.16980](https://arxiv.org/abs/2505.16980)
- **MagicTryOn** (Li et al., vivo, arXiv 27 May 2025, v3 Sep 2025) [OFFLINE-VIDEO][MEASURED].
  - Wan2.1-Fun-Control-based DiT with garment-aware spatiotemporal RoPE.
  - Table 1, single H20, 64 frames at 624×832: 20-step model takes **345.27 s** (51.51 GB); **MagicTryOn-Turbo (4-step DMD) takes 6.69 s** (21.32 GB).
  - The paper says Turbo enables "real-time inference" but reports no FPS. 6.69 s / 64 frames ≈ 9.6 frames/s of throughput [DERIVED], but this is whole-clip, not streaming.
  - Parameter count is not stated in the body (a reference suggests 14B, unconfirmed).
  - Sources: [arXiv 2505.21325](https://arxiv.org/abs/2505.21325); [project](https://vivocameraresearch.github.io/magictryon)
- **ChronoTailor** (arXiv 6 Jun 2025) — [arXiv 2506.05858](https://arxiv.org/abs/2506.05858). **Video VTON with Conditional DiT Inpainter** (arXiv 26 Jun 2025) — [arXiv 2506.21270](https://arxiv.org/abs/2506.21270). Both [OFFLINE-VIDEO].
- **DreamVVT** (Zuo et al., ByteDance, arXiv 4 Aug 2025) [OFFLINE-VIDEO]. Two stages: (1) a VLM-assisted multi-frame keyframe try-on, then (2) a pretrained video generator with LoRA, conditioned on skeleton maps, keyframes and motion descriptions. No speed in the abstract. — [arXiv 2508.02807](https://arxiv.org/abs/2508.02807); [project](https://virtu-lab.github.io/)
- **OIE ("Once Is Enough")** (arXiv 9 Oct 2025) [OFFLINE-VIDEO]. Image try-on on the first frame, then first-frame-conditioned video generation; claims parameter and compute efficiency. — [arXiv 2510.07654](https://arxiv.org/abs/2510.07654)
- **Eevee** (arXiv 24 Nov 2025) [OFFLINE-VIDEO]. High-resolution close-up try-on dataset and the VGID garment-consistency metric. — [arXiv 2511.18957](https://arxiv.org/abs/2511.18957)
- **KeyTailor** (arXiv 23 Dec 2025, CVPR 2026) [OFFLINE-VIDEO]. Keyframe-driven detail injection. Introduces the ViT-HD dataset of 15,070 videos at 810×1080. — [arXiv 2512.20340](https://arxiv.org/abs/2512.20340)

**2026: mask-free, interactive, multi-item, camera control, streaming**
- **TripVVT** (arXiv 30 Apr 2026) [OFFLINE-VIDEO]. TripVVT-10K in-the-wild triplet dataset and a coarse human-mask baseline. Claims to beat academic and *commercial* systems. — [arXiv 2604.27958](https://arxiv.org/abs/2604.27958)
- **iTryOn** (arXiv 20 May 2026, ICML 2026) [OFFLINE-VIDEO]. "Interactive VVT": the person touches or handles the garment; uses a 3D hand prior and action captions. — [arXiv 2605.21431](https://arxiv.org/abs/2605.21431)
- **OmniTryOn** (arXiv 7 Jun 2026) [OFFLINE-VIDEO]. Multi-object "try-on anything" in one pass with no external priors (masks). Code is public. — [arXiv 2606.08514](https://arxiv.org/abs/2606.08514)
- **TryOnCrafter** (arXiv 24 Jun 2026, ECCV 2026) [OFFLINE-VIDEO]. Camera-controllable video try-on through a 3DGS clothed-avatar "4D proxy" animated by SMPL-X. — [arXiv 2606.26092](https://arxiv.org/abs/2606.26092)
- **UniVVT** (arXiv 6 Aug 2026) [OFFLINE-VIDEO]. End-to-end, MLLM-conditioned, with no mask, pose or warping modules at inference. — [arXiv 2608.05745](https://arxiv.org/abs/2608.05745)
- **FlowVVTON** (arXiv 31 Aug 2026) [OFFLINE-VIDEO]. Mask-free, using optical flow only as training supervision. "5.7× VFID-R improvement over SwiftTry". — [arXiv 2608.30450](https://arxiv.org/abs/2608.30450)
- **BooM-VVT** (arXiv 3 Sep 2026, ACM MM 2026) [OFFLINE-VIDEO]. Mask-free and keyframe-driven, with the OmniView multi-view dataset. — [arXiv 2609.04120](https://arxiv.org/abs/2609.04120); [project](https://boomvvt.github.io/boomvvt)
- **TexTailor** (arXiv 30 Sep 2026) [OFFLINE-VIDEO]. High-resolution texture preservation on a video DiT. — [arXiv 2609.39335](https://arxiv.org/abs/2609.39335)
- **LiveVVT** (Cao et al., arXiv 27 Aug 2026) [LIVE][MEASURED]. Details are in Q3.

**Image try-on in production (context)**
- **Tstars-Tryon 1.0** (arXiv 21 Apr 2026) [IMAGE].
  - A commercial image try-on system "heavily optimized for inference speed, delivering near real-time generation".
  - Takes up to 6 reference images across 8 fashion categories.
  - "Deployed at an industrial scale on the Taobao App, serving millions of users with tens of millions of requests."
  - Source: [arXiv 2604.19748](https://arxiv.org/abs/2604.19748)

### Inferences
- **Research direction 2025–2026:** removing masks and parsers (UniVVT, FlowVVTON, BooM-VVT, OmniTryOn) and adding realism (hand-garment interaction, camera control, close-ups). Speed has been a secondary concern for most papers. LiveVVT and MagicTryOn-Turbo are the only ones found with explicit distillation for speed.
- **Keyframe-then-video pipelines** (DreamVVT, OIE, KeyTailor, BooM-VVT) map naturally onto a mirror UX: take a high-quality "hero" still first, then stream the motion. LiveVVT also uses a "frontal try-on keyframe" as persistent memory.

### Gaps
- Inference times for most 2025–2026 papers (DreamVVT, UniVVT, TripVVT, OmniTryOn, KeyTailor and others) are not in their abstracts. I did not extract them from the full texts.
- Several papers do not state their GPU or resolution in the abstract.

---

## Q3. Real-time video try-on specifically: is there any paper or system showing live (≥15 fps) garment transfer on webcam or streaming video (non-3D)?

### Takeaway
Yes. As of 2026-12-01 there are four categories of evidence:
- **(a) Research, streaming diffusion:** LiveVVT (Aug 2026) reports **22.39 FPS at 512×384 after a 1.56 s first chunk**, with ~0.5 s per-update latency. The inference GPU is unspecified and no code has been released.
- **(b) Research, older lightweight 2D network:** DM-VTON (2023) runs **40 FPS on a Tesla T4**. It is image-based (per frame), with lower fidelity and no temporal modeling.
- **(c) Commercial, phone-class 2D garment transfer:** Snap Lens Studio's Garment Transfer does live upper-body transfer on phones, upper body only.
- **(d) Commercial, cloud generative live try-on:** Decart Lucy VTON (live webcam over WebRTC, 720p) is already integrated into the LOOOK.AI smart mirror (Mar 2026). Vidu S2-Editing also claims real-time stream clothing replacement. Neither publishes fps or latency for try-on.

### Cited Findings

**Research**
- **LiveVVT: High-Fidelity Video Virtual Try-On in Real Time** (Cao, Feng, Duan, Wang et al., arXiv 27 Aug 2026) [LIVE][MEASURED].
  - Method: a "rolling streaming diffusion framework" with bounded look-ahead. It jointly denoises N=4 chunks of 3 latent frames each and "emit[s] one clean chunk per iteration".
  - Memory: a temporal memory (L=21) and a persistent global appearance memory built from the garment plus a frontal try-on keyframe.
  - Distillation: progressive, including "Collaborative Matching Distillation".
  - Abstract: "26× lower latency and 11× higher throughput".
  - Source: [arXiv 2608.26714](https://arxiv.org/abs/2608.26714)
  - Full-text numbers:
    - All latency and throughput figures at **512×384**.
    - "Produces its first chunk in 1.56 seconds and subsequently sustains 22.39 FPS". Per-update latency is ~0.5 s and stays stable as the stream grows.
    - Versus MagicTryOn-1.3B: latency 26.35× lower and throughput 11.37× higher. Versus VACE: 100.64× and 72.22×.
    - Initialized from Wan2.1-Fun-V1.1-1.3B-Control, with a 14B teacher. Trained on 8×A100 80GB. **The inference GPU is not specified.**
    - Image mode: 0.31 s per image, versus CatVTON 1.13 s and IDM-VTON 5.25 s.
    - No project or code URL was found.
    - Whether the input was a live webcam is not stated. The paper says "source-person stream".
    - Source: [arXiv HTML](https://arxiv.org/html/2608.26714)
- **DM-VTON: Distilled Mobile Real-time Virtual Try-On** (Nguyen-Ngoc et al., arXiv 26 Aug 2023, ISMAR 2023 poster) [IMAGE per-frame][MEASURED]. Parser-free teacher→student distillation with a "Mobile Generative Module". Achieves "40 frames per second on a single Nvidia Tesla T4 GPU and only take up 37 MB of memory". Resolution is not given in the abstract (unconfirmed; likely VITON-class low resolution). — [arXiv 2308.13798](https://arxiv.org/abs/2308.13798); [project](https://sites.google.com/view/ltnghia/research/DMVTON)
- **MagicTryOn-Turbo** (2025) [OFFLINE-VIDEO]. ~9.6 frames/s of effective throughput [DERIVED from 6.69 s per 64 frames on an H20]. This is a whole-clip computation, not streaming, so it is not live. — [arXiv 2505.21325](https://arxiv.org/abs/2505.21325)
- **Vidu S2-Editing** (arXiv 10 Sep 2026) [LIVE][CLAIM-level for speed].
  - Real-time stream editing that includes "clothing replacement", trained with a 200,000-video try-on subset.
  - On the ViViD unpaired test set it reports VFID-I 9.95, versus CatV2TON 19.51 and ViViD 21.80.
  - **No fps or latency is reported** for editing. The paper notes that inference delay is "more noticeable" in editing than in generation.
  - Sources: [arXiv 2609.11638](https://arxiv.org/abs/2609.11638); [demo](https://vidu.com/vidu-stream)

**Commercial**
- **Snap Lens Studio "Garment Transfer"** [LIVE on phone][vendor docs].
  - Applies "an image of an upper body garment ... transferred in real-time on a person in AR."
  - Performance by device: "Full live video quality" on mid to high-end iPhones; "Fast live" mostly on high-end Androids; tap-to-capture fallback on other devices.
  - Limitations: one person only; **upper-body garments only (shirts, sweatshirts, hoodies, coats); "Loose-fitting garments are not supported"**; works best facing the camera with hands at the sides; hands or hair covering the garment cause problems.
  - Supported on Snapchat and Camera Kit Web/Mobile.
  - fps numbers are not published.
  - Source: [Lens Studio docs](https://docs.lensstudio.com/develop/capabilities/ar/try-on/garment-transfer) (redirect from [developers.snap.com](https://developers.snap.com/lens-studio/features/try-on/garment-transfer))
- **Decart Lucy VTON (real-time)** [LIVE, cloud][vendor docs].
  - Input: live camera via `getUserMedia` into `client.realtime.connect()`, conditioned on a text prompt and/or a garment image.
  - Versions: `lucy-vton-latest` → `lucy-vton-3.6`; `lucy-vton-3.5` "at 720p". There is also a "fast mode" billed at 2× the standard rate.
  - A batch endpoint handles MP4 video.
  - SDKs: JS, Python, Android and Swift.
  - **The docs give no numeric fps or latency** ("minimal latency").
  - Source: [Decart docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on)
  - Platform pricing: Lucy VTON models at 720p, 2 credits per second — [Decart platform](https://platform.decart.ai/models/lucy-vton-realtime). On fal, Lucy 2.1 VTON Realtime costs "$0.02 per second" — [fal llms.txt](https://fal.ai/models/decart/lucy2-vton/realtime/llms.txt)
- **LOOOK.AI (by FFFACE.ME) smart mirror + Decart SDK** (announced 24 Mar 2026) [LIVE, commercial].
  - A "real-time AI clothing try-on feature through the integration of Decart SDK".
  - Garments come from 2D product photos, with "no need for traditional 3D modeling".
  - No fps, latency, hardware or named retailer deployments are disclosed.
  - Invidis caveat: "digital mirrors still can't match the visual quality of traditional ones" and "In premium retail, color accuracy is crucial."
  - Sources: [Auganix](https://www.auganix.org/?p=18241); [invidis](https://invidis.com/sixteen-nine/2026/03/31/loook-ai-generates-outfits-for-virtual-try-on-directly-from-product-images/)

### Inferences
- **Not found:** open-source, measured, ≥15 fps, temporally consistent generative video try-on at ≥720p on a single consumer GPU. LiveVVT comes closest (512×384, GPU unspecified, no code). DM-VTON is fast but per-frame and low resolution. Snap's Garment Transfer is the most deployed real-time 2D method, but only for upper-body, tight-to-regular garments.
- **Fastest path to a production mirror today:** a cloud generative API (Decart Lucy VTON) streamed over WebRTC. The trade-offs are per-second cost (~$0.02–0.04/s on fal), network latency, store bandwidth and privacy, since customer video leaves the store.
- **On-premises option:** a LiveVVT-style distilled 1.3B Wan model on an RTX 5090-class GPU is plausible, by analogy with Matrix-Game 4.0 (480p at 60 FPS on an RTX 5090) and Self-Forcing (~10 FPS on an RTX 4090). This is an inference that has not been demonstrated for try-on.
- **Latency on a mirror:** chunked streaming diffusion (~0.5 s per update for LiveVVT; ~1 s TTFF for Krea and StreamDiffusionV2-class systems) will show as lag behind the user's movement. One HCI study of public try-on displays found that "interaction fatigue is primarily driven by visuomotor latency" — [arXiv 2608.23345](https://arxiv.org/abs/2608.23345).

### Gaps
- PF-AFN and other flow-based parser-free GAN methods: I did not verify published fps numbers, so they are omitted.
- Snap Garment Transfer: no published fps or model details beyond device tiers.
- Decart Lucy VTON: no published fps, end-to-end latency, model card or independent evaluation.
- LiveVVT: inference GPU and webcam testing are unstated.

---

## Q4. AR clothing try-on (3D garments over body tracking) and the SDK landscape: maturity and limitations

### Takeaway
3D AR try-on is mature and commercially available. It is low-latency and runs on phones and the web: Snap Lens Studio and Camera Kit (3D Body Mesh, External Mesh, Cloth Simulation try-on), Banuba, and DeepAR (now owned by Zalando). Its known weaknesses for clothing are:
- it needs a 3D asset per SKU;
- realism is limited for loose or flowing garments;
- physics is approximate or quasi-static;
- occlusion is handled by body-mesh occluders.

Meta's Spark AR (the third-party platform) was shut down on 14 Jan 2025.

### Cited Findings
- **Snap Lens Studio "Clothing Try-On":** outfits "automatically deform to any body without needing to be rigged" via External Mesh plus Body Mesh tracking. It can use an occluder built from submeshes and supports blendshapes (e.g., a hoodie zipper). There is a hands-free interface for use "far away from the camera". Supported on Snapchat and Camera Kit Web/Mobile. Cloth simulation is covered on a separate "Cloth Simulation Try-On" page. — [Lens Studio docs](https://docs.lensstudio.com/develop/capabilities/ar/try-on/clothing-try-on)
- **Snap Camera Kit commercial terms:** Snap's 2026 posts say Camera Kit can be "fully monetized across web and mobile", and that a lens can be published on Snapchat and embedded in a brand's checkout flow (vendor source). — [Snap AR blog, Apr 27 2026](https://ar.snap.com/blog/ar-virtual-try-on-ecommerce-lens-studio); [WebAR Camera Kit guide](https://ar.snap.com/blog/guide-web-ar-camera-kit)
- **Snap AR Mirror (in-store):** announced at Snap Partner Summit in April 2023, with Nike and Men's Wearhouse testing it in select stores. I found no 2025–2026 news of new rollouts. — [Snap newsroom 2023](https://newsroom.snap.com/sps-2023-transforming-retail-with-the-ares-shopping-suite); [Glossy](https://www.glossy.co/fashion/snapchat-unveils-in-store-ar-mirrors-and-highlights-shopping-tools-at-snap-partner-summit)
- **Meta Spark:** Meta announced in Aug 2024 that third-party AR effects (Meta Spark Studio and Hub) would no longer be available from **14 January 2025**. Meta's first-party effects stay. — [Meta Spark blog](https://spark.meta.com/blog/meta-spark-announcement/); [TechCrunch](https://techcrunch.com/2024/08/27/creators-are-angered-by-metas-spark-ar-shutdown-saying-theyll-be-out-of-work-with-little-notice)
- **DeepAR:** acquired by **Zalando in April 2025**, together with its ShopAR 3D platform, to build "Europe's largest digital twin catalogue" and AR try-on products. Terms were undisclosed. — [FashionUnited](https://fashionunited.uk/news/business/zalando-acquires-3d-technology-specialist-deepar/2025040880985); [Retail Gazette](https://www.retailgazette.co.uk/blog/2025/04/zalando-acquires-deepar)
- **Banuba:** advertises real-time face and body segmentation (hair, full body, skin, background) for AR. Vendor source only; no clothing-specific 2026 release was found. — [Banuba app listing](https://apps.apple.com/us/app/-/id1435804709); [Banuba blog tag](https://banuba.com/blog/tag/virtual-try-on)
- **Limits of real-time 3D garments in engines:** Unreal's ML Cloth Simulation "cannot predict dynamic motion like swinging or draping" and is "best suited for tight-fitting clothing, not loose garments" (see Q6). — [Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/machine-learning-cloth-simulation-overview)
- **HCI evidence for public mirrors** ("Beyond the Mirror", arXiv 24 Aug 2026; a real-time 3D avatar try-on system with markerless motion capture):
  - Study 1 (N=20): fatigue is driven mainly by visuomotor latency. An optimized low-latency gesture interface matched touchscreens on usability.
  - Study 2 (N=25): photorealistic MetaHuman avatars plus mid-air gestures produced the highest social awkwardness. Low-fidelity avatars act as a "psychological mask".
  - Source: [arXiv 2608.23345](https://arxiv.org/abs/2608.23345)

### Inferences
- **For a store mirror,** 3D AR (body mesh plus a pre-made garment asset) gives the lowest latency and reliable occlusion. Its costs are per-SKU 3D digitization and weak physics for loose garments.
- **Generative live try-on** (Q3) removes the 3D-asset step but adds latency, cost and hallucination risk.
- **Market signal:** vendors are converging on hybrids. DRESSX describes a mirror supporting both AR try-on and AI-generated outfits ([DRESSX](https://dressx.com/news/how-dressx-mirror-is-transforming-virtual-try-on-in-physical-retail), vendor source), and LOOOK.AI adds Decart generative try-on on top of an AR mirror platform.

### Gaps
- No independent latency or fps benchmarks were found for the Snap, Banuba or DeepAR clothing features.
- DeepAR's post-acquisition SDK availability to third parties is unconfirmed. FirstCapital said DeepAR "will remain an independent company" ([FirstCapital](https://www.firstcapital.co.uk/smarter-thinking/press-releases/firstcapital-advises-on-the-sale-of-deepar-to-zalando/)), but current licensing terms were not checked.

---

## Q5. Generative AI virtual fitting rooms and AI smart mirrors: what is commercially available vs research-only?

### Takeaway
Commercially available today:
- (1) Still-image generative try-on at very large scale (Taobao's Tstars-Tryon; Google Shopping try-on).
- (2) Photo-to-short-video try-on in consumer apps (Google Doppl, June 2025). Doppl is offline and non-interactive, and its future status is unclear.
- (3) Cloud live generative try-on APIs (Decart Lucy VTON), now inside at least one smart-mirror product (LOOOK.AI, Mar 2026).

Research-only: high-fidelity *streaming* video try-on on local hardware (LiveVVT), and interactive or camera-controllable video try-on.

### Cited Findings
- **Google Doppl** (Google Labs, launched 26 Jun 2025) [IMAGE → short OFFLINE-VIDEO]. The user uploads a full-body photo, picks an outfit, gets an image, then taps "animate" for a short video. Tops, bottoms and dresses only; US only; monthly generation limits. — [Google blog](https://blog.google/technology/google-labs/doppl/); [TechCrunch](https://techcrunch.com/2025/06/26/google-launches-doppl-a-new-app-that-lets-you-visualize-how-an-outfit-might-look-on-you)
  - A search result showed a Google Labs help page titled "Download items in Doppl before app shuts down". The page did not render its content when fetched, so **any shutdown or its date is unconfirmed**. — [Google support (title only)](https://support.google.com/labs/answer/16537062?hl=en)
- **Taobao Tstars-Tryon 1.0** [IMAGE, production]: "near real-time", "millions of users with tens of millions of requests". — [arXiv 2604.19748](https://arxiv.org/abs/2604.19748)
- **Decart Lucy VTON** [LIVE, cloud API]: details in Q3. — [Decart docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on)
- **LOOOK.AI smart mirror with Decart SDK** (Mar 2026) [LIVE, product]: details in Q3. — [Auganix](https://www.auganix.org/?p=18241)
- **Smart-mirror economics (vendor blog, unverified):** Shopify says an advanced AI-powered smart mirror can cost "up to $25,000 per unit". Its "reduced returns by more than 40%" figure comes from one app vendor's data and is unverified. — [Shopify blog](https://www.shopify.com/uk/blog/virtual-fitting-rooms)
- **Vidu S2-Editing** [LIVE, has an online demo] includes clothing replacement in stream editing (Q3). — [arXiv 2609.11638](https://arxiv.org/abs/2609.11638)

### Inferences
- **Generative fitting rooms split into two product types:**
  - (i) "Studio-quality still or short clip" (seconds to minutes; best fidelity).
  - (ii) "Live mirror" (cloud streaming; lower resolution and fidelity; latency of hundreds of ms or more).
- **A plausible mirror design** uses both: a live feed for engagement, plus a high-quality capture or clip for the purchase decision. This follows the keyframe-then-video research pattern.

### Gaps
- No independent, store-level deployment counts or conversion and return data were found for generative smart mirrors.
- No hardware disclosure was found for LOOOK.AI.

---

## Q6. Real-time cloth simulation (GPU physics and neural cloth): is it feasible on a consumer GPU in real time with body tracking?

### Takeaway
Yes, for a single garment on a tracked body:
- **Classic GPU solvers:** a WebGPU mass-spring solver holds 60 fps up to 640K nodes.
- **Neural garment models:** 2026 papers report ~1 ms per frame on a consumer GPU (HyperBones) or microseconds per frame on CPU (PhySkin, quasi-static).

Hard cases remain:
- loose and multi-layer garments, and robust collisions (ContourCraft and PhysDrape target these);
- generalizing to new garments without per-garment training (most fast methods are garment-specific);
- matching a *real* garment's material, which requires digitized pattern and material data.

### Cited Findings
- **HOOD** (Grigorev et al., arXiv 14 Dec 2022, CVPR 2023). A GNN with hierarchical message passing and unsupervised training enables "real-time prediction of realistic clothing dynamics". It handles loose, free-flowing clothing and changes in topology and material at inference. fps is not in the abstract. — [arXiv 2212.07242](https://arxiv.org/abs/2212.07242)
- **SNUG** (Santesteban, Otaduy, Casas, arXiv 5 Apr 2022, CVPR 2022 oral). Self-supervised, physics-loss training of dynamic garments with "two orders of magnitude speed up in training time". — [arXiv 2204.02219](https://arxiv.org/abs/2204.02219)
- **ContourCraft** (Grigorev et al., arXiv 15 May 2024, SIGGRAPH 2024). A learned intersection-contour loss lets the model recover from intersections in neural multi-garment, multi-layer simulation. — [arXiv 2405.09522](https://arxiv.org/abs/2405.09522)
- **PhysDrape** (arXiv 8 Feb 2026). Hybrid neural-physical draping (physics-informed GNN, StVK force solver, differentiable collision projection) with "negligible interpenetration ... in real-time". — [arXiv 2602.08020](https://arxiv.org/abs/2602.08020)
- **PhySkin** (arXiv 27 Mar 2026). Reduced-space quasi-static neural garment driven by bone handles. "Runs in microseconds per frame using single-threaded CPU inference". — [arXiv 2603.27013](https://arxiv.org/abs/2603.27013)
- **UNIC** (arXiv 26 Mar 2026). Instance-specific neural deformation field for real-time clothed character animation. It generalizes to new motions, not new garments. — [arXiv 2603.25580](https://arxiv.org/abs/2603.25580); [project](https://igl-hkust.github.io/UNIC/)
- **HyperBones** (arXiv 19 May 2026). Virtual-bone coarse dynamics plus a UV-space wrinkle MLP with hypernetwork shape conditioning. ">30x speedup compared to state-of-the-art autoregressive neural simulators, achieving interactive inference at ~1 ms per frame on a consumer GPU." — [arXiv 2605.20460](https://arxiv.org/abs/2605.20460); [project](http://sarcastitva.me/publications/hyperbones)
- **Pose-based Neural Clothing for Animated Characters** (arXiv 13 Nov 2026, SCA 2026). VAE-based, single-garment, quasi-static, real-time. — [arXiv 2611.18253](https://arxiv.org/abs/2611.18253)
- **Real-Time Cloth Simulation Using WebGPU** (arXiv 15 Jul 2025). Mass-spring model that maintains "60 frames per second (fps) even with up to 640K nodes". It also handles real-time collisions between 4K–100K-node cloth and a 100K-triangle surface. — [arXiv 2507.11794](https://arxiv.org/abs/2507.11794)
- **Unreal Engine ML Cloth Simulation:**
  - How it works: per frame, an MLP predicts low-frequency deformation from skeletal pose, and nearest-neighbor lookup adds high-frequency detail.
  - Training data: ~5,000 random poses plus 50–100 nearest-neighbor poses, generated by the Chaos Cloth Generator or Houdini Vellum.
  - Limitation: quasi-static; "best suited for tight-fitting clothing, not loose garments".
  - Source: [Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/machine-learning-cloth-simulation-overview)

### Inferences
- **Recommended mirror stack:** body tracking, then a 3D body mesh, then a neural or GPU cloth model per garment, then rendering. This runs comfortably in real time on one consumer GPU.
- **The bottleneck is content, not compute:** each SKU needs a simulation-ready 3D garment (pattern, material) and often per-garment training. That is the same per-SKU cost as AR try-on.
- **The physics output can feed generative models:** 3DV-TON and TryOnCrafter show 3D garment or avatar proxies used as guidance for diffusion video. This is a research route to "physics-plausible plus photoreal".

### Gaps
- No verified per-frame cost numbers were found for NVIDIA PhysX/Flex cloth, Unreal Chaos Cloth physics, or Unity cloth on specific GPUs.
- HOOD's measured fps was not extracted (only the "real-time" claim in its abstract).

---

## Q7. Building blocks: pose estimation, human parsing and segmentation (MediaPipe, RTMPose/RTMW, Sapiens, DensePose, SAM 2/3): speeds

### Takeaway
Real-time body perception is solved at the speeds a mirror needs:
- **2D pose:** RTMPose runs at hundreds of fps on a mid-range GPU; BlazePose (MediaPipe) runs at over 30 fps on phones.
- **Segmentation and tracking:** SAM 2 runs at ~40–91 FPS on an A100 depending on model size; EdgeTAM at 16 FPS on an iPhone 15 Pro Max.
- **High-accuracy human foundation models** (Sapiens, 0.3–2B parameters, 1K resolution) are heavy, and their speeds were not published in the abstract.

### Cited Findings
- **BlazePose** (Google, arXiv 17 Jun 2020): 33 keypoints, "over 30 frames per second on a Pixel 2". — [arXiv 2006.10204](https://arxiv.org/abs/2006.10204)
- **MediaPipe Pose Landmarker:** "33 body landmark locations". An optional per-pose foreground segmentation mask (`outputSegmentationMasks`, default false). The docs page lists no latency numbers. — [Google AI Edge docs](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)
- **RTMPose** (arXiv 13 Mar 2023):
  - RTMPose-m: 75.8% AP on COCO at "90+ FPS on an Intel i7-11700 CPU and 430+ FPS on an NVIDIA GTX 1660 Ti GPU".
  - RTMPose-l: 67.0% AP on COCO-WholeBody at 130+ FPS.
  - RTMPose-s: 72.2% AP at "70+ FPS on a Snapdragon 865".
  - Source: [arXiv 2303.07399](https://arxiv.org/abs/2303.07399)
- **RTMW** (arXiv 11 Jul 2024): whole-body 2D/3D. RTMW-l reaches 70.2 mAP on COCO-WholeBody, described as the "first open-source model to exceed 70 mAP". fps is not in the abstract. — [arXiv 2407.08634](https://arxiv.org/abs/2407.08634)
- **Sapiens** (Meta, arXiv 22 Aug 2024, ECCV 2024 oral): 0.3–2B parameters, "natively support 1K high-resolution inference". Covers pose, body-part segmentation, depth and normals; pretrained on 300M+ human images. Speed is not stated. — [arXiv 2408.12569](https://arxiv.org/abs/2408.12569); [project](https://about.meta.com/realitylabs/codecavatars/sapiens)
- **DensePose** (arXiv 1 Feb 2018): dense image-to-body-surface correspondence; the authors claim "highly accurate results in real time" (2018-era hardware). — [arXiv 1802.00434](https://arxiv.org/abs/1802.00434)
- **SAM 2 / 2.1** (Meta, arXiv 1 Aug 2024):
  - Streaming-memory video segmentation, "6x faster than SAM" on images.
  - SAM 2.1 FPS on an A100 (torch 2.5.1, CUDA 12.4): tiny 91.2, small 84.8, base+ 64.1, large 39.5.
  - Sources: [arXiv 2408.00714](https://arxiv.org/abs/2408.00714); [GitHub README](https://github.com/facebookresearch/sam2)
- **EdgeTAM** (Meta, arXiv 13 Jan 2025): on-device SAM 2 variant at "16 FPS on iPhone 15 Pro Max", 87.7 J&F on DAVIS 2017. — [arXiv 2501.07256](https://arxiv.org/abs/2501.07256)
- **SAM 3** (Meta, arXiv 20 Nov 2025): promptable concept segmentation and tracking (text or exemplar prompts, e.g., "red jacket"). Open source. Speed is not in the abstract. — [arXiv 2511.16719](https://arxiv.org/abs/2511.16719)

### Inferences
- **Perception budget:** pose (RTMPose or MediaPipe) plus person and garment segmentation (SAM 2 tiny or small, or EdgeTAM) fits within a few ms to ~25 ms per frame on one GPU. Generative try-on is therefore the latency bottleneck, not perception.
- **Mask-free trend:** 2026 video try-on papers increasingly drop parsing and pose at inference (UniVVT, FlowVVTON, OmniTryOn), so these blocks may only be needed for AR overlays and UX logic.

### Gaps
- No verified runtime was found for Sapiens, RTMW or SAM 3. The MediaPipe docs page did not list latency for the lite, full or heavy models.

---

## Q8. Sizing and fit (brief): does visual try-on validate real fit?

### Takeaway
No. Generative and AR try-on show *appearance*: the garment is warped or hallucinated onto the body. They do not measure whether a size fits. Fit needs separate body-measurement and size-recommendation technology (e.g., 3DLOOK). That technology also relies mostly on vendor-reported accuracy.

### Cited Findings
- **Generative try-on is prompt-driven:** Decart's default try-on prompt is "Substitute the current top with the outfit from the reference image, matching its color, material, and fit". Fit is a generated attribute, not a measured one. — [fal Lucy 2.1 VTON llms.txt](https://fal.ai/models/decart/lucy2-vton/realtime/llms.txt)
- **2D transfer limits:** Snap Garment Transfer does not support loose-fitting garments and needs a frontal pose. — [Lens Studio docs](https://docs.lensstudio.com/develop/capabilities/ar/try-on/garment-transfer)
- **3DLOOK:** two clothed smartphone photos produce a 3D body model with 80+ measurements. Vendor internal validation reports roughly 96–97% accuracy against expert manual measurements. Guided capture takes under 45 s (vendor). Patents claim sub-1 cm accuracy. No independent study was found. — [3DLOOK accuracy article](https://3dlook.ai/?p=44386)

### Inferences
- **What a mirror should claim:** present visual try-on as "style preview" only. Pair it with a measurement-based size recommendation (body scan plus garment spec data) if it makes any fit claim.

### Gaps
- No independent, peer-reviewed accuracy benchmark was found for commercial photo-based body measurement.
- No evidence was found on whether visual try-on reduces size-related returns in physical stores.
