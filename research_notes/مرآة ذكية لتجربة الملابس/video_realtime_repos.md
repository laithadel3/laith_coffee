# Open-source VIDEO virtual try-on and REAL-TIME video generation projects for a live smart-mirror try-on

Verification date: 2026-12-01. I checked each repo by shallow-cloning it from github.com: last-commit date, file list, LICENSE text, README, and configs. I checked Hugging Face (HF) model cards through the HF API (`license` field, `lastModified`). I read arXiv abstracts and full HTML text. No model was run (no GPU here). Every speed number below is a **published** number unless marked **[ESTIMATE]** or **[COMMUNITY, unverified]**.

Notes on terms used below:
- "Last commit" means the date of the latest commit on the default branch, as seen in the clone on 2026-12-01.
- "Stars/updatedAt" values from GitHub search are only metadata. `updatedAt` also changes on star activity, so it is not a code-update date.
- Real-time budgets per frame: 30 fps = 33.3 ms/frame, 24 fps = 41.7 ms, 16 fps = 62.5 ms. Wan-family models natively output 16 fps.

---

## Q1. Verified record for each VIDEO try-on project (link, update date, license for code and weights, code/weights availability, hardware, speed, quality, causal or offline)

### Takeaway
Of the dedicated video try-on projects, only MagicTryOn (Wan2.1-based, with 14B, 1.3B and "Turbo" 4-step variants), ViViD and SwiftTry ship both code and weights. BooM-VVT ships inference code and LoRA weights. CatV2TON ships weights only: its GitHub repo was cut down to a project page on 2026-11-12. Every video try-on weight with an explicit license is **non-commercial** (CC BY-NC-SA / NC / NC-ND). All of them are **offline clip generators** (bidirectional, need the whole clip plus pre-computed masks/DensePose). The only causal, streaming try-on paper is LiveVVT (Aug 2026), and its code has not been released.

### Cited Findings

#### MagicTryOn (vivo) — Wan2.1-based, the most complete open video try-on
- Repo: https://github.com/vivoCameraResearch/Magic-TryOn. Last commit 2026-04-30 ("Update README.md"). Top-level dirs: `inference`, `magictryon_turbo`, `turbo_inference`, `configs` — [GitHub](https://github.com/vivoCameraResearch/Magic-TryOn)
- Backbone: "adopts Wan2.1 diffusion Transformer as the backbone… Wan2.1-I2V-14B as the base model". Code modified from VideoX-Fun — [README](https://github.com/vivoCameraResearch/Magic-TryOn)
- Release timeline: code and 14B weights 2025-06-09, MagicTryOn-1.3B on 2025-12-26, MagicTryOn-Turbo on 2026-04-19 — [README](https://github.com/vivoCameraResearch/Magic-TryOn)
- License: README says "All the materials, including code, checkpoints, and demo, are made available under the Creative Commons BY-NC-SA 4.0". The repo LICENSE.txt points to CC BY-NC-SA 4.0. The README also shows an Apache-2.0 badge link, which conflicts with the license text. The text governs: **non-commercial** — [README](https://github.com/vivoCameraResearch/Magic-TryOn)
- HF weights:
  - [LuckyLiGY/MagicTryOn](https://huggingface.co/LuckyLiGY/MagicTryOn): cc-by-nc-sa-4.0, last modified 2025-08-08
  - [LuckyLiGY/MagicTryOn-1.3B](https://huggingface.co/LuckyLiGY/MagicTryOn-1.3B): cc-by-nc-4.0, 2025-12-26
  - [LuckyLiGY/MagicTryOn-Turbo](https://huggingface.co/LuckyLiGY/MagicTryOn-Turbo): cc-by-nc-sa-4.0, 2026-04-19
- Base model license: Wan2.1-I2V-14B-480P is apache-2.0 — [HF](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P)
- Speed, from paper Table 1, measured "on a single NVIDIA H20 when generating a 64-frame video at a resolution of 624 × 832" — [arXiv 2505.21325v3](https://arxiv.org/abs/2505.21325):

  | Method | GPU memory | Time for 64 frames |
  |---|---|---|
  | MagicTryOn (14B) | 51.51 GB | 345.271 s |
  | MagicTryOn-Turbo | 21.32 GB | 6.69 s |
  | CatV2TON | 27.66 GB | 209.127 s |
  | ViViD | 62.59 GB | 204.183 s |
  | MagicTryOn-Hunyuan (Hunyuan-DiT base) | 20.02 GB | 205.106 s |
  | Wan2.1-I2V | 56.55 GB | 359.634 s |

- Turbo: "we adopt distribution-matching distillation to compress the sampling trajectory to four steps, enabling real-time inference". The paper describes "a causal few-step student generator" — [arXiv](https://arxiv.org/abs/2505.21325). However, the released Turbo entry point is `turbo_inference/bidirectional_inference_vivid.py` with config `wan_bidirectional_dmd_from_scratch.yaml`, i.e. the released script is **bidirectional clip inference** — [GitHub](https://github.com/vivoCameraResearch/Magic-TryOn)
- Quality (ViViD dataset, paired), from paper Table 1 — [arXiv](https://arxiv.org/abs/2505.21325):

  | Method | VFID_I^p | SSIM | LPIPS |
  |---|---|---|---|
  | MagicTryOn | 8.4030 | 0.9011 | 0.0602 |
  | MagicTryOn-Turbo | 9.4082 | 0.8745 | 0.0624 |
  | CatV2TON | 13.5962 | 0.8727 | 0.0639 |
  | ViViD | 17.2924 | 0.8029 | 0.1221 |

- Inputs required for custom video ("Customize TryOn"): Qwen2.5-VL-7B garment caption, AniLines garment line map, SCHP/OpenPose agnostic mask, agnostic video, and detectron2 DensePose — [README](https://github.com/vivoCameraResearch/Magic-TryOn)
- Training: 8× NVIDIA H20 (96 GB) — [arXiv](https://arxiv.org/abs/2505.21325)
- Demo videos: project page https://vivocameraresearch.github.io/magictryon/ (linked from the README; I did not load it separately).
- [COMMUNITY, unverified] A 0-star MIT repo runs MagicTryOn-Turbo (described as "Wan2.1-I2V 1.3B DMD distilled, 4-step") behind a webcam on an AMD MI300X at 624×832 bf16:
  - 49 frames in 33–35 s, or 23.9 s with condition caching; 81 frames in 56–58 s.
  - Condition chain on CPU: parsing ~2 min plus DensePose ~4 min per person.
  - Between anchor clips it shows DIS optical-flow propagation and MediaPipe protection masks to keep the display live.
  - [YuniqueUnic/live-vton-demo](https://github.com/YuniqueUnic/live-vton-demo), last commit 2026-09-24.

#### CatV2TON (Zheng-Chong) — DiT image+video try-on
- Paper: CVPR 2025 Workshop — [arXiv 2501.11325](https://arxiv.org/abs/2501.11325)
- GitHub: https://github.com/Zheng-Chong/CatV2TON-Page now holds **only README.md**. The full history is two commits, both on 2026-11-12: "Retain paper project page only" and "Use neutral project page description". Code is no longer in this repo — [GitHub](https://github.com/Zheng-Chong/CatV2TON-Page)
- Weights: [zhengchong/CatV2TON](https://huggingface.co/zhengchong/CatV2TON), **cc-by-nc-nd-4.0**, last modified 2025-08-16 — still downloadable, but non-commercial and no-derivatives.
- Training on 4 A100s — [arXiv](https://arxiv.org/abs/2501.11325)
- Speed per a third party: 209.127 s for 64 frames at 624×832 on an H20, 27.66 GB — [MagicTryOn paper](https://arxiv.org/abs/2505.21325)

#### ViViD (Alibaba) — SD1.5 + AnimateDiff-style video try-on
- Repo: https://github.com/alibaba-yuanjing-aigclab/ViViD. Last commit 2024-06-21. **Stale / unmaintained.** Code is Apache-2.0 (LICENSE file) — [GitHub](https://github.com/alibaba-yuanjing-aigclab/ViViD)
- Weights: [HF alibaba-yuanjing-aigclab/ViViD](https://huggingface.co/alibaba-yuanjing-aigclab/ViViD). The model card declares no license; last modified 2024-06-17.
- Dependencies: lambdalabs/sd-image-variations-diffusers, SD-VAE-ft-mse, AnimateDiff `mm_sd_v15_v2` — [README](https://github.com/alibaba-yuanjing-aigclab/ViViD)
- Inputs: agnostic video, agnostic mask, cloth, cloth mask, densepose video — [README](https://github.com/alibaba-yuanjing-aigclab/ViViD)
- Speed, two measurements that disagree because setups differ:
  - 204.183 s for 64 frames at 624×832 on an H20, 62.59 GB — [MagicTryOn paper](https://arxiv.org/abs/2505.21325)
  - 1.409 FPS on an A100 in SwiftTry's re-evaluation — [SwiftTry arXiv](https://arxiv.org/abs/2412.10178)

#### SwiftTry (VinAI, AAAI 2025) — the fastest *released* non-distilled video try-on
- Repo: https://github.com/VinAIResearch/SwiftTry. Last commit 2025-06-09. Code is **BSD-3-Clause** (LICENSE.txt and README) — [GitHub](https://github.com/VinAIResearch/SwiftTry)
- Weights: [HF NMHung/SwiftTry](https://huggingface.co/NMHung/SwiftTry). No license declared on the card; last modified 2025-05-25.
- Base model: `base_model_path: stable-diffusion-inpainting` plus ControlNet openpose (SD1.5), per the repo configs. A commented-out README line says the "model is derived from SD-Turbo and therefore must comply with SD-Turbo's original license", which conflicts with the configs. **Weights license is unresolved** — [GitHub](https://github.com/VinAIResearch/SwiftTry)
- Speed: **2.270 FPS** with ShiftCaching (1.177 FPS without), "measured using the A100 GPU". The video configs use 384×512 — [arXiv 2412.10178](https://arxiv.org/abs/2412.10178); configs in [GitHub](https://github.com/VinAIResearch/SwiftTry)
- Quality on VVT: LPIPS 0.066, SSIM 0.887, VFID_I3D 3.589 — [arXiv](https://arxiv.org/abs/2412.10178)
- Demo page: https://swift-try.github.io/ (linked from README).

#### DreamVVT (ByteDance Virtu-Lab) — **no code**
- Repo: https://github.com/Virtu-Lab/DreamVVT contains only README.md and figs. Last commit 2025-08-06 ("update arxiv"). No code, weights, or license file — [GitHub](https://github.com/Virtu-Lab/DreamVVT)
- Method: two-stage DiT. Stage 1 produces keyframe try-on images; stage 2 runs a "pretrained video generation model enhanced with LoRA adapters". Trained "on 8 NVIDIA H20(96G) GPUs for about 10 days" — [arXiv 2508.02807](https://arxiv.org/abs/2508.02807)
- Inference speed: not published in what I extracted → **unconfirmed**.

#### Tunnel Try-on — **no code**
- Only a project-page repo exists: https://github.com/mengtingchen/tunnel-try-on-page (index.html, static; last commit 2024-06-23; website under CC BY-SA 4.0). No code or weights found — [GitHub](https://github.com/mengtingchen/tunnel-try-on-page); paper [arXiv 2404.17571](https://arxiv.org/abs/2404.17571)

#### VITON-DiT — **no code**
- Only a project-page repo exists: https://github.com/ZhengJun-AI/viton-dit-page (last commit 2024-12-13). No code or weights — [GitHub](https://github.com/ZhengJun-AI/viton-dit-page); paper [arXiv 2405.18326](https://arxiv.org/abs/2405.18326)

#### BooM-VVT (ACM MM 2026) — newest Wan2.2-based open video try-on
- Repo: https://github.com/YeyingLab/BooM-VVT. Last commit 2026-09-16. Inference code released 2026-09-13; training code "later". The repo has no LICENSE file; the README badge says CC BY-NC-SA 4.0 — [GitHub](https://github.com/YeyingLab/BooM-VVT)
- Weights: [zwpro/boomvvt](https://huggingface.co/zwpro/boomvvt) LoRAs, cc-by-nc-sa-4.0, last modified 2026-11-27.
- Pipeline: DWPose, then SAM3 (`facebook/sam3`, gated), then Qwen-Image-Edit-2511 + Lightning 8-step LoRA + try-on LoRA on keyframes, then **Wan2.2-Animate-14B** with appearance and localization LoRAs. It is **mask-free** (no user masks) — [README](https://github.com/YeyingLab/BooM-VVT)
- Wan2.2-Animate-14B is apache-2.0 — [HF](https://huggingface.co/Wan-AI/Wan2.2-Animate-14B)
- Speed: not found → **unconfirmed**. It is a 14B multi-stage offline pipeline.

#### Eevee (Alibaba AMAP, CVPR 2026) — high-resolution close-up video try-on dataset and benchmark
- Repo: https://github.com/AMAP-ML/Eevee (train/test/models dirs, requirements; last commit 2026-09-04; **no LICENSE file** at root) — [GitHub](https://github.com/AMAP-ML/Eevee)
- Dataset: HF JianhaoZeng/Eevee. Paper: [arXiv 2511.18957](https://arxiv.org/abs/2511.18957). It proposes the VGID metric and benchmarks recent models. It is a dataset/benchmark contribution, not a speed contribution.

#### LiveVVT (Aug 2026) — the only *causal streaming* video try-on found; code NOT released
- Method: "rolling streaming diffusion framework that preserves bounded bidirectional modeling within causal recurrent generation". It uses a temporal memory plus a persistent garment appearance memory, and distillation stages (bidirectional VVT → teacher-trajectory regression → DMD-based "Collaborative Matching Distillation") — [arXiv 2608.26714](https://arxiv.org/abs/2608.26714)
- Backbones: student initialized from Wan2.1-Fun-V1.1-1.3B-Control; teacher from Wan2.1-Fun-V1.1-14B-Control. Trained on 8× A100 80 GB. Resolution 512×384 — [arXiv](https://arxiv.org/abs/2608.26714)
- Speed: "produces its first chunk in 1.56 seconds and subsequently sustains 22.39 FPS". Per-update latency is about 0.5 s; peak memory is nearly constant with length. It reports 26.35× lower latency and 11.37× higher throughput vs MagicTryOn-1.3B — [arXiv](https://arxiv.org/abs/2608.26714). The GPU used for the inference timing was **not identified** in the text I extracted.
- Code: https://github.com/caoyushe/LiveVVT has only README and LICENSE (Apache-2.0). The README says "The code is under preparation and will be released soon"; last commit 2026-08-05. **No code or weights** — [GitHub](https://github.com/caoyushe/LiveVVT)

#### Other 2025–2026 video try-on papers found (lightly verified)
- RealVVT: [arXiv 2501.08682](https://arxiv.org/abs/2501.08682). Repo [FOURSEVEN-L/RealVVT](https://github.com/FOURSEVEN-L/RealVVT) is MIT, has inference and training code, last commit 2025-03-31. Weights and speed **unconfirmed**.
- iTryOn (interactive VVT, video-DiT-based): [arXiv 2605.21431](https://arxiv.org/abs/2605.21431). Only a 0-star page repo, ZhengJun-AI/itryon-page, found → code **unconfirmed**.
- TexTailor (high-resolution VVT on a pretrained video DiT): [arXiv 2609.39335](https://arxiv.org/abs/2609.39335). No official code found (a repo named TexTailor on GitHub is a different paper).
- TripVVT (ECCV 2026 dataset + coarse-mask DiT baseline): repo [ShaoDingBao/TripVVT](https://github.com/ShaoDingBao/TripVVT) contains a project page and results only.
- HunyuanVideo-based try-on: no standalone open project found. MagicTryOn's paper reports a "MagicTryOn-Hunyuan (using Hunyuan-DiT as the base model)" variant (20.02 GB, 205.106 s per 64 frames), but no separate release was found — [arXiv](https://arxiv.org/abs/2505.21325)

### Inferences
- For a commercial smart mirror, none of the dedicated video try-on weights can be used as-is:
  - MagicTryOn, CatV2TON and BooM-VVT are explicitly non-commercial.
  - ViViD and SwiftTry have permissive *code* licenses, but their weights declare no license and sit on SD1.5-family bases (CreativeML OpenRAIL-M terms — not verified in this pass).
- All released video try-on models need per-frame human parsing, pose and DensePose that are pre-computed offline. This alone rules out frame-by-frame live use without replacing the condition chain with real-time estimators.

### Gaps
- Whether CatV2TON code is still published anywhere (e.g., inside Zheng-Chong/CatVTON) — not checked.
- MagicTryOn-Turbo: the paper says "causal student" but the released script is bidirectional. Whether a causal streaming Turbo checkpoint exists is unresolved.
- LiveVVT inference GPU model; inference speed for DreamVVT and BooM-VVT; license of ViViD and SwiftTry weights.

---

## Q2. Verified record for each REAL-TIME streaming video diffusion framework, plus real-time try-on demos and commercial APIs

### Takeaway
The causal, frame-or-chunk streaming frameworks built on Wan2.1/2.2 — Self-Forcing, CausVid, LongLive, StreamDiffusionV2, Krea Realtime, MotionStream — are open and genuinely streaming (KV-cached autoregressive). Of these, Self-Forcing and StreamDiffusionV2 ship **Apache-2.0 code AND Apache-2.0 weights** on Apache-2.0 Wan bases. LongLive 2.0 weights are under the NVIDIA Open Model License, which allows commercial use. Licensing conflicts:
- CausVid is NC.
- StreamV2V is a research-only license.
- Krea's GitHub license (CC BY-NC-SA) conflicts with its HF card (Apache-2.0).
- LongLive 1.0's code is Apache-2.0, but its HF 1.3B weights card still says CC BY-NC-SA.

MotionStream and Self-Forcing++ have no released code. Decart's `tryon-examples` is MIT example code only: the try-on itself is a closed cloud model (`lucy-vton`).

### Cited Findings

#### StreamDiffusion (image diffusion, per-frame img2img)
- Repo: https://github.com/cumulo-autumn/StreamDiffusion. Apache-2.0. Last commit **2024-12-04** (about 2 years stale) — [GitHub](https://github.com/cumulo-autumn/StreamDiffusion)
- README benchmark ("GPU: RTX 4090, CPU: Core i9-13900K, OS: Ubuntu 22.04.3 LTS") — [README](https://github.com/cumulo-autumn/StreamDiffusion):
  - SD-turbo, 1 denoising step: **106.16 fps txt2img, 93.897 fps img2img**
  - LCM-LoRA + KohakuV2, 4 steps: 38.023 / 37.133 fps
- Paper: "image-to-image generation achieve up-to 91.07fps on one RTX4090" — [arXiv 2312.12491](https://arxiv.org/abs/2312.12491). The 512×512 resolution comes from the README examples (`resize((512, 512))`).
- Ships a webcam/screen-capture real-time img2img demo (`demo/realtime-img2img`) — [README](https://github.com/cumulo-autumn/StreamDiffusion)
- Base-model licenses:
  - SD-Turbo and SDXL-Turbo now ship the **Stability AI Community License (Last Updated July 5, 2024)**. It allows "research, non-commercial, and limited commercial uses" and requires an enterprise license above "USD $1,000,000 in annual revenue" — [sd-turbo LICENSE](https://huggingface.co/stabilityai/sd-turbo/blob/main/LICENSE.md); [sdxl-turbo](https://huggingface.co/stabilityai/sdxl-turbo) (HF tag `sai-nc-community`).
  - FLUX.1-dev is `flux-1-dev-non-commercial-license` — [HF](https://huggingface.co/black-forest-labs/FLUX.1-dev)
- Not temporally consistent: it is per-frame image diffusion with no video model.

#### StreamV2V (UT Austin / Meta)
- Repo: https://github.com/Jeff-LiangF/streamv2v. Last commit 2025-12-29. **UT Austin Research License**: "academic, research, experimental and personal use (but specifically excluding Commercial Use)" — [GitHub LICENSE](https://github.com/Jeff-LiangF/streamv2v)
- Speed: "20 FPS on one A100 GPU" at 512×512; README says "real-time… on one RTX 4090"; camera demo in `demo_w_camera` — [arXiv 2405.15757](https://arxiv.org/abs/2405.15757); [README](https://github.com/Jeff-LiangF/streamv2v)

#### StreamDiffusionV2 (MLSys 2026 Best Paper) — training-free streaming *video-to-video* system on Wan2.1
- Repo: https://github.com/chenfengxu714/StreamDiffusionV2. Apache-2.0. Last commit 2026-09-14. Actively maintained:
  - PyPI package (2026-03-27)
  - TAEHV tiny-VAE option (2026-03-27)
  - ring-buffer KV cache (2026-03-06)
  - Blackwell support (2026-05-17)
  - [README](https://github.com/chenfengxu714/StreamDiffusionV2)
- Weights: [jerryfeng/StreamDiffusionV2](https://huggingface.co/jerryfeng/StreamDiffusionV2), apache-2.0, last modified 2026-05-17. Base: Wan2.1-T2V-1.3B / 14B, both apache-2.0 — [HF 1.3B](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B), [HF 14B](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B)
- Published numbers — [arXiv 2511.07399](https://arxiv.org/abs/2511.07399); [project page](https://streamdiffusionv2.github.io/):
  - Without TensorRT or quantization: "renders the first frame within 0.5s and attains 58.28 FPS with a 14B-parameter model and 64.52 FPS with a 1.3B-parameter model on four H100 GPUs". With more denoising steps it "sustains 31.62 FPS (14B) and 61.57 FPS (1.3B)".
  - TTFF of 0.47 s at 16 FPS and 0.37 s at 30 FPS. "At 30 FPS, CausVid and Wan2.1-1.3B exhibit 18× and 280× higher TTFF".
  - 1.3B, 1-step: 42.26 FPS at 480P and 61.57 FPS at 512×512 (H100 platform). 14B: 39.24 FPS at 480P and 58.28 FPS at 512×512 across 4 GPUs.
  - RTX 4090 (PCIe) throughput appears only in a figure (Fig. 7), with no numbers in the text.
  - Supports 1–4 denoising steps.
- Input: camera or video, conditioned by a text prompt (V2V). It is causal/streaming.

#### Self-Forcing (CVPR/NeurIPS-era, Adobe + UT Austin) — base of Krea, MotionStream, LongLive and others
- Repo: https://github.com/guandeh17/Self-Forcing. Apache-2.0. Last commit 2025-09-11 — [GitHub](https://github.com/guandeh17/Self-Forcing)
- Weights: [gdhe17/Self-Forcing](https://huggingface.co/gdhe17/Self-Forcing), apache-2.0, last modified 2025-09-23. Base Wan2.1-T2V-1.3B is apache-2.0.
- Requirements: "Nvidia GPU with at least 24 GB memory (RTX 4090, A100, and H100 are tested)" and "64 GB RAM" — [README](https://github.com/guandeh17/Self-Forcing)
- Speed:
  - Paper Table 1 (832×480, 1.3B): **chunk-wise 17.0 FPS, 0.69 s latency; frame-wise 8.9 FPS, 0.45 s latency**; Wan2.1-1.3B itself 0.78 FPS, 103 s. "Real-time video generation at 17 FPS with sub-second latency on a single H100 GPU" — [arXiv 2506.08009](https://arxiv.org/abs/2506.08009)
  - Project page: "initial latency of ~0.8 seconds… ~16 FPS on a single H100 GPU and ~10 FPS on a single 4090 with some optimizations" — [self-forcing.github.io](https://self-forcing.github.io/)
- Speed-ups in the README: torch.compile, TAEHV-VAE, FP8 (the last two "may sacrifice quality") — [README](https://github.com/guandeh17/Self-Forcing)
- Training: "600 iterations… under 2 hours using 64 H100 GPUs", or about 16 h on 8 H100 with gradient accumulation — [README](https://github.com/guandeh17/Self-Forcing)
- Quality: VBench Total 84.31 (chunk-wise) — [arXiv](https://arxiv.org/abs/2506.08009)

#### CausVid (CVPR 2025, MIT/Adobe)
- Repo: https://github.com/tianweiy/CausVid. Code license **CC BY-NC-SA 4.0** (LICENSE.md). Last commit 2025-08-06 — [GitHub](https://github.com/tianweiy/CausVid)
- Weights: [tianweiy/CausVid](https://huggingface.co/tianweiy/CausVid), **cc-by-nc-4.0**.
- Speed: "initial latency of only 1.3 seconds… approximately 9.4 FPS" (original paper model; "inference times are measured on a H100 GPU") — [arXiv 2412.07772](https://arxiv.org/abs/2412.07772). The open-source Wan2.1-1.3B reimplementation is listed at 17.0 FPS / 0.69 s in Self-Forcing's Table 1 — [arXiv 2506.08009](https://arxiv.org/abs/2506.08009)
- Supports zero-shot streaming video-to-video — [README](https://github.com/tianweiy/CausVid)

#### LongLive family (NVIDIA)
- Repo: https://github.com/NVlabs/LongLive. Apache-2.0 root license. Last commit **2026-11-26**; very active. Contains LongLive1.0, LongLive2.0, LongLive-Plug, Agentic-LongLive and Long-WAM — [GitHub](https://github.com/NVlabs/LongLive)
- LongLive 1.0: "20.7 FPS generation speed on a single H100 GPU, and 24.8 FPS with FP8 quantization". "The license has been changed from CC-BY-NC-SA 4.0 to Apache 2.0" on 2025-11-01 — [LongLive1.0 README](https://github.com/NVlabs/LongLive/tree/main/LongLive1.0); [arXiv 2509.22622](https://arxiv.org/abs/2509.22622)
  - The HF card [Efficient-Large-Model/LongLive-1.3B](https://huggingface.co/Efficient-Large-Model/LongLive-1.3B) still says **cc-by-nc-sa-4.0** → conflict.
- LongLive 2.0 (Wan2.2-TI2V-5B, NVFP4) — [LongLive2.0 README](https://github.com/NVlabs/LongLive/tree/main/LongLive2.0); [arXiv 2605.18739](https://arxiv.org/abs/2605.18739):
  - LongLive-2.0-5B: 24.8 FPS
  - NVFP4 4-step: 29.7 FPS
  - NVFP4 2-step: **45.7 FPS**
  - Measured "on one GB200 (180 GB)", and FPS "excludes VAE decoding". FP8 path requires compute capability ≥8.9.
- LongLive-2.0 weights: `nvidia-open-model-license` — [HF](https://huggingface.co/Efficient-Large-Model/LongLive-2.0-5B). That license states "Models are commercially usable", requires a NOTICE attribution, and terminates if guardrails are circumvented — [NVIDIA OML](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/)
- **LongLive-Plug (Sept 2026)** distills few-step and CFG LoRAs once per backbone and transfers them to downstream models. It explicitly lists **MagicTryOn (Wan2.1-14B)**: "Merge our Few-Step LoRA at weight 1.0 and CFG LoRA at weight 0.5… then run 4-step, CFG-free inference". It "reduces denoising steps by 5–12.5×". Apache-2.0 — [LongLive-Plug README](https://github.com/NVlabs/LongLive/tree/main/LongLive-Plug); [arXiv 2609.38154](https://arxiv.org/abs/2609.38154)

#### Krea Realtime 14B
- Repo: https://github.com/krea-ai/realtime-video. Last commit 2025-11-13. LICENSE.md and README badge: **CC BY-NC-SA 4.0** — [GitHub](https://github.com/krea-ai/realtime-video)
- Weights: the HF card [krea/krea-realtime-video](https://huggingface.co/krea/krea-realtime-video) declares **apache-2.0** (last modified 2026-09-08) → **conflict** between code and weights licenses.
- Distilled from Wan2.1-T2V-14B with Self-Forcing, starting from lightx2v's StepDistill-CfgDistill checkpoint. Both are apache-2.0 — [README](https://github.com/krea-ai/realtime-video); [lightx2v HF](https://huggingface.co/lightx2v/Wan2.1-T2V-14B-StepDistill-CfgDistill)
- Speed: "**11 fps** text-to-video generation on NVIDIA B200 with 4 inference steps"; "GPU: NVIDIA GPU with 40GB+ VRAM recommended"; H100 and RTX 5xxx supported; ~30 GB of checkpoints; "first frames in 1 second" — [README](https://github.com/krea-ai/realtime-video); [Krea blog](https://www.krea.ai/blog/krea-realtime-14b)
- The HF card includes V2V and streaming-V2V examples — [HF](https://huggingface.co/krea/krea-realtime-video)

#### MotionStream (Adobe/SNU, ICLR 2026) — **code not released**
- README: "The code is currently under the company's internal review… the release may or may not occur". Last commit 2026-03-01 — [GitHub](https://github.com/alex4727/MotionStream)
- Speed: "17 FPS at 480P and 10 FPS at 720P… on a single H100", and up to 29.5 FPS / 0.39 s latency (Wan2.1) or 23.9 FPS / 0.49 s (Wan2.2) with a tiny VAE — [arXiv 2511.01266](https://arxiv.org/abs/2511.01266)

#### Self-Forcing++ — **code not released**
- README says "Our code will be released soon". Last commit 2025-10-12. Generates videos up to 4 min 15 s — [GitHub](https://github.com/justincui03/Self-Forcing-Plus-Plus); [arXiv 2510.02283](https://arxiv.org/abs/2510.02283)

#### Decart `tryon-examples` — verified: MIT example apps for a CLOSED cloud model
- Repo: https://github.com/DecartAI/tryon-examples. MIT License (Copyright 2026 Decart AI). Last commit 2026-10-06 — [GitHub](https://github.com/DecartAI/tryon-examples)
- Contents: 8 Next.js examples — e-commerce, standalone, person-detection, full-featured, **digital-mirror** ("In-store kiosk / smart mirror… display + phone controller via QR code, portrait cropping"), outfit-builder, mobile-fitting-room (MediaPipe Pose gestures), mobile — [README](https://github.com/DecartAI/tryon-examples)
- How it works: the browser streams the webcam over WebRTC to Decart's `lucy-vton-latest`, then sends a garment image plus prompt with `setImage()`. It requires a `DECART_API_KEY` → **external API, no self-host** — [README](https://github.com/DecartAI/tryon-examples)
- The digital-mirror example crops 1280×720 to 720×1280 portrait using a canvas at 20 fps — [digital-mirror README](https://github.com/DecartAI/tryon-examples/tree/main/examples/digital-mirror)
- Some examples call OpenAI `gpt-4o-mini` / `gpt-4o` for prompt generation (from the code).
- Model docs: `lucy-vton-latest` resolves to `lucy-vton-3.6`; 720p. The docs give no numeric fps or latency — [Decart docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on)
- Pricing: **$0.02/sec ($1.20/min)** standard and $0.04/sec in fast mode; enterprise pricing on request; no on-prem option mentioned — [Decart pricing](https://docs.platform.decart.ai/getting-started/pricing)
- Decart's only open weights found are [decart-ai/Lucy-Edit-Dev](https://huggingface.co/decart-ai/Lucy-Edit-Dev), under `lucy-edit-dev-model-non-commercial-license` (a video editing model, not try-on).

#### Real-time open try-on demos (webcam)
- **RTV (Real-Time per-garment Virtual Try-On, Univ. Tokyo)**:
  - Repo https://github.com/ZaiqiangWu/RTV, last commit 2026-01-27. "Custom Apache License 2.0 – Non-Commercial Use Only".
  - Runs from a webcam with "a GPU equivalent to an RTX 3060 or higher". Requires "training a dedicated network for each garment". It "overlay[s] the synthesized garment on the top of human body without removing the original garment".
  - Weights on HF wuzaiqiang/rtv_ckpts; YouTube demos linked.
  - [GitHub](https://github.com/ZaiqiangWu/RTV)
  - The paper reports "approximately 10 frames per second on a standard PC"; per-garment models trained on an RTX 4090 — [arXiv 2506.12348](https://arxiv.org/abs/2506.12348)
- **DM-VTON (ISMAR 2023)**: image try-on, "40 frames per second on a single Nvidia Tesla T4 GPU… 37 MB of memory". CC BY-NC-SA 4.0. Last commit 2024-04-20 — [GitHub](https://github.com/KiseKloset/DM-VTON)
- **LiveMirror (arXiv, 2026-11-23)**: live-camera diffusion try-on mirror on "one 16 GB consumer GPU", using **asynchronous keyframe try-on** (CatVTON + LCM-LoRA, 6 steps, 384×512) plus DIS optical-flow warping of the latest keyframe.
  - "On an RTX 4080 the mirror displays at 25 FPS at 720p while a keyframe arrives every 370–490 ms".
  - Code: not found → **unconfirmed**.
  - [arXiv 2611.30461](https://arxiv.org/abs/2611.30461)
- Classic overlay / AR projects found by GitHub search. None has "many stars"; star counts are from search metadata on 2026-12-01:
  - anthonyheckmann/KinectDressingRoom: 157★, C#/Unity, needs a Kinect sensor.
  - monkog/3D-Virtual-Fitting-Room: 108★, C#.
  - akash0x53/virtual-dressing-room: 68★, Python, Apache-2.0.
  - likhithasree2/FitMe360-VirtualTryOn-using-CVZone: 13★, OpenCV + MediaPipe, BSD-3.
  - Sources: https://github.com/anthonyheckmann/KinectDressingRoom, https://github.com/monkog/3D-Virtual-Fitting-Room, https://github.com/akash0x53/virtual-dressing-room, https://github.com/likhithasree2/FitMe360-VirtualTryOn-using-CVZone
- tryonlabs/opentryon (579★, CC BY-NC 4.0, last commit 2026-11-30) is mainly a wrapper toolkit around cloud APIs (Veo, Kling, Wan, etc.), not a real-time model — [GitHub](https://github.com/tryonlabs/opentryon)

### Inferences
- Truly causal/streaming (KV cache, chunk-by-chunk): Self-Forcing, CausVid, LongLive 1.0/2.0, StreamDiffusionV2, Krea Realtime, MotionStream (unreleased), LiveVVT (unreleased).
- Per-frame but not a video model: StreamDiffusion, StreamV2V (feature bank), DM-VTON.
- Offline clip generators: every released video try-on model.
- Cleanest commercial licensing for a self-hosted base: StreamDiffusionV2 (Apache-2.0 code + weights) and Self-Forcing (Apache-2.0 code + weights), both on Apache-2.0 Wan2.1. LongLive-2.0 under the NVIDIA OML is another option. Krea and LongLive-1.3B have code-vs-weights license conflicts that need legal review.
- **[ESTIMATE]** Decart cost for a mirror streaming continuously: $0.02 × 3600 = **$72/hour** in standard mode and $144/hour in fast mode. The `person-detection` and `digital-mirror` examples connect only when someone is present or a phone is active, which reduces billable time.

### Gaps
- Decart `lucy-vton` fps, latency and output resolution in real-time mode (only "720p" pricing is published), and any on-prem option.
- StreamDiffusionV2 single-RTX-4090 FPS: shown only in a figure.
- LongLive-1.0 output resolution not confirmed in the text I extracted. It is presumably 832×480 like Wan2.1-1.3B → unconfirmed.

---

## Q3. Which video try-on project is the fastest, and how far is it from real-time (vs 33 ms/frame at 30 fps)?

### Takeaway
Among **released** video try-on models, MagicTryOn-Turbo is the fastest by a wide margin: 64 frames at 624×832 in 6.69 s on one H20, about 105 ms/frame or 9.6 fps-equivalent. That is roughly 3× slower than the 30 fps budget in throughput. It is still an offline clip model with multi-second latency and heavy pre-processing. The fastest *published* method is LiveVVT: 22.39 FPS sustained at 512×384 with a 1.56 s first chunk, i.e. 44.7 ms/frame, about 1.3× from 30 fps and faster than Wan's native 16 fps. But its code and weights are unreleased.

### Cited Findings
- MagicTryOn-Turbo: 6.69 s for 64 frames at 624×832 on a single H20, 21.32 GB — [arXiv 2505.21325](https://arxiv.org/abs/2505.21325)
- MagicTryOn 14B: 345.271 s / 64 frames, 51.51 GB; CatV2TON: 209.127 s, 27.66 GB; ViViD: 204.183 s, 62.59 GB (same H20 setup) — [arXiv 2505.21325](https://arxiv.org/abs/2505.21325)
- SwiftTry: 2.270 FPS on an A100 at 384×512 — [arXiv 2412.10178](https://arxiv.org/abs/2412.10178); configs in [GitHub](https://github.com/VinAIResearch/SwiftTry)
- LiveVVT: first chunk 1.56 s, then 22.39 FPS at 512×384, about 0.5 s per-update latency; code "will be released soon" — [arXiv 2608.26714](https://arxiv.org/abs/2608.26714); [GitHub](https://github.com/caoyushe/LiveVVT)
- [COMMUNITY, unverified] MagicTryOn-Turbo on an MI300X: 49 frames in 33–35 s (23.9 s cached) at 624×832. Pre-processing takes about 6 min on CPU per person (parsing plus DensePose) — [live-vton-demo](https://github.com/YuniqueUnic/live-vton-demo)
- Image-based real-time alternatives:
  - DM-VTON: 40 fps on a T4 (image try-on, per frame) — [GitHub](https://github.com/KiseKloset/DM-VTON)
  - RTV: about 10 fps on a standard PC, but needs per-garment training — [arXiv 2506.12348](https://arxiv.org/abs/2506.12348)
  - LiveMirror: 25 FPS display at 720p on an RTX 4080 via flow-warped keyframes refreshed every 370–490 ms — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461)

### Inferences
**[ESTIMATE]** ms/frame and gap to 33.3 ms (30 fps), derived from the published numbers above:

| Model | Published speed | ms per frame | Gap to 30 fps |
|---|---|---|---|
| MagicTryOn-Turbo | 6.69 s / 64 frames | ≈105 | ≈3.1× too slow (throughput) |
| SwiftTry | 2.27 FPS | ≈440 | ≈13× |
| ViViD | 204.183 s / 64 frames | ≈3,190 | ≈96× |
| CatV2TON | 209.127 s / 64 frames | ≈3,270 | ≈98× |
| MagicTryOn 14B | 345.271 s / 64 frames | ≈5,395 | ≈162× |
| LiveVVT (unreleased) | 22.39 FPS | ≈44.7 | ≈1.34× (real-time at ≤22 fps) |

- Throughput is not the same as latency. MagicTryOn-Turbo's latency for a live mirror is at least the capture time of the whole clip, plus about 6.7 s of generation, plus the condition chain (masks, DensePose). It is therefore not live-mirror capable without an asynchronous-keyframe-plus-flow-warp scheme, which the community demo and LiveMirror both use.
- These hardware numbers are not comparable across rows: H20, A100, MI300X, RTX 4080 and an unknown GPU for LiveVVT.

### Gaps
- No independent benchmark compares all models on the same GPU and resolution.
- LiveVVT inference GPU is unknown.
- No published per-frame latency breakdown for MagicTryOn-Turbo that includes pre-processing.

---

## Q4. Published fps and latency for the real-time video generation frameworks (exact conditions)

### Takeaway
The verified headline numbers:

| Framework | Speed | Latency | Hardware | Resolution / steps |
|---|---|---|---|---|
| StreamDiffusion (SD-Turbo img2img) | 93.897 fps (README); paper "up to 91.07fps" | — | RTX 4090 + i9-13900K | 512px, 1 step |
| StreamDiffusionV2 | 64.52 FPS (1.3B), 58.28 FPS (14B) | TTFF < 0.5 s | 4× H100 | — |
| Self-Forcing | 17 FPS | 0.69 s | 1× H100 | 832×480 |
| Self-Forcing | ~10 FPS | — | RTX 4090 (with optimizations) | 832×480 |
| LongLive 1.0 | 20.7 FPS (24.8 FPS with FP8) | — | 1× H100 | — |
| LongLive 2.0-5B NVFP4 | 45.7 FPS (VAE excluded) | — | GB200 | 2-step |
| Krea Realtime 14B | 11 fps | ~1 s to first frames | B200 | 4 steps |
| MotionStream | 17 FPS (480P) / 29.5 FPS (tiny VAE) | — | H100 | — |
| CausVid | 9.4 FPS | 1.3 s | H100 | original model |

### Cited Findings
- StreamDiffusion — [README](https://github.com/cumulo-autumn/StreamDiffusion); [arXiv 2312.12491](https://arxiv.org/abs/2312.12491):
  - RTX 4090 / i9-13900K / Ubuntu 22.04.3: SD-turbo, 1 step, 106.16 fps txt2img and 93.897 fps img2img.
  - LCM-LoRA + KohakuV2, 4 steps: 38.023 / 37.133 fps.
  - Paper: "up-to 91.07fps on one RTX4090" for img2img.
- StreamV2V: 20 FPS on one A100 at 512×512 — [arXiv 2405.15757](https://arxiv.org/abs/2405.15757)
- StreamDiffusionV2 — [arXiv 2511.07399](https://arxiv.org/abs/2511.07399):
  - Headline: 58.28 FPS (14B) and 64.52 FPS (1.3B) on 4× H100, first frame within 0.5 s, no TensorRT or quantization.
  - With more steps: 31.62 FPS (14B) and 61.57 FPS (1.3B).
  - TTFF 0.47 s at 16 FPS and 0.37 s at 30 FPS.
  - 1.3B, 1-step, H100: 42.26 FPS at 480P and 61.57 FPS at 512×512.
- Self-Forcing:
  - Paper: 832×480, 1.3B; chunk-wise 17.0 FPS / 0.69 s; frame-wise 8.9 FPS / 0.45 s — [arXiv 2506.08009](https://arxiv.org/abs/2506.08009)
  - Project page: ~0.8 s initial latency, ~16 FPS on H100, ~10 FPS on a 4090 "with some optimizations" — [project page](https://self-forcing.github.io/)
- CausVid: 9.4 FPS, 1.3 s initial latency, H100 — [arXiv 2412.07772](https://arxiv.org/abs/2412.07772)
- LongLive 1.0: 20.7 FPS on a single H100; 24.8 FPS with FP8; up to 240 s videos on one H100 — [arXiv 2509.22622](https://arxiv.org/abs/2509.22622); [README](https://github.com/NVlabs/LongLive/tree/main/LongLive1.0)
- LongLive 2.0 on one GB200 (180 GB), VAE decoding excluded: 24.8 / 29.7 / 45.7 FPS (BF16 / NVFP4 4-step / NVFP4 2-step). VBench 85.06 / 84.51 / 83.14 — [README](https://github.com/NVlabs/LongLive/tree/main/LongLive2.0)
- Krea Realtime 14B: 11 fps T2V on a B200 with 4 steps; 40 GB+ VRAM recommended; first frames in about 1 s — [README](https://github.com/krea-ai/realtime-video); [blog](https://www.krea.ai/blog/krea-realtime-14b)
- MotionStream on H100 — [arXiv 2511.01266](https://arxiv.org/abs/2511.01266):
  - 17 FPS at 480P and 10 FPS at 720P.
  - Tiny VAE: Wan2.1 at 29.5 FPS / 0.39 s; Wan2.2 at 23.9 FPS / 0.49 s.

### Inferences
- The numbers are not directly comparable:
  - StreamDiffusion fps is per-image at 512px with 1 step on an image model.
  - The Wan-based numbers are for 480p video.
  - LongLive 2.0's 45.7 FPS excludes VAE decoding.
  - StreamDiffusionV2's 58–64 FPS needs **4× H100**.
- For a single-GPU mirror at 480p, about 16–20 FPS on an H100 (Self-Forcing, LongLive 1.0) or about 10 FPS on an RTX 4090 (Self-Forcing) are the realistic published reference points. These are text-to-video numbers; a try-on conditioning branch would add cost.

### Gaps
- Single-GPU RTX 4090 or 5090 numbers for StreamDiffusionV2, LongLive and Krea are not published in text.
- Krea H100 fps is not published.
- The user brief's "~90 fps" for StreamDiffusion is confirmed as 93.897 fps (README) or 91.07 fps (paper abstract); the two sources differ slightly.

---

## Q5. Can any of them condition on a garment image out of the box? If not, what is needed?

### Takeaway
No open real-time streaming framework accepts a garment reference image out of the box:
- StreamDiffusion/V2, StreamV2V, Self-Forcing, CausVid, LongLive, Krea and MotionStream are text-prompt (plus V2V or trajectory) conditioned.
- Garment-image-conditioned and real-time exist only as Decart's closed `lucy-vton` cloud API and the unreleased LiveVVT paper.
- The open approximations are: MagicTryOn-Turbo (offline, 4-step, NC); LongLive-Plug LoRAs applied to MagicTryOn-14B (4-step, still bidirectional); or image try-on keyframes plus optical-flow warping (LiveMirror pattern).

A self-hosted streaming try-on would require training a garment-conditioned teacher and then causal few-step distillation, as LiveVVT did on Wan2.1-Fun-1.3B/14B-Control.

### Cited Findings
- Decart: `setImage(garmentBlob, {prompt})` on the live WebRTC stream to `lucy-vton-latest`. The repo is examples only, with an API key required — [GitHub](https://github.com/DecartAI/tryon-examples); [docs](https://docs.platform.decart.ai/models/realtime/virtual-try-on)
- LiveVVT recipe — [arXiv 2608.26714](https://arxiv.org/abs/2608.26714):
  - "VAE-encoded try-on conditions are concatenated channel-wise with noisy video latents, while the garment latent is prepended temporally". CLIP visual features are also used.
  - Stage I: bidirectional VVT learning. Stage II: causal adaptation via teacher-trajectory regression. Stage III: DMD-coupled "Collaborative Matching Distillation".
  - "Persistent garment KV caching" gives 22.39 vs 19.73 FPS.
  - Trained on 8× A100 80 GB.
- MagicTryOn paper: DMD to 4 steps for Turbo — [arXiv 2505.21325](https://arxiv.org/abs/2505.21325). MagicTryOn's repo also contains `wan_causal_ode.yaml` and `magictryon_turbo/train_ode.py` / `train_distillation.py`, a CausVid-style ODE-init plus DMD toolchain — [GitHub](https://github.com/vivoCameraResearch/Magic-TryOn)
- LongLive-Plug: few-step and CFG LoRAs for Wan2.1-14B "can transfer to compatible models such as MagicTryOn"; 4-step, CFG-free inference — [README](https://github.com/NVlabs/LongLive/tree/main/LongLive-Plug)
- Distillation training costs:
  - Self-Forcing: 64 H100 for under 2 h, or about 16 h on 8 H100 — [README](https://github.com/guandeh17/Self-Forcing)
  - CausVid: about 2 days on 64 H100 — [arXiv 2412.07772](https://arxiv.org/abs/2412.07772)
  - LongLive: 32 H100 GPU-days — [arXiv 2509.22622](https://arxiv.org/abs/2509.22622)
- Zero-shot V2V exists (StreamDiffusionV2 V2V; CausVid "streaming video-to-video translation… in a zero-shot manner"; Krea V2V). These change appearance from a *text* prompt, which cannot reproduce a specific SKU's print or logo — [arXiv 2511.07399](https://arxiv.org/abs/2511.07399); [arXiv 2412.07772](https://arxiv.org/abs/2412.07772); [HF Krea](https://huggingface.co/krea/krea-realtime-video)
- Pre-processing every frame needs human parsing, pose and DensePose (MagicTryOn, ViViD). LiveMirror moved parser post-processing to the GPU, cutting the mask stage "from 240 to 70 ms" — [arXiv 2611.30461](https://arxiv.org/abs/2611.30461). BooM-VVT is mask-free but uses SAM3 plus a 14B model — [GitHub](https://github.com/YeyingLab/BooM-VVT)

### Inferences
**[ESTIMATE / engineering reasoning]** Three practical paths for a smart mirror, in order of readiness:

1. **Cloud now:** Decart `lucy-vton` gives garment-image-conditioned real-time output at 720p. It costs $0.02/s, has an MIT "digital-mirror" example, and is closed, with no published fps.
2. **Self-hosted hybrid now:** image try-on keyframes plus optical-flow warp and cross-fade, the LiveMirror / live-vton-demo pattern. The display runs at camera rate, about 25 fps on an RTX 4080; the garment refreshes every 0.4–0.5 s (LiveMirror) or about every 24–35 s with MagicTryOn-Turbo clips. Licensing depends on the image try-on model: CatVTON-based means NC terms (not verified here); FASHN VTON 1.5 is cited as Apache-2.0 by third parties and was not verified here.
3. **Research build:** take an Apache-2.0 streaming backbone (Self-Forcing or StreamDiffusionV2 on Wan2.1-1.3B, or LongLive 2.0 under the NVIDIA OML). Add a garment-latent conditioning branch and agnostic/pose channels, train a bidirectional try-on teacher on try-on data (VITON-HD, DressCode and ViViD are research datasets, so commercial training data is needed), then do causal ODE init plus DMD / Self-Forcing distillation, with garment KV caching and TAEHV. The expected outcome is roughly LiveVVT-class 15–22 fps at about 512×384–480p on an H100-class GPU, and less on a 4090. This needs multi-GPU training: 8× A100 80 GB in LiveVVT, 8–64 H100 for Self-Forcing.
   - Licensing trap: MagicTryOn weights (NC) cannot serve as a commercial teacher. Using LongLive-Plug on MagicTryOn inherits MagicTryOn's NC license.

### Gaps
- Whether LiveVVT weights will be released, and under what license (the repo LICENSE file is Apache-2.0, but there is no code yet).
- Whether Decart offers on-prem or edge deployment.
- Real measured end-to-end latency, including condition extraction, for any open video try-on on a single consumer GPU.
- No verified open garment-conditioned adapter for Self-Forcing, StreamDiffusionV2 or Krea was found.
