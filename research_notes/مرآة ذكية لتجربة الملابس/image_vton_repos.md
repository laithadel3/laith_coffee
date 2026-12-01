# Open-source IMAGE-based Virtual Try-On (VTON) projects: verified audit (verification date 2026-12-01)

Method notes, which apply to every section:
- The GitHub REST API (`gh api`, api.github.com) and raw.githubusercontent.com were blocked for this session. Repo facts therefore come from (a) the GitHub HTML pages fetched directly (WebFetch on github.com), (b) the Hugging Face Hub API (`https://huggingface.co/api/models/...`, `/api/spaces/...`, `/api/papers/...`) and raw HF model cards, (c) the third-party ecosyste.ms GitHub index (`repos.ecosyste.ms` for `pushed_at`/license/language/stars, `commits.ecosyste.ms` for the latest default-branch commits), and (d) arXiv abstracts and HTML full text.
- "pushed_at" (ecosyste.ms) is the last push to any branch. "Last commit" is the newest default-branch commit that commits.ecosyste.ms returned. Where commits.ecosyste.ms was still "pending", only pushed_at is given.
- No GPU was available, so nothing was run. Every speed, VRAM or metric number below is copied from a README, model card or paper. Different papers re-measure baselines with different GPUs, step counts and evaluation protocols, so numbers from different sources are **not directly comparable** (conflicts are flagged).
- HF Space status (RUNNING / RUNTIME_ERROR / etc.) was read from the HF Spaces API on 2026-12-01.

## Q1. Verified per-project records (links, dates, maintenance, language, licenses, availability, hardware, speed, quality, demos)

### Takeaway
Of the 9 named projects plus about 12 newer ones, almost all academic VTON models with code and weights (CatVTON, IDM-VTON, OOTDiffusion, StableVITON, FitDiT, FastFit, Mobile-VTON) are CC BY-NC-SA or carry a custom non-commercial license. The FLUX-based ones (OmniTry, JCo-MVTON, Any2AnyTryon, CatVTON-FLUX) sit on the non-commercial FLUX.1-dev or FLUX.1-Fill-dev. OutfitAnyone and Voost publish no code or weights. Two notable 2026 changes: **the official CatVTON GitHub repo has been turned into a README-only "CatVTON-Page"** (the code is still in the HF Space), and **FASHN VTON v1.5 (Jan 2026) is the first Apache-2.0 open-weight VTON**. Its pipeline, however, calls a human parser that carries NVIDIA's non-commercial SegFormer license.

### Cited Findings

#### Summary table (details and sources in the per-project entries below)

| Project | Official link | Last code activity | Code license | Weights license | Base model | Weights public? | Published VRAM / speed | HF Space (2026-12-01) |
|---|---|---|---|---|---|---|---|---|
| CatVTON | github.com/Zheng-Chong/CatVTON (now renamed **CatVTON-Page**, README only) | repo pushed 2026-11-12 (page only) | CC BY-NC-SA 4.0 (card) | CC BY-NC-SA 4.0 | SD1.5-inpainting | Yes (HF) | <8 GB @1024×768; 9.25 s A100 / 2.10 s H100 | zhengchong/CatVTON: RUNTIME_ERROR |
| IDM-VTON | github.com/yisol/IDM-VTON | last commit 2025-03-07 | CC BY-NC-SA 4.0 | CC BY-NC-SA 4.0 | SDXL-inpainting | Yes | ~19 GB; 17.32 s A100 / 2.76 s H100 | RUNNING |
| FASHN VTON v1.5 | github.com/fashn-AI/fashn-vton-1.5 | pushed 2026-02-01 | Apache-2.0 | Apache-2.0 | own 972M MMDiT (from scratch) | Yes | ~8 GB; ~5 s H100 | RUNNING |
| OOTDiffusion | github.com/levihsu/OOTDiffusion | last commit 2024-05-13 | CC BY-NC-SA 4.0 (HF) | CC BY-NC-SA 4.0 | SD1.5 | Yes | ~9–10 GB; 36.23 s A100 / 1.93 s H100 | RUNNING |
| Leffa | github.com/franciszzj/Leffa | last commit 2025-09-12 | MIT | MIT | SD1.5(-inpainting) | Yes | ~8 GB; 6 s A100 / 3.32 s H100 | RUNNING |
| Any2AnyTryon | github.com/logn-2024/Any2anyTryon | pushed 2025-05-30 | none stated | none stated | FLUX.1-dev (non-commercial) | Yes (LoRAs) | 35 GB; 12.19 s H100 | jamesliu1217/Any2anyTryon_exp: PAUSED |
| StableVITON | github.com/rlawjdghek/StableVITON | last commit 2025-10-12 (README) | CC BY-NC-SA 4.0 | CC BY-NC-SA 4.0 (repo statement) | SD1.x / Paint-by-Example | Yes (SharePoint, HF) | 7.9–14 GB; 36.10 s A100 @1024×768 | CONFIG_ERROR |
| OutfitAnyone | github.com/HumanAIGC/OutfitAnyone | pushed 2024-07-26 | none | **not released** | n/a | **No** | n/a | RUNNING (thin client to private API) |
| OpenTryOn | github.com/tryonlabs/opentryon | last commit 2026-11-22 | CC BY-NC 4.0 | n/a (toolkit) | wraps APIs + Leffa/CatVTON | n/a | n/a | none found |
| TryOffDiff (try-OFF) | github.com/rizavelioglu/tryoffdiff | last commit 2025-11-12 | SSPL | SSPL | SD v1.4 | Yes | unconfirmed | RUNNING |
| OmniTry | github.com/Kunbyte-AI/OmniTry | pushed 2025-08-29 | Apache-2.0 | Apache-2.0 tag (LoRA) | FLUX.1-Fill-dev (non-commercial) | Yes | ≥28 GB | CONFIG_ERROR |
| Voost | github.com/nxnai/Voost | pushed 2026-05-15 | CC BY-NC-SA 4.0 | **not released** | unconfirmed | **No** | unconfirmed | NXN-Labs/Voost: not accessible via API |
| JCo-MVTON | github.com/damo-cv/JCo-MVTON | pushed 2025-08-19 | Apache-2.0 | Apache-2.0 tag | FLUX.1-dev (non-commercial) | Yes | unconfirmed | none |
| FitDiT | github.com/BoyuanJiang/FitDiT | last commit 2025-02-08 | non-commercial (HF CC BY-NC-SA 4.0, gated) | CC BY-NC-SA 4.0 | SD3 (customized) | Yes (gated) | ~16–19.5 GB; 4.57 s / 2.00 s H100 | RUNNING |
| FastFit | github.com/Zheng-Chong/FastFit | pushed 2025-08-29 | FastFit Non-Commercial License | same | SD1.5-inpainting | Yes | 6.9 GB; **1.16 s H100** | none (own site) |
| CatVTON-FLUX (community) | github.com/nftblackmagic/catvton-flux | pushed 2025-01-23 | MIT | CC BY-NC 2.0 / FLUX.1-Fill + VITON-HD terms | FLUX.1-Fill-dev | Yes | ≥40 GB | RUNTIME_ERROR |
| Mobile-VTON (CVPR 2026) | github.com/tmllab/2026_CVPR_Mobile-VTON | pushed 2026-03-27 | CC BY-NC-SA 4.0 | CC BY-NC-SA 4.0 | unconfirmed (415M params) | Yes (HF) | on-device; no latency published | none |
| FLUX.2-klein-4B try-on LoRA | huggingface.co/xocialize/tryon-FLUX.2-klein-4B-lora | 2026-07-15 | n/a | Apache-2.0 | FLUX.2 [klein] 4B (Apache-2.0) | Yes | base ~13 GB | none |
| Qwen-Image-Edit try-on LoRA | huggingface.co/FoxBaze/Try_On_Qwen_Edit_Lora_Alpha | 2025-11-17 | n/a | Apache-2.0 | Qwen-Image-Edit 20B (Apache-2.0) | Yes | unconfirmed (20B base) | none |

#### 1. CatVTON (ICLR 2025; Zheng Chong et al.)
- Paper: arXiv 2407.15886 — [arXiv](https://arxiv.org/abs/2407.15886)
- **The original GitHub URL github.com/Zheng-Chong/CatVTON returned HTTP 404 on 2026-12-01** — [GitHub URL](https://github.com/Zheng-Chong/CatVTON). The ecosyste.ms index shows the repo renamed to `Zheng-Chong/CatVTON-Page` (previous_names `zheng-chong/catvton`), default branch `project-page`, size 0, no license or language, 1,915 stars, pushed 2026-11-12 — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/Zheng-Chong/CatVTON-Page)
- The CatVTON-Page repo now holds only `README.md` (2 commits on `project-page`). Its text: "This repository is the official project page for our paper, providing a brief project overview and a link to the publication." There is no app.py, inference.py or model/ — [GitHub](https://github.com/Zheng-Chong/CatVTON-Page)
- The code is still published in the HF Space (app.py, densepose/…) — [HF Space API](https://huggingface.co/api/spaces/zhengchong/CatVTON). Community mirrors exist on gitee (e.g. gitee.com/Azreal_zhou/CatVTON; seen in search results, not fetched).
- Weights: HF `zhengchong/CatVTON`, license tag cc-by-nc-sa-4.0, lastModified 2025-01-01. The files include `mix-48k-1024`, `vitonhd-16k-512` and `dresscode-16k-512` attention weights, **`flux-lora/pytorch_lora_weights.safetensors` (an official CatVTON-FLUX LoRA)**, and DensePose and SCHP checkpoints — [HF API](https://huggingface.co/api/models/zhengchong/CatVTON). The mask-free variant `zhengchong/CatVTON-MaskFree` (lastModified 2025-08-16) also says CC BY-NC-SA 4.0 in its card — [HF](https://huggingface.co/zhengchong/CatVTON-MaskFree)
- License text: "All the materials, including code, checkpoints, and demo, are made available under the Creative Commons BY-NC-SA 4.0 license" — [HF card](https://huggingface.co/zhengchong/CatVTON)
- Base and dependencies: "We adopt Stable Diffusion v1.5 inpainting as the base model. We use SCHP and DensePose to automatically generate masks" — [HF card](https://huggingface.co/zhengchong/CatVTON)
- Size and VRAM: 899.06M total params, 49.57M trainable, "< 8G VRAM for 1024X768 resolution" (bf16) — [HF card](https://huggingface.co/zhengchong/CatVTON)
- Speed (own paper, Table 2, single A100, batch 1): 2.58 s @512×384 and 9.25 s @1024×768, using 3,276 / 5,940 MB — [arXiv HTML](https://arxiv.org/html/2407.15886v2). FastFit paper (H100, 20 steps, 1024×768): 2.10 s and 5,500 MB — [arXiv HTML](https://arxiv.org/html/2508.20586). FitDiT paper: 7.87 s and 8,384 M (GPU not stated) — [arXiv HTML](https://arxiv.org/html/2411.10499)
- Quality (own paper): VITON-HD paired SSIM 0.8704, FID 5.425, KID 0.411, LPIPS 0.0565; unpaired FID 9.015, KID 1.091. DressCode paired SSIM 0.8922, FID 3.992, KID 0.818, LPIPS 0.0455; unpaired FID 6.137, KID 1.403 — [arXiv HTML](https://arxiv.org/html/2407.15886v2)
- Deployment: Gradio app (auto-downloads checkpoints) and a ComfyUI workflow released 2024-07-27 — [HF card](https://huggingface.co/zhengchong/CatVTON)
- Successors by the same author: CatV2TON (pushed 2025-02-24, no license in index) — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/Zheng-Chong/CatV2TON). FastFit (entry 15).
- Maintenance status: the code is no longer on GitHub, the HF weights were last touched 2025-01-01, and the Space is in RUNTIME_ERROR. **Effectively unmaintained.**

#### 2. IDM-VTON (committers include kaist.ac.kr and omnious.com addresses per commits.ecosyste.ms)
- GitHub: [yisol/IDM-VTON](https://github.com/yisol/IDM-VTON). Paper: [arXiv 2403.05139](https://arxiv.org/abs/2403.05139). Project page: idm-vton.github.io (linked from the README).
- Last default-branch commit 2025-03-07 ("Create LICENSE.txt"). 28 total commits, **0 commits in the past year** — [commits.ecosyste.ms](https://commits.ecosyste.ms/api/v1/hosts/GitHub/repositories/yisol%2FIDM-VTON). The index shows pushed_at 2026-10-27, Python, about 5.3k stars — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/yisol/IDM-VTON)
- License: LICENSE.txt is CC BY-NC-SA 4.0 (NonCommercial means "not primarily intended for or directed towards commercial advantage or monetary compensation") — [LICENSE.txt](https://github.com/yisol/IDM-VTON/blob/main/LICENSE.txt). The README says "The codes and checkpoints in this repository are under the CC BY-NC-SA 4.0 license" — [GitHub](https://github.com/yisol/IDM-VTON)
- Weights: HF `yisol/IDM-VTON` (lastModified 2024-04-22, base_model stable-diffusion-xl-1.0-inpainting-0.1). It ships `densepose/model_final_162be9.pkl`, `humanparsing/parsing_atr.onnx`/`parsing_lip.onnx` and **`openpose/ckpts/body_pose_model.pth`** — [HF API](https://huggingface.co/api/models/yisol/IDM-VTON). Training code is still unchecked in the TODO list — [HF card](https://huggingface.co/yisol/IDM-VTON)
- Install: `conda env create -f environment.yaml`, then `python gradio_demo/app.py` after placing the human-parsing, DensePose and OpenPose checkpoints — [GitHub](https://github.com/yisol/IDM-VTON)
- VRAM and speed, with conflicting measurements: 17.32 s and 18,916 MB @1024×768 on A100 (CatVTON paper; that paper's Table 3 lists 26.04 G) — [arXiv HTML](https://arxiv.org/html/2407.15886v2). 9.99 s and 19,504 M (FitDiT paper) — [arXiv HTML](https://arxiv.org/html/2411.10499). 2.76 s and 19,072 MB on H100 at 20 steps (FastFit paper) — [arXiv HTML](https://arxiv.org/html/2508.20586)
- Quality (Leffa paper's table): VITON-HD paired FID 5.76, KID 0.73, SSIM 0.850, LPIPS 0.063; unpaired FID 9.84, KID 1.12 — [arXiv HTML](https://arxiv.org/html/2412.08486)
- Space `yisol/IDM-VTON`: RUNNING on zero-a10g, 2,145 likes — [HF Spaces API](https://huggingface.co/api/spaces/yisol/IDM-VTON)

#### 3. FASHN VTON v1.5 (FASHN AI, open-weight release January 2026)
- GitHub: [fashn-AI/fashn-vton-1.5](https://github.com/fashn-AI/fashn-vton-1.5). License badge "Apache-2.0", 12 commits, no releases, Python, `pip install -e .` (pyproject) — [GitHub](https://github.com/fashn-AI/fashn-vton-1.5). Pushed 2026-02-01, about 310 stars — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/fashn-AI/fashn-vton-1.5)
- Weights: HF `fashn-ai/fashn-vton-1.5`, created 2026-01-18, lastModified 2026-02-01, license apache-2.0, `model.safetensors` about 2 GB — [HF API](https://huggingface.co/api/models/fashn-ai/fashn-vton-1.5)
- Architecture: MMDiT, 972M params, pixel-space (12×12 patches, no VAE), **output 576×864**, maskless ("segmentation_free=True" by default), bf16 on Ampere+. Inputs are person, garment (model photo or flat-lay), category (tops/bottoms/one-pieces) and DWPose keypoints — [HF card](https://huggingface.co/fashn-ai/fashn-vton-1.5)
- Training: "trained from scratch in pixel space". Phase 1 used 18M masked try-on pairs; phase 2 added 4M synthetic triplets. **The data sources are not disclosed** — [HF card](https://huggingface.co/fashn-ai/fashn-vton-1.5); [project page](https://fashn.ai/research/vton-1-5)
- Performance: "Inference time: ~5 seconds on NVIDIA H100", "Requires ~8GB VRAM". `num_timesteps` defaults to 30 (20 = fast, 50 = quality), guidance 1.5 — [HF card](https://huggingface.co/fashn-ai/fashn-vton-1.5)
- Quality: **no quantitative metrics published**; the project page has only qualitative comparisons with FASHN v1 — [project page](https://fashn.ai/research/vton-1-5). The paper is "coming soon" (arXiv badge "Coming Soon") — [GitHub](https://github.com/fashn-AI/fashn-vton-1.5)
- Third-party components named in the card: DWPose (Apache-2.0), YOLOX (Apache-2.0) and FASHN Human Parser — [HF card](https://huggingface.co/fashn-ai/fashn-vton-1.5)
- **Human-parser license:** "This model inherits the NVIDIA Source Code License for SegFormer" (SegFormer-B4) — [GitHub](https://github.com/fashn-AI/fashn-human-parser). HF license tag is `other: nvidia-segformer` — [HF API](https://huggingface.co/api/models/fashn-ai/fashn-human-parser). The SegFormer license §3.3 reads: "The Work and any derivative works thereof only may be used or intended for use non-commercially", and non-commercially means "for research or evaluation purposes only" — [NVlabs LICENSE](https://github.com/NVlabs/SegFormer/blob/master/LICENSE)
- **Code inspection:** `pipeline.py` calls `self.hp_model.predict(person_image_np)` and `self.hp_model.predict(garment_image_np)` on every call. `segmentation_free` only toggles `disable_masking`, so the parser runs even in maskless mode — [pipeline.py](https://github.com/fashn-AI/fashn-vton-1.5/blob/main/src/fashn_vton/pipeline.py)
- Space `fashn-ai/fashn-vton-1.5`: RUNNING on zero-a10g, license apache-2.0 — [HF Spaces API](https://huggingface.co/api/spaces/fashn-ai/fashn-vton-1.5). A community ONNX port exists: `cfcosta/fashn-vton-v1.5-onnx` (apache-2.0, 2026-02-11) — [HF API](https://huggingface.co/api/models/cfcosta/fashn-vton-v1.5-onnx)
- FASHN also sells a hosted API (docs.fashn.ai, linked from the card) — [HF card](https://huggingface.co/fashn-ai/fashn-vton-1.5)

#### 4. OOTDiffusion (Xiao-i Research; labelled AAAI 2025 on the README)
- GitHub: [levihsu/OOTDiffusion](https://github.com/levihsu/OOTDiffusion). 20 commits, 86 open issues, Python 3.10 + torch 2.0.1, "only tested ... on Linux (Ubuntu 22.04)" — [GitHub](https://github.com/levihsu/OOTDiffusion). Last commit 2024-05-13 — [commits.ecosyste.ms](https://commits.ecosyste.ms/api/v1/hosts/GitHub/repositories/levihsu%2FOOTDiffusion). About 6.6k stars, license "other" in the index — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/levihsu/OOTDiffusion)
- License: HF card and weights are cc-by-nc-sa-4.0 — [HF](https://huggingface.co/levihsu/OOTDiffusion). The text of the GitHub LICENSE file was not rendered in the fetch (unconfirmed beyond the "other" tag).
- Weights: `ootd_hd` (VITON-HD) and `ootd_dc` (DressCode) checkpoint-36000 (two UNets, `unet_garm` and `unet_vton`), plus SCHP human-parsing (.pth and ONNX) and **`openpose/ckpts/body_pose_model.pth`** — [HF API](https://huggingface.co/api/models/levihsu/OOTDiffusion)
- Speed, with conflicting measurements: 4.76 s @512×384 and 36.23 s @1024×768 on A100 (CatVTON paper) — [arXiv HTML](https://arxiv.org/html/2407.15886v2). 8.51 s and 8,962 M (FitDiT paper) — [arXiv HTML](https://arxiv.org/html/2411.10499). 1.93 s and 10,154 MB on H100 at 20 steps (FastFit paper) — [arXiv HTML](https://arxiv.org/html/2508.20586)
- Quality: VITON-HD paired SSIM 0.8187, FID 9.305, KID 4.086, LPIPS 0.0876; unpaired FID 12.408 (CatVTON paper) — [arXiv HTML](https://arxiv.org/html/2407.15886v2)
- Space `levihsu/OOTDiffusion`: RUNNING on zero-a10g, 1,135 likes — [HF Spaces API](https://huggingface.co/api/spaces/levihsu/OOTDiffusion)

#### 5. Leffa (CVPR 2025)
- GitHub: [franciszzj/Leffa](https://github.com/franciszzj/Leffa). "MIT license", 75 commits, Python 3.10 — [GitHub](https://github.com/franciszzj/Leffa). Last commit 2025-09-12 (merge of PR #48) — [commits.ecosyste.ms](https://commits.ecosyste.ms/api/v1/hosts/GitHub/repositories/franciszzj%2FLeffa). About 1.7k stars — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/franciszzj/Leffa)
- Weights: HF `franciszzj/Leffa` (license mit, lastModified 2025-09-11) with `virtual_tryon.pth` (VITON-HD), `virtual_tryon_dc.pth` (DressCode), `pose_transfer.pth`, DensePose, SCHP (LIP/ATR), humanparsing ONNX, **`openpose/body_pose_model.pth`**, and SD1.5-inpainting and SDXL-inpainting configs — [HF API](https://huggingface.co/api/models/franciszzj/Leffa)
- Speed: "Inference defaults to float16, generating an image in 6 seconds (on A100)" (09/Jan/2025) — [HF card](https://huggingface.co/franciszzj/Leffa). FastFit paper (H100, 20 steps): 3.32 s and 7,996 MB — [arXiv HTML](https://arxiv.org/html/2508.20586)
- Quality (own paper, 1024×768): VITON-HD paired FID 4.54, KID 0.05, SSIM 0.899, LPIPS 0.048; unpaired FID 8.52, KID 0.32. DressCode paired FID 2.06, unpaired FID 4.48 — [arXiv HTML](https://arxiv.org/html/2412.08486). **Conflict:** the FastFit paper's re-evaluation gives VITON-HD unpaired FID 10.446 and DressCode unpaired FID 20.099 — [arXiv HTML](https://arxiv.org/html/2508.20586)
- Space `franciszzj/Leffa`: RUNNING on zero-a10g, 628 likes, license mit — [HF Spaces API](https://huggingface.co/api/spaces/franciszzj/Leffa). A community ComfyUI node exists (StartHua/Comfyui_leffa) — [HF card](https://huggingface.co/franciszzj/Leffa)

#### 6. Any2AnyTryon (ICCV 2025 per README)
- GitHub: [logn-2024/Any2anyTryon](https://github.com/logn-2024/Any2anyTryon). **No license file or section**, 29 commits, Python 3.11 + torch 2.5.1 (cu124), `--group_offloading` option. The test commands use `black-forest-labs/FLUX.1-dev` as the base. Training scripts are present but the TODO status is unclear — [GitHub](https://github.com/logn-2024/Any2anyTryon). Pushed 2025-05-30 — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/logn-2024/Any2anyTryon). Paper: [arXiv 2501.15891](https://arxiv.org/abs/2501.15891)
- Weights: HF `loooooong/Any2anyTryon` holds FLUX.1-dev LoRAs (`dev_lora_any2any_tryon`, `..._alltasks`, `dev_lora_tryon_vitonhd_512`, etc.), no license tag, lastModified 2025-09-27 — [HF API](https://huggingface.co/api/models/loooooong/Any2anyTryon)
- Speed and VRAM (FastFit paper, H100): 12.19 s, 35,218 MB, 16,786.78M params. Quality there: VITON-HD paired FID 11.195, unpaired FID 9.981 — [arXiv HTML](https://arxiv.org/html/2508.20586)
- Space `jamesliu1217/Any2anyTryon_exp`: PAUSED — [HF Spaces API](https://huggingface.co/api/spaces/jamesliu1217/Any2anyTryon_exp)

#### 7. StableVITON (KAIST)
- GitHub: [rlawjdghek/StableVITON](https://github.com/rlawjdghek/StableVITON). "Licensed under the CC BY-NC-SA 4.0 license", 14 commits, Python 3.10, torch 2.0.0+cu117, diffusers 0.20.2. The VITON-HD checkpoint is on KAIST SharePoint. The README points to the follow-up PromptDresser — [GitHub](https://github.com/rlawjdghek/StableVITON). Last commit 2025-10-12 (README update) — [commits.ecosyste.ms](https://commits.ecosyste.ms/api/v1/hosts/GitHub/repositories/rlawjdghek%2FStableVITON). Paper: [arXiv 2312.01725](https://arxiv.org/abs/2312.01725)
- HF `rlawjdghek/StableVITON`: no license tag, lastModified 2024-02-29 — [HF API](https://huggingface.co/api/models/rlawjdghek/StableVITON)
- Speed: 12.17 s @512×384 and 36.10 s @1024×768, 9,828 / 14,176 MB (A100, CatVTON paper) — [arXiv HTML](https://arxiv.org/html/2407.15886v2). 6.23 s and 10,978 M (FitDiT paper) — [arXiv HTML](https://arxiv.org/html/2411.10499)
- Quality (Leffa table): VITON-HD paired FID 8.23, KID 0.49, SSIM 0.888, LPIPS 0.073 — [arXiv HTML](https://arxiv.org/html/2412.08486)
- Space `rlawjdghek/StableVITON`: CONFIG_ERROR — [HF Spaces API](https://huggingface.co/api/spaces/rlawjdghek/StableVITON)

#### 8. OutfitAnyone (Alibaba HumanAIGC): **no code or weights released**
- The repo root holds only `docs/` and `README.md` (19 commits). There are no releases, no license, and no code/weight release statement; it points to ModelScope and HF demos of "OutfitAnyone v0.9" — [GitHub](https://github.com/HumanAIGC/OutfitAnyone). Pushed 2024-07-26 — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/HumanAIGC/OutfitAnyone). Paper: [arXiv 2407.16224](https://arxiv.org/abs/2407.16224) (HF papers lists no GitHub repo — [HF papers API](https://huggingface.co/api/papers/2407.16224))
- The HF Space `HumanAIGC/OutfitAnyone` (RUNNING on **cpu-basic**, 2,826 likes, license tag cc-by-nc-4.0) is a thin client. Its `app.py` does `url = os.environ['OA_IP_ADDRESS']` and `requests.post(url, ...)` to a private backend, and advertises "OutfitAnyone plus ... https://www.outfitanyone.life/" — [Space app.py](https://huggingface.co/spaces/HumanAIGC/OutfitAnyone/blob/main/app.py)

#### 9. OpenTryOn: the exact repo is `tryonlabs/opentryon` (a toolkit, not a model)
- [tryonlabs/opentryon](https://github.com/tryonlabs/opentryon). License **CC BY-NC 4.0** ("Non-commercial use with attribution"), 360 commits, "Current release: v0.0.9". It is mostly a wrapper around hosted APIs (FLUX VTO, Google Vertex VTO, Kling AI, Segmind, Pruna, FASHN, Nano Banana 2 Lite, Nova Canvas, Photoroom, …) with local Leffa and CatVTON (and Qwen-Image) through `pip install -e ".[local]"`. API keys go in `.env` — [GitHub](https://github.com/tryonlabs/opentryon). Last commit 2026-11-22 (actively maintained) — [commits.ecosyste.ms](https://commits.ecosyste.ms/api/v1/hosts/GitHub/repositories/tryonlabs%2Fopentryon). Docs: [tryonlabs.github.io/opentryon](https://tryonlabs.github.io/opentryon) (search result). PyPI package `opentryon` — [PyPI](https://pypi.org/project/opentryon/) (search result, not fetched)
- Search also found an unrelated "OpenVTO" PyPI package — [PyPI](https://pypi.org/project/openvto/0.1.6/) (search result)

#### 10. TryOffDiff / MGT (virtual try-OFF: reconstructs the garment image from a worn photo, so not try-on)
- [rizavelioglu/tryoffdiff](https://github.com/rizavelioglu/tryoffdiff). "The code, datasets, and models are published under the Server Side Public License (SSPL)", and "Not available for commercial use, unless the FULL source code is open-sourced!" Base "Stable Diffusion-v1.4" + SigLIP. BMVC'25 and ICCVW'25 — [GitHub](https://github.com/rizavelioglu/tryoffdiff). Last commit 2025-11-12 — [commits.ecosyste.ms](https://commits.ecosyste.ms/api/v1/hosts/GitHub/repositories/rizavelioglu%2Ftryoffdiff)
- HF `rizavelioglu/tryoffdiff` (SSPL, fine-tuned on VITON-HD and Dress Code) — [HF card](https://huggingface.co/rizavelioglu/tryoffdiff). Space RUNNING on zero-a10g — [HF Spaces API](https://huggingface.co/api/spaces/rizavelioglu/tryoffdiff)

#### 11. OmniTry (Kunbyte AI, Aug 2025): mask-free "try-on anything" (wearable objects)
- [Kunbyte-AI/OmniTry](https://github.com/Kunbyte-AI/OmniTry). Code Apache-2.0, 14 commits, requires downloading **FLUX.1-Fill-dev**, "requires at least 28GB of VRAM for inference under torch.bfloat16". Weights, demo and OmniTry-Bench released 2025-08-20; preprocessing scripts 2025-08-29 — [GitHub](https://github.com/Kunbyte-AI/OmniTry). Paper: [arXiv 2508.13632](https://arxiv.org/abs/2508.13632)
- HF `Kunbyte/OmniTry` (apache-2.0 tag) holds LoRAs `omnitry_v1_unified`, `omnitry_v1_clothes` and `omnitry_remove_objects_lora` — [HF API](https://huggingface.co/api/models/Kunbyte/OmniTry). Space: CONFIG_ERROR — [HF Spaces API](https://huggingface.co/api/spaces/Kunbyte/OmniTry)

#### 12. Voost (NXN Labs; SIGGRAPH Asia 2025): **no code or weights**
- The repo has only README, LICENSE and docs (6 commits) and no code or weight files. License CC BY-NC-SA 4.0; commercial enquiries go to NXN Labs. The README links an HF demo `NXN-Labs/Voost` — [GitHub](https://github.com/nxnai/Voost). Pushed 2026-05-15 — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/nxnai/Voost). Paper: [arXiv 2508.04825](https://arxiv.org/abs/2508.04825) (v2 dated 2025-11-05; the abstract claims SOTA on try-on and try-off but gives no numbers)
- On 2026-12-01 the HF Spaces API returned an auth error for `NXN-Labs/Voost` (private, renamed or removed; unconfirmed) — [HF Spaces API](https://huggingface.co/api/spaces/NXN-Labs/Voost)

#### 13. JCo-MVTON (Alibaba DAMO, Aug 2025)
- [damo-cv/JCo-MVTON](https://github.com/damo-cv/JCo-MVTON). "Released under the Apache 2.0 license". The code sets `model_id = "black-forest-labs/FLUX.1-dev"`, requires a patched diffusers v0.33.0, provides inference only (no training code), and its demo badge points to the Alibaba Cloud API Marketplace — [GitHub](https://github.com/damo-cv/JCo-MVTON). Pushed 2025-08-19, about 10 stars — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/damo-cv/JCo-MVTON). Paper: [arXiv 2508.17614](https://arxiv.org/abs/2508.17614)
- HF `Damo-vision/JCo-MVTON` (apache-2.0 tag) holds `try_on_upper.pt`, `try_on_lower.pt` and `try_on_dress.pt`. Self-reported metrics (the dataset is not named in the card): paired SSIM 0.8601, FID 8.103, KID 2.003, LPIPS 0.0891; unpaired FID 9.561, KID 2.700 — [HF card](https://huggingface.co/Damo-vision/JCo-MVTON)

#### 14. FitDiT (Nov 2024; commercial use referred to Tencent Cloud)
- [BoyuanJiang/FitDiT](https://github.com/BoyuanJiang/FitDiT). Last commit 2025-02-08 — [commits.ecosyste.ms](https://commits.ecosyste.ms/api/v1/hosts/GitHub/repositories/BoyuanJiang%2FFitDiT)
- Weights: HF `BoyuanJiang/FitDiT`, cc-by-nc-sa-4.0, **gated** ("I agree to use this dataset for non-commercial use ONLY"). "For commercial use, please visit Tencent Cloud". Offload modes are `--fp16`, `--offload` and `--aggressive_offload`. The online demo is at demo.fitdit.byjiang.com — [HF card](https://huggingface.co/BoyuanJiang/FitDiT). Ships DWPose ONNX and humanparsing ONNX — [HF API](https://huggingface.co/api/models/BoyuanJiang/FitDiT)
- Base: "customized Stable Diffusion 3 (SD3)", 1024×768, 25 steps, FP16. Own Table 4: FitDiT 4.57 s / 19,550 M, against IDM 9.99 s, CatVTON 7.87 s, OOTD 8.51 s, StableVITON 6.23 s (GPU not stated) — [arXiv HTML](https://arxiv.org/html/2411.10499). FastFit paper (H100, 20 steps): 2.00 s and 15,992 MB — [arXiv HTML](https://arxiv.org/html/2508.20586)
- Quality (own): VITON-HD paired SSIM 0.8985, LPIPS 0.0661, FID 4.7309, KID 0.1895; unpaired FID 8.2042, KID 0.3421. DressCode paired FID 2.6383, unpaired FID 4.7324 — [arXiv HTML](https://arxiv.org/html/2411.10499)
- Space `BoyuanJiang/FitDiT`: RUNNING on zero-a10g — [HF Spaces API](https://huggingface.co/api/spaces/BoyuanJiang/FitDiT)

#### 15. FastFit (CatVTON author + LavieAI; Aug 2025): fastest published diffusion VTON
- [Zheng-Chong/FastFit](https://github.com/Zheng-Chong/FastFit). "All weights, parameters, and code related to FastFit are governed by the FastFit Non-Commercial License. For commercial collaboration, please contact LavieAI". 45 commits. Weights released 2025-07-03, gradio demo at fastfit.lavieai.com (2025-08-04), ComfyUI workflow 2025-08-05 — [GitHub](https://github.com/Zheng-Chong/FastFit). Pushed 2025-08-29 — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/Zheng-Chong/FastFit)
- HF `zhengchong/FastFit-MR-1024` (license other, base runwayml/stable-diffusion-inpainting, lastModified 2026-01-04). The DressCode-MR dataset requires a DressCode license and an academic email — [HF card](https://huggingface.co/zhengchong/FastFit-MR-1024)
- Speed (own Table 1, single H100, 1024×768, 20 steps with CFG, averaged over 100 runs): **FastFit 1.16 s / 6,944 MB**, against OOTDiffusion 1.93 s, FitDiT 2.00 s, CatVTON 2.10 s, IDM-VTON 2.76 s, Leffa 3.32 s, PromptDresser 4.29 s, Any2AnyTryon 12.19 s. The paper claims an "average 3.5×" speedup; the reference KV cache alone gives 1.92 s → 1.16 s — [arXiv HTML](https://arxiv.org/html/2508.20586)
- Quality (own Table 3): VITON-HD paired FID 5.629, KID 0.505, SSIM 0.885, LPIPS 0.078; unpaired FID 8.629, KID 0.665. DressCode paired FID 2.836, unpaired FID 4.397 — [arXiv HTML](https://arxiv.org/html/2508.20586)

#### 16. CatVTON-FLUX: two variants
- Community (not the CatVTON authors): [nftblackmagic/catvton-flux](https://github.com/nftblackmagic/catvton-flux). "The code is licensed under the MIT License", and "The model weights have the same license as Flux.1 Fill and VITON-HD". "VRAM >= 40GB", 30 steps. FID 5.593 (alpha) and 6.068 (LoRA) on VITON-HD. Last news 2025/1/26 (training code) — [GitHub](https://github.com/nftblackmagic/catvton-flux). HF `xiaozaa/catvton-flux-alpha` is cc-by-nc-2.0 with base FLUX.1-Fill-dev — [HF card](https://huggingface.co/xiaozaa/catvton-flux-alpha). Space `xiaozaa/catvton-flux-try-on`: RUNTIME_ERROR — [HF Spaces API](https://huggingface.co/api/spaces/xiaozaa/catvton-flux-try-on)
- Official: a `flux-lora/pytorch_lora_weights.safetensors` file sits inside HF `zhengchong/CatVTON` (CC BY-NC-SA 4.0) — [HF API](https://huggingface.co/api/models/zhengchong/CatVTON). No README documentation of it was found (unconfirmed usage details).
- FLUX.1-Fill-dev itself carries `flux-1-dev-non-commercial-license` (gated) — [HF API](https://huggingface.co/api/models/black-forest-labs/FLUX.1-Fill-dev)

#### 17. Newer (2025–2026) projects verified to exist
- **Mobile-VTON (CVPR 2026)**: on-device, offline VTON with TeacherNet, GarmentNet and TryonNet plus adversarial distillation, evaluated on VITON-HD and DressCode at 1024×768 — [arXiv](https://arxiv.org/abs/2603.00947). 415M params; no latency numbers on the project page — [project page](https://zhenchenwan.github.io/Mobile-VTON/). Code: [tmllab/2026_CVPR_Mobile-VTON](https://github.com/tmllab/2026_CVPR_Mobile-VTON), "codes and checkpoints ... under the CC BY-NC-SA 4.0 license". Weights: [HF FlashStight/Mobile-VTON](https://huggingface.co/FlashStight/Mobile-VTON) (cc-by-nc-sa-4.0, 2026-03-12)
- **DirectTryOn (May 2026)**: one-step VTON via "straightened conditional transport" plus a one-step distillation stage, claiming SOTA with one-step sampling. **No code link** and no numbers in the abstract — [arXiv](https://arxiv.org/abs/2605.12939); HF papers shows githubRepo = None — [HF papers API](https://huggingface.co/api/papers/2605.12939)
- **VTON 360 (CVPR 2025 tag)**: multi-view/3D try-on with 3D Gaussian-splatting lifting. Partial code (3D lifting), checkpoints on Baidu and HF, **no license** — [GitHub](https://github.com/scnuhealthy/VTON360). Pushed 2026-08-04 — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/scnuhealthy/VTON360). Out of scope for single-image VTON.
- **FLUX.2 [klein] try-on LoRAs (2026)**:
  - `fal/flux-klein-9b-virtual-tryon-lora` (LoRA tag apache-2.0, 2026-02-24, 160 likes, 3,393 downloads). Takes 3 inputs (person, top, bottom), up to 1024px, with a fal.ai playground — [HF card](https://huggingface.co/fal/flux-klein-9b-virtual-tryon-lora). Its base FLUX.2-klein-9B is `flux-non-commercial-license` — [HF API](https://huggingface.co/api/models/black-forest-labs/FLUX.2-klein-9B)
  - `xocialize/tryon-FLUX.2-klein-4B-lora` (apache-2.0, 2026-07-15). Rank-32 LoRA trained on FLUX.2-klein-base-4B (Apache-2.0) with **only 273 tuples from Pexels**. It needs a clothing-agnostic person input; segmentation uses `mattmdjaga/segformer_b2_clothes` — [HF card](https://huggingface.co/xocialize/tryon-FLUX.2-klein-4B-lora)
  - The FLUX.2 [klein] 4B base is "Open weights available for commercial use under the Apache 2.0 license", "~13GB VRAM", `num_inference_steps=4`, "end-to-end inference in as low as under a second" (a BFL claim for generic generation, not try-on) — [HF card](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Qwen-Image-Edit try-on LoRAs**: `FoxBaze/Try_On_Qwen_Edit_Lora_Alpha` (apache-2.0, alpha). Settings: 30 steps, CFG 2.5, 832×1248. "Both the 4-steps and 8-steps lightning lora's did not perform well" — [HF card](https://huggingface.co/FoxBaze/Try_On_Qwen_Edit_Lora_Alpha). Its base Qwen-Image-Edit is "Built upon our 20B Qwen-Image model", Apache 2.0 — [HF card](https://huggingface.co/Qwen/Qwen-Image-Edit)
- **FLUX.1 Kontext try-on LoRAs** (e.g. `ovi054/virtual-tryon-kontext-lora`, `xuminglong/kontext-tryon`) exist on the Hub — [HF models search](https://huggingface.co/api/models?search=tryon&sort=likes&direction=-1&limit=40). Their base FLUX.1-Kontext-dev is `flux-1-dev-non-commercial-license` — [HF API](https://huggingface.co/api/models/black-forest-labs/FLUX.1-Kontext-dev)
- **Kolors Virtual Try-On (Kuaishou)**: the HF Space `Kwai-Kolors/Kolors-Virtual-Try-On` (10,231 likes, RUNNING on cpu-upgrade) is a thin client. `app.py` posts to `os.environ['tryon_url']`, so **no open weights** — [Space app.py](https://huggingface.co/spaces/Kwai-Kolors/Kolors-Virtual-Try-On/blob/main/app.py)
- **DM-VTON (2023, older but the only one with published fps)**: "40 frames per second on a single Nvidia Tesla T4 GPU", 23.3 ms, 37.8 MB model, FID 28.2 on VITON. CC BY-NC-SA 4.0, "for academic purposes only". Weights on Google Drive — [GitHub](https://github.com/KiseKloset/DM-VTON)

### Inferences
- The CatVTON code removal from GitHub (the rename to CatVTON-Page) makes CatVTON a weaker foundation in 2026. It is still runnable from the HF Space code or mirrors, but there is no maintained upstream. FastFit, by the same author, is the de facto successor and is also non-commercial.
- Most academic repos (IDM-VTON, OOTDiffusion, StableVITON, FitDiT, Any2AnyTryon) show no meaningful commits in 2026. They should be treated as frozen research code. The only actively maintained items in scope are OpenTryOn (a toolkit, non-commercial) and, to a lesser degree, FASHN v1.5 (released Jan–Feb 2026, no later pushes seen).
- Local and self-hosted runs are possible for every project with released weights (all except OutfitAnyone, Voost and Kolors). OpenTryOn mostly needs external APIs. No project requires an external API for core inference once the weights are downloaded, though several Spaces or "demos" (OutfitAnyone, Kolors, JCo-MVTON marketplace) are API front-ends.

### Gaps
- GitHub language breakdowns did not render in fetched HTML. The language is taken from the ecosyste.ms index; every repo is Python except OutfitAnyone and Voost (no code) and Any2AnyTryon (indexed as JavaScript, though the code is .py).
- Exact last-commit dates for FASHN v1.5, OmniTry, Voost, JCo-MVTON, FastFit, Any2AnyTryon and catvton-flux: commits.ecosyste.ms returned "pending", so only pushed_at is given.
- When exactly CatVTON's code was removed from GitHub, and why, is unconfirmed. The index shows the rename and a push on 2026-11-12.
- Voost, OmniTry, JCo-MVTON (dataset unnamed), FASHN v1.5 and Mobile-VTON have no verified VITON-HD/DressCode numbers in this audit beyond what is quoted above.
- Exact VRAM for JCo-MVTON, Any2AnyTryon (other than FastFit's 35 GB measurement) and the Qwen-Edit LoRA is unconfirmed.

## Q2. Which projects permit commercial use cleanly (code + weights + dependencies), and which are blocked?

### Takeaway
**None is fully "clean" out of the box.** The closest is **FASHN VTON v1.5**: Apache-2.0 code and weights, trained from scratch rather than on VITON-HD or DressCode, with Apache-2.0 DWPose and YOLOX. Its mandatory human parser, however, is under NVIDIA's non-commercial SegFormer license and has to be replaced or licensed. The FLUX.2-klein-4B and Qwen-Image-Edit Apache-2.0 LoRAs have permissive stacks, but they are hobby or alpha quality and their training-data provenance is thin. Everything else is blocked by CC BY-NC(-SA), SSPL, custom non-commercial licenses, the FLUX.1-dev/Fill/Kontext non-commercial base, missing licenses, or non-commercial training data (VITON-HD, DressCode).

### Cited Findings
- **Base-model licenses (HF metadata):** SD1.5-inpainting `creativeml-openrail-m`; SDXL-inpainting-0.1 `openrail++`; SD v1.4 `creativeml-openrail-m`; SD3-medium `stabilityai-ai-community` (gated); FLUX.1-dev, FLUX.1-Fill-dev and FLUX.1-Kontext-dev `flux-1-dev-non-commercial-license`; FLUX.2-klein-9B `flux-non-commercial-license`; FLUX.2-klein-4B `apache-2.0`; Qwen-Image-Edit, -2509 and -2511 `apache-2.0` — [SD1.5-inp](https://huggingface.co/api/models/stable-diffusion-v1-5/stable-diffusion-inpainting), [SDXL-inp](https://huggingface.co/api/models/diffusers/stable-diffusion-xl-1.0-inpainting-0.1), [SD3-m](https://huggingface.co/api/models/stabilityai/stable-diffusion-3-medium), [FLUX.1-dev](https://huggingface.co/api/models/black-forest-labs/FLUX.1-dev), [FLUX.1-Fill-dev](https://huggingface.co/api/models/black-forest-labs/FLUX.1-Fill-dev), [FLUX.2-klein-9B](https://huggingface.co/api/models/black-forest-labs/FLUX.2-klein-9B), [FLUX.2-klein-4B](https://huggingface.co/api/models/black-forest-labs/FLUX.2-klein-4B), [Qwen-Image-Edit](https://huggingface.co/api/models/Qwen/Qwen-Image-Edit)
- **FLUX.1 [dev] license:** "Non-Commercial Purpose" includes "use by commercial or for-profit entities for testing, evaluation, or non-commercial research and development". Use "for revenue-generating activity" or "in direct interactions with or that has impact on end users" is excluded, and §4(a)(i) prohibits "any commercial or production purposes". Outputs, however, "may [be used] for any purpose (including for commercial purposes)", except to train competing models. A commercial license is available from bfl.ai at BFL's discretion — [FLUX.1-dev LICENSE](https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md)
- **Datasets:** VITON-HD: "All material is made available under Creative Commons BY-NC 4.0", "collected ... for research purposes only" — [GitHub](https://github.com/shadow2496/VITON-HD). Dress Code: "The dataset will not be released to private companies", non-institutional emails are not allowed, and a signed release agreement is mandatory — [GitHub](https://github.com/aimagelab/dress-code)
- **OpenPose (`body_pose_model.pth`, shipped by IDM-VTON, OOTDiffusion and Leffa):** the CMU license is "ACADEMIC OR NON-PROFIT ORGANIZATION NONCOMMERCIAL RESEARCH USE ONLY" — [LICENSE](https://github.com/CMU-Perceptual-Computing-Lab/openpose/blob/master/LICENSE). The shipping is shown in the [IDM-VTON HF files](https://huggingface.co/api/models/yisol/IDM-VTON), [OOTD HF files](https://huggingface.co/api/models/levihsu/OOTDiffusion) and [Leffa HF files](https://huggingface.co/api/models/franciszzj/Leffa)
- **SegFormer-derived parser (FASHN):** non-commercial ("research or evaluation purposes only") — [NVlabs LICENSE](https://github.com/NVlabs/SegFormer/blob/master/LICENSE); [fashn-human-parser](https://github.com/fashn-AI/fashn-human-parser). FASHN's pipeline always calls it — [pipeline.py](https://github.com/fashn-AI/fashn-vton-1.5/blob/main/src/fashn_vton/pipeline.py)
- **Other preprocessors:** SCHP repo license is MIT — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/GoGoDuck912/Self-Correction-Human-Parsing). detectron2 (home of DensePose) is Apache-2.0 — [ecosyste.ms](https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/facebookresearch/detectron2). DWPose and YOLOX are Apache-2.0 per the FASHN card — [HF card](https://huggingface.co/fashn-ai/fashn-vton-1.5)

**Per-project verdicts (each line sourced in Q1):**
- **Conditionally commercial, nearest to clean:** **FASHN VTON v1.5**. The code and weights are Apache-2.0 and the model was trained from scratch on 18M + 4M pairs whose source is undisclosed, so there is no VITON-HD/DressCode dependency on record. **Blocker: fashn-human-parser (NVIDIA SegFormer, non-commercial) runs on every call** — [HF card](https://huggingface.co/fashn-ai/fashn-vton-1.5); [pipeline.py](https://github.com/fashn-AI/fashn-vton-1.5/blob/main/src/fashn_vton/pipeline.py)
- **Permissive stacks, but immature:** `xocialize/tryon-FLUX.2-klein-4B-lora` (Apache LoRA on the Apache FLUX.2-klein-base-4B; 273 Pexels-derived tuples; segmentation via `mattmdjaga/segformer_b2_clothes`, whose license was not verified) — [HF card](https://huggingface.co/xocialize/tryon-FLUX.2-klein-4B-lora). `FoxBaze/Try_On_Qwen_Edit_Lora_Alpha` (Apache LoRA on Apache Qwen-Image-Edit; training data undisclosed) — [HF card](https://huggingface.co/FoxBaze/Try_On_Qwen_Edit_Lora_Alpha)
- **Permissive label, risky substance:** **Leffa** has MIT code and weights — [GitHub](https://github.com/franciszzj/Leffa) — but the weights were trained on VITON-HD (CC BY-NC) and DressCode (no private companies) — [arXiv HTML](https://arxiv.org/html/2412.08486) — and the HF repo ships the CMU OpenPose checkpoint. **JCo-MVTON** and **OmniTry** have Apache-2.0 code and weights tags but require FLUX.1-dev or FLUX.1-Fill-dev (non-commercial) — [JCo GitHub](https://github.com/damo-cv/JCo-MVTON); [OmniTry GitHub](https://github.com/Kunbyte-AI/OmniTry). `fal/flux-klein-9b-virtual-tryon-lora` has an Apache-2.0 LoRA tag on the non-commercial FLUX.2-klein-9B; the commercial route is fal's hosted API — [HF card](https://huggingface.co/fal/flux-klein-9b-virtual-tryon-lora)
- **Blocked (explicit non-commercial licenses):**
  - CatVTON (CC BY-NC-SA 4.0)
  - IDM-VTON (CC BY-NC-SA 4.0)
  - OOTDiffusion (CC BY-NC-SA 4.0)
  - StableVITON (CC BY-NC-SA 4.0)
  - FitDiT (CC BY-NC-SA 4.0, gated; commercial via Tencent Cloud)
  - FastFit (FastFit Non-Commercial License; commercial via LavieAI)
  - Voost (CC BY-NC-SA 4.0; no weights anyway)
  - Mobile-VTON (CC BY-NC-SA 4.0)
  - DM-VTON (CC BY-NC-SA 4.0, academic only)
  - TryOffDiff (SSPL: "Not available for commercial use, unless the FULL source code is open-sourced")
  - OpenTryOn (CC BY-NC 4.0)
  - catvton-flux (weights CC BY-NC 2.0 and FLUX.1-Fill-dev)
  - Any2AnyTryon (no license at all, plus FLUX.1-dev)
- **Not usable at all (no weights):** OutfitAnyone, Voost, Kolors Virtual Try-On.

### Inferences
- To ship a commercial self-hosted smart mirror, the practical paths are: (1) FASHN VTON v1.5 with the SegFormer parser swapped for a permissively licensed or self-trained parser, plus a legal review of DWPose/YOLOX weight provenance (the DWPose weights were trained on COCO-WholeBody; that dataset's licensing is unconfirmed); (2) FLUX.2-klein-4B or Qwen-Image-Edit with a self-trained try-on LoRA on licensed data; or (3) a commercial license from a vendor (BFL for FLUX.1-dev-based OmniTry or JCo-MVTON, Tencent Cloud for FitDiT, LavieAI for FastFit, NXN Labs for Voost, FASHN's API).
- "Apache-2.0" or "MIT" tags on weights fine-tuned from FLUX.1-dev, or trained on VITON-HD/DressCode, do not cure the upstream restrictions. Leffa, JCo-MVTON, OmniTry and the fal klein-9B LoRA should be treated as non-commercial for self-hosting until counsel says otherwise.
- The SD1.5 and SDXL base licenses (OpenRAIL-M, OpenRAIL++) allow commercial use subject to use restrictions. For the SD-based projects (CatVTON, IDM, OOTD, Leffa, FastFit), the blocker is the project license and the training data, not the base model.

### Gaps
- The full text of the CreativeML OpenRAIL-M, OpenRAIL++ and Stability AI Community License terms (e.g. revenue thresholds) was not fetched in this session.
- The licensing of training data for SCHP (LIP/ATR), DensePose (DensePose-COCO) and DWPose (COCO-WholeBody) is unconfirmed.
- The license of `mattmdjaga/segformer_b2_clothes`, used by the klein-4B LoRA's preprocessing, is unconfirmed.
- The FASHN v1.5 training-data provenance (18M pairs) is not disclosed, so its IP/likeness risk cannot be assessed.
- The full text of the FastFit Non-Commercial License did not render in the fetch.

## Q3. What is the fastest image VTON with acceptable quality (few-step / one-step variants)? Any published fps?

### Takeaway
On a single H100 at 1024×768 and 20 steps, the fastest diffusion VTON with published numbers is **FastFit at 1.16 s/image** (6.9 GB), with competitive VITON-HD and DressCode metrics. It is followed by OOTDiffusion (1.93 s), FitDiT (2.00 s) and CatVTON (2.10 s), all measured in the FastFit paper and all non-commercial. FASHN v1.5 reports about 5 s on an H100 at 576×864. The only published fps figure is DM-VTON's 40 fps on a T4, from an older, low-quality GAN (FID 28.2). One-step (DirectTryOn) and on-device (Mobile-VTON) diffusion VTON appeared in 2026, but neither publishes latency, and DirectTryOn has no code.

### Cited Findings
- FastFit Table 1 (single H100, 1024×768, 20 steps with CFG, mean of 100 runs):

  | Method | Time (s) | Memory (MB) | Params (M) |
  |---|---|---|---|
  | FastFit | 1.16 | 6,944 | 904.86 |
  | OOTDiffusion | 1.93 | 10,154 | 2,229.73 |
  | FitDiT | 2.00 | 15,992 | 5,870.80 |
  | CatVTON | 2.10 | 5,500 | 899.06 |
  | IDM-VTON | 2.76 | 19,072 | 7,086.91 |
  | Leffa | 3.32 | 7,996 | 1,802.72 |
  | PromptDresser | 4.29 | 17,364 | 6,011.03 |
  | Any2AnyTryon | 12.19 | 35,218 | 16,786.78 |

  — [arXiv HTML](https://arxiv.org/html/2508.20586)
- FastFit's KV-cache ablation: disabling the Reference KV Cache raises time from 1.16 s to 1.92 s — [arXiv HTML](https://arxiv.org/html/2508.20586)
- CatVTON paper (single A100, batch 1, 10-run mean): CatVTON 2.58 s @512×384 and 9.25 s @1024×768; OOTDiffusion 36.23 s, IDM-VTON 17.32 s and StableVITON 36.10 s @1024×768 — [arXiv HTML](https://arxiv.org/html/2407.15886v2)
- FitDiT paper (1024×768, 25 steps, FP16, GPU unstated): FitDiT 4.57 s, against IDM 9.99 s and CatVTON 7.87 s — [arXiv HTML](https://arxiv.org/html/2411.10499)
- Leffa: "generating an image in 6 seconds (on A100)" in fp16 — [HF card](https://huggingface.co/franciszzj/Leffa)
- FASHN v1.5: "~5 seconds on NVIDIA H100", ~8 GB VRAM, 576×864, 30 steps by default (20 = "fast") — [HF card](https://huggingface.co/fashn-ai/fashn-vton-1.5)
- **One-step:** DirectTryOn (arXiv 2605.12939, May 2026) claims "state-of-the-art performance with one-step sampling". No code and no latency numbers — [arXiv](https://arxiv.org/abs/2605.12939)
- **On-device:** Mobile-VTON (CVPR 2026), 415M params, 1024×768, "fully offline ... on commodity mobile devices". No latency numbers published on the abstract or project page — [arXiv](https://arxiv.org/abs/2603.00947); [project page](https://zhenchenwan.github.io/Mobile-VTON/)
- **Few-step (multi-step distillation):** MC-VTON distils to 8 steps (search-result summary of arXiv 2501.03630; not fetched, and code status unconfirmed) — [arXiv HTML](https://arxiv.org/html/2501.03630v2)
- **Published fps:** DM-VTON: "40 frames per second on a single Nvidia Tesla T4 GPU", 23.3 ms, 37.8 MB, FID 28.2 on VITON (worse than PF-AFN at 27.3 and FS-VTON at 26.5) — [GitHub](https://github.com/KiseKloset/DM-VTON)
- **Generic fast bases:** FLUX.2-klein-4B runs 4 steps with "end-to-end inference in as low as under a second" in ~13 GB VRAM (generic generation and editing, not try-on-specific) — [HF card](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B). The Qwen-Edit try-on LoRA author reports that 4- and 8-step lightning LoRAs "did not perform well" with try-on — [HF card](https://huggingface.co/FoxBaze/Try_On_Qwen_Edit_Lora_Alpha)

### Inferences
- Estimate, not measured: no published diffusion image-VTON reaches real-time (≥15 fps) on a server GPU. Best-case published latency is about 1 s/image on an H100, so a "smart mirror" should be designed for capture → ~1–5 s render, not live video overlay, unless it accepts GAN-era quality (DM-VTON).
- Estimate: on consumer GPUs (RTX 4090/3090-class), latencies would plausibly be roughly 2–4× the H100 figures. This is not verified; no source gives consumer-GPU timings for these models.
- FastFit's quality is competitive with or better than CatVTON, IDM-VTON and OOTD in its own table (e.g. DressCode unpaired FID 4.397 against CatVTON's 5.872), so its speed does not trade off quality. It is, however, non-commercial.
- The FLUX.2-klein-4B try-on LoRA is the most promising permissive "fast" path on paper, but nobody has published its try-on latency or quality, and the LoRA was trained on the non-distilled base (whether it works at 4 steps is unconfirmed).

### Gaps
- No independent benchmark compares FASHN v1.5 against the academic models on the same GPU, steps and resolution.
- Latency figures for DirectTryOn, Mobile-VTON (device and seconds), OmniTry, JCo-MVTON, Voost and the klein/Qwen LoRAs are not published.
- The step count behind FASHN's "~5 s on H100" is not stated, although 30 is the default.

## Q4. Published benchmark quality (FID/KID/SSIM/LPIPS on VITON-HD / DressCode)

### Takeaway
On author-reported numbers, Leffa, FitDiT and FastFit lead the open models on VITON-HD and DressCode, ahead of CatVTON, IDM-VTON and OOTDiffusion; StableVITON trails. Re-evaluations in other papers disagree sharply, so any ranking is only as good as its protocol. FASHN v1.5, Voost and OmniTry provide no comparable VITON-HD/DressCode numbers in the sources checked.

### Cited Findings
- **Leffa paper, VITON-HD** (paired FID/KID/SSIM/LPIPS; unpaired FID/KID):

  | Method | Paired FID | Paired KID | SSIM | LPIPS | Unpaired FID | Unpaired KID |
  |---|---|---|---|---|---|---|
  | Leffa | 4.54 | 0.05 | 0.899 | 0.048 | 8.52 | 0.32 |
  | CatVTON | 5.42 | 0.41 | 0.870 | 0.057 | 9.02 | 1.09 |
  | IDM-VTON | 5.76 | 0.73 | 0.850 | 0.063 | 9.84 | 1.12 |
  | StableVITON | 8.23 | 0.49 | 0.888 | 0.073 | – | – |
  | OOTDiffusion | 9.30 | 4.09 | 0.819 | 0.088 | 12.41 | 4.68 |

  — [arXiv HTML](https://arxiv.org/html/2412.08486)
- **Leffa paper, DressCode** (paired FID / unpaired FID): Leffa 2.06 / 4.48; CatVTON 3.99 / 6.14; OOTD 4.61 / 12.57; IDM 6.82 / 9.55 — [arXiv HTML](https://arxiv.org/html/2412.08486)
- **FitDiT paper, VITON-HD** (paired FID / KID / SSIM / LPIPS; unpaired FID / KID): FitDiT 4.7309 / 0.1895 / 0.8985 / 0.0661; 8.2042 / 0.3421. CatVTON 6.1394 / 0.9639 / 0.8694 / 0.0970; 9.1434 / 1.2666. IDM 6.3381 / 1.3224 / 0.8806 / 0.0789; 9.6114 / 1.6387. OOTD 6.5186 / 0.8961 / 0.8513 / 0.0964; 9.6733 / 1.2061 — [arXiv HTML](https://arxiv.org/html/2411.10499)
- **FastFit paper, VITON-HD** (paired FID / KID / SSIM / LPIPS; unpaired FID / KID): FastFit 5.629 / 0.505 / 0.885 / 0.078; 8.629 / 0.665. Leffa 5.667 / 0.692 / 0.857 / 0.076; 10.446 / 2.640. OOTD 5.762 / 0.267 / 0.843 / 0.072; 9.082 / 0.702. IDM 6.112 / 1.112 / 0.866 / 0.074; 9.249 / 1.267. CatVTON 6.738 / 1.320 / 0.881 / 0.088; 10.552 / 2.272. FitDiT 8.176 / 1.079 / 0.838 / 0.096; 9.979 / 1.478. Any2AnyTryon 11.195 / 2.806 / 0.799 / 0.194; 9.981 / 3.496 — [arXiv HTML](https://arxiv.org/html/2508.20586)
- **FastFit paper, DressCode** (paired FID / unpaired FID): FastFit 2.836 / 4.397; CatVTON 3.710 / 5.872; FitDiT 5.571 / 4.805; Leffa 7.193 / 20.099 — [arXiv HTML](https://arxiv.org/html/2508.20586)
- **CatVTON paper:** CatVTON (inpainting) VITON-HD paired FID 5.425, unpaired FID 9.015; the mask-free variant scores 5.888 / 9.287 — [arXiv HTML](https://arxiv.org/html/2407.15886v2)
- **CatVTON-FLUX (community):** VITON-HD FID 5.593 (alpha) and 6.068 (LoRA) at 30 steps — [GitHub](https://github.com/nftblackmagic/catvton-flux)
- **JCo-MVTON (own card, dataset unnamed):** paired SSIM 0.8601, FID 8.103, KID 2.003, LPIPS 0.0891; unpaired FID 9.561 — [HF card](https://huggingface.co/Damo-vision/JCo-MVTON)
- **FitDiT on its own CVDD complex-garment set:** unpaired FID 33.49, against IDM 35.84 and CatVTON 38.79 — [arXiv HTML](https://arxiv.org/html/2411.10499)
- **FASHN v1.5:** no quantitative metrics, only qualitative comparisons — [project page](https://fashn.ai/research/vton-1-5)

### Inferences
- The re-evaluations conflict. Leffa's DressCode unpaired FID is 4.48 in its own paper but 20.099 in FastFit's, and OOTD's VITON-HD paired FID ranges from 5.762 to 9.30 across papers. These metrics differ by protocol (resolution, masks, steps, whether repaint is used), so they suit only coarse grouping: Leffa, FitDiT and FastFit form a top tier; CatVTON, IDM-VTON and OOTD a second tier; StableVITON and Any2AnyTryon lag on VITON-HD.
- VITON-HD and DressCode are studio, front-facing benchmarks. For in-the-wild mirror photos, FitDiT's CVDD results and qualitative demos (FASHN, OmniTry, Voost) may matter more than VITON-HD FID. Testing on the mirror's own captures is advisable (an inference, not measured).

### Gaps
- No single neutral benchmark covers FASHN v1.5, OmniTry, Voost, JCo-MVTON and the FLUX.2/Qwen LoRAs on VITON-HD or DressCode.
- OmniTry-Bench and Voost metrics were not extracted (the arXiv full texts were not fetched).

## Q5. Which projects have Hugging Face Spaces / demo videos?

### Takeaway
As of 2026-12-01, working HF Spaces exist for **IDM-VTON, OOTDiffusion, Leffa, FitDiT, FASHN VTON v1.5 and TryOffDiff** (all ZeroGPU A10G), plus API-backed showcase Spaces for OutfitAnyone and Kolors. The CatVTON, StableVITON, OmniTry and catvton-flux Spaces are broken, Any2AnyTryon is paused, and Voost's Space was not accessible. FastFit, FitDiT, CatVTON and JCo-MVTON also have self-hosted or vendor demo sites.

### Cited Findings
- RUNNING on zero-a10g:
  - `yisol/IDM-VTON` (2,145 likes) — [API](https://huggingface.co/api/spaces/yisol/IDM-VTON)
  - `levihsu/OOTDiffusion` (1,135 likes) — [API](https://huggingface.co/api/spaces/levihsu/OOTDiffusion)
  - `franciszzj/Leffa` (628 likes) — [API](https://huggingface.co/api/spaces/franciszzj/Leffa)
  - `BoyuanJiang/FitDiT` (280 likes) — [API](https://huggingface.co/api/spaces/BoyuanJiang/FitDiT)
  - `fashn-ai/fashn-vton-1.5` (55 likes) — [API](https://huggingface.co/api/spaces/fashn-ai/fashn-vton-1.5)
  - `rizavelioglu/tryoffdiff` (65 likes) — [API](https://huggingface.co/api/spaces/rizavelioglu/tryoffdiff)
- RUNNING but API-backed (no weights): `HumanAIGC/OutfitAnyone` on cpu-basic, posting to `OA_IP_ADDRESS` — [app.py](https://huggingface.co/spaces/HumanAIGC/OutfitAnyone/blob/main/app.py). `Kwai-Kolors/Kolors-Virtual-Try-On` on cpu-upgrade, posting to `tryon_url` — [app.py](https://huggingface.co/spaces/Kwai-Kolors/Kolors-Virtual-Try-On/blob/main/app.py)
- Broken or paused:
  - `zhengchong/CatVTON` RUNTIME_ERROR — [API](https://huggingface.co/api/spaces/zhengchong/CatVTON)
  - `rlawjdghek/StableVITON` CONFIG_ERROR — [API](https://huggingface.co/api/spaces/rlawjdghek/StableVITON)
  - `Kunbyte/OmniTry` CONFIG_ERROR — [API](https://huggingface.co/api/spaces/Kunbyte/OmniTry)
  - `xiaozaa/catvton-flux-try-on` RUNTIME_ERROR — [API](https://huggingface.co/api/spaces/xiaozaa/catvton-flux-try-on)
  - `jamesliu1217/Any2anyTryon_exp` PAUSED — [API](https://huggingface.co/api/spaces/jamesliu1217/Any2anyTryon_exp)
  - `NXN-Labs/Voost` not accessible (auth error) — [API](https://huggingface.co/api/spaces/NXN-Labs/Voost)
- Non-HF demos, listed in READMEs but not load-tested:
  - FastFit: fastfit.lavieai.com — [GitHub](https://github.com/Zheng-Chong/FastFit)
  - FitDiT: demo.fitdit.byjiang.com — [HF card](https://huggingface.co/BoyuanJiang/FitDiT)
  - CatVTON: http://120.76.142.206:8888 — [HF card](https://huggingface.co/zhengchong/CatVTON)
  - JCo-MVTON: Alibaba Cloud API Marketplace — [GitHub](https://github.com/damo-cv/JCo-MVTON)
  - fal klein-9B LoRA: fal.ai playground — [HF card](https://huggingface.co/fal/flux-klein-9b-virtual-tryon-lora)
  - OmniTry product sites: k-fashionshop and visboom — [GitHub](https://github.com/Kunbyte-AI/OmniTry)
- Video or animated demos: the fal klein-9B LoRA repo ships showcase GIFs (`full_showcase.gif`, etc.) — [HF API](https://huggingface.co/api/models/fal/flux-klein-9b-virtual-tryon-lora). The VTON360 repo has a `videos` folder — [GitHub](https://github.com/scnuhealthy/VTON360). The Mobile-VTON project page mentions a real-time mobile demo video — [project page](https://zhenchenwan.github.io/Mobile-VTON/)

### Inferences
- For quick qualitative side-by-side testing on the mirror's own photos, the working Spaces (IDM-VTON, OOTD, Leffa, FitDiT, FASHN v1.5) are enough without local GPUs. Testing in a Space does not change licensing.

### Gaps
- Demo videos on project pages (idm-vton.github.io, omnitry.github.io, nxnai.github.io/Voost) were not opened, and none of the non-HF demo URLs were load-tested on 2026-12-01.
