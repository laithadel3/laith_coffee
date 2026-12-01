# AI Smart Mirror for Clothing Try-On: Hardware BOM and Supporting Software Stack (excluding the core generative try-on model)

Research date: 2026-12-01. All prices below were observed on 2026-12-01 through web search snippets or direct page fetches. Many retailer listings do not show the date the price was set, so treat each as a snapshot. Where a price was given only in a search snippet and could not be opened directly, this is noted. "Unconfirmed" means no verifiable source was found.

**Link check (2026-12-01):** all 128 cited URLs were tested with an HTTP client. About 75 returned 200. github.com links returned 403 only because this research sandbox blocks github.com; the same LICENSE and README files were read successfully from raw.githubusercontent.com. Many retailer pages (B&H, Adorama, Newegg, SHI, Orbbec store, Staples, Zones, and others) return 403 to automated clients because of bot protection. The key ones were read through the fetch tool or search (for example, both Orbbec store pages were fetched directly). One dead link (tech-insider.org, HTTP 410) was replaced.

**Important market context (late 2026):** consumer GPU prices are far above MSRP because of a DRAM/GDDR7 memory shortage. This drives the cost of any RTX-based tier much more than the other components do. See section 3.

---

## 1. Displays: vertical commercial signage (43/55/65/75"), two-way mirror glass, IR touch overlays

### Takeaway
The Samsung QMC series (QM43C/55C/65C/75C) is the best-documented option. It is 4K, rated for 24/7 use, and supports portrait orientation. A 55" unit costs about $1,260 (sale) to $1,660 (MSRP) in the US, and the 65" lists at $1,900 (sale $1,450). Cheap 55" IR touch frames cost $175–$350 at retail. Two-way mirror glass is priced only by low-authority cost guides, at roughly $10–$70 per sq ft. Avoid the LG UL3J line for a 24/7 deployment, because LG rates it for 16/7 use.

### Cited Findings
**Samsung QMC series (4K UHD, 24/7, portrait-capable)**
- QM55C (QMC 55", 4K): manufacturer list price $1,660; CDW $1,260; the Samsung US business store showed $1,260 but out of stock; Best Buy listed $1,134 for the 2023 model (possibly a sale). Observed via search on 2026-12-01; listing dates unknown. — [CDW QM55C](https://www.cdw.com/product/samsung-55-4k-uhd-commercial-display/7506872); [Samsung US QMC 55](https://www.samsung.com/us/business/displays/4k-uhd/qm-series/qmc-series-55-lh55qmcebgcxgo/); [B&H QM55C](https://www.bhphotovideo.com/c/product/1791826-REG/samsung_qm55c_qmc_series_55_class.html)
- Adorama describes the QMC 55" as designed for continuous 24/7 operation with both portrait and landscape orientation. — [Adorama QMC 55](https://www.adorama.com/samsung-qmc-55-inch-4k-ultra-hd-lcd-signage-display/p/ssgqm55c)
- QM55C brightness is listed as 500 nits ("500N"). In New Zealand it costs NZ$1,792.32 + GST. — [PB Tech NZ](https://www.pbtech.co.nz/product/MONSSM36255/Samsung-QM55C-55-UHD-Digital-Signage-Display--500N)
- QM55C power: the EU energy label / product information sheet gives 102 W on-mode (SDR) and 0.5 W standby. CDW lists "154 W operational" without saying whether that is typical or maximum. Samsung's own QMC leaflet shows typical/max power as "TBD". — [Samsung QMC leaflet (PDF)](https://images.samsung.com/is/content/samsung/assets/ch/business/Samsung_Crystal_UHD_Signage_QMC_Leaflet_WEB.pdf); [manuals.plus QM55C product information sheet](https://manuals.plus/m/92c7d422319ca2df8e709c34332d68f9d086fee60b9783904e9dd7d5720c820f)
- QM65C: CDW-G lists $1,900, with a sale price of $1,450. — [CDW QM65C](https://www.cdw.com/product/samsung-65in-4k-uhd-commercial-disp/7506878)
- QM75C: CDW Canada lists C$3,720, with a sale price of C$2,874.99 (another cached snapshot showed C$2,754.99). These prices are in CAD. — [CDW.ca QM75C](https://www.cdw.ca/product/samsung-75inch-uhd-500nit-non-glar/7731664)
- QM43C: Staples listed $830 on an apparently older page. No CDW price was confirmed. — [Staples QM43C listing (via search)](https://www.staples.com/product_IM1HF0124)

**LG alternatives**
- LG 55UL3J (UL3J-M): CDW $1,133 (advertised $1,417); SHI MSRP $1,333; Newegg $956.53. **LG rates it for 16/7 operation, not 24/7.** — [CDW 55UL3J-M](https://www.cdw.com/product/lg-55ul3j-m-digital-signage-display/7752954); [LG UK 55UL3J](https://www.lg.com/uk/business/commercial-display/digital-signage/standard/55ul3j-m/)
- LG 55UH5N-E (UHD standard signage, higher-duty class): AVI-SPL $2,383 with a 3-year warranty. Its duty cycle and portrait support were not confirmed from a spec sheet. — [AVI-SPL 55UH5N](https://shop.avispl.com/products/lg-electronics-55-uh5n-series-4k-uhd-display-with-webos-smart-platform); [LG UK 55UH5N-E](https://www.lg.com/uk/business/commercial-display/digital-signage/standard/55uh5n-e)
- LG 55UH5J-H: MSRP $1,667, sale $1,600; the listing mentions portrait and landscape mode. — [SHI 55UH5J-H](https://www.shi.com/product/45232156/LG-55UH5J-H-55-inch-Diagonal-Class-UH5J-H-Series-LED-backlit-LCD-display)
- Integrated alternative: the Clevertouch CL Totem 55" is a display already housed in a floor-standing portrait kiosk. B&H sells it, but its price was not captured. — [B&H Clevertouch CL Totem](https://www.bhphotovideo.com/c/product/1918594-REG/clevertouch_1290061_55_cl_totem_freestanding.html)

**IR touch overlays (55")**
- Walmart: LMENGER 55" 20-point IR frame, $175.00. Newegg: Chengying 55" 10-point IR frame, $349.99. GOWE 55" 12-point frame, about $610. Alibaba wholesale: $55 per unit for 2–10 pieces, down to $49 for 500+. These are frame-only, without glass or display. Observed via search on 2026-12-01. — [Newegg IR frame listing](https://www.newegg.com/p/3C6-005Y-023B4); [Walmart IR touch screens](https://www.walmart.com/c/kp/ir-touch-screen); [Alibaba multi-touch kit](https://www.alibaba.com/product-introduction/Multi-touch-Display-Panel-Smart-TV_1600927304318.html)
- Brand-name overlays exist from Samsung (TSItouch, 10-point), LG (KT-T55E kit), and Sony (STP-IR100 series for 55" Professional Displays), but their prices were not captured (quote or reseller only). — [Sony STP-IR100](https://pro.sony/en_TW/products/display-accessories/multi-touch-overlay-kit); [CDW Samsung TSItouch 55](https://m.cdw.com/product/samsung-tsitouch-55-lcd-overlay-10-point-touch/4976481); [Adorama LG KT-T55E](https://www.adorama.com/lg-kt-t55e-55-inch-touchscreen-overlay-kit/p/locktt55e)

**Two-way ("magic mirror") glass**
- One-way/two-way mirror glass costs about $10–$30 per sq ft for standard material. Custom tempered panels with professional installation cost $25–$70 per sq ft, and tempering adds about $8–$25 per sq ft. **These are low-authority cost-guide/SEO sources, and their figures conflict.** — [EngineerFix one-way glass cost](https://engineerfix.com/how-much-does-one-way-glass-cost-per-square-foot/); [LatestCost two-way mirror price guide](https://latestcost.com/two-way-mirror-price-cost-range-what-drives-it/)
- Acrylic two-way mirror is sold as a lighter, cheaper alternative to glass. Pricing was not captured. — [TwoWayMirrors.com acrylic](https://www.twowaymirrors.com/acrylic/)

### Inferences
- A 55" 16:9 panel is about 47.9" x 27" (about 9 sq ft). At the cost-guide rates above, a tempered two-way glass panel would cost roughly $90–$630 before framing. This calculation is not a quote.
- For a commercial mirror tier, a Samsung QM55C/QM65C (24/7, portrait, about 500 nits) fits the requirements. Because two-way glass cuts the light that reaches the viewer, a brighter (700+ nit) panel may be worth considering. The brightness loss through two-way glass was not quantified by any source found.
- The LG UL3J's 16/7 rating makes it a poor fit for always-on retail use. The UH5-class models are LG's 24/7-style line, but this was not verified for the specific SKU.
- A 75" QMC costs roughly 2x a 55" QMC. Most try-on mirrors would use 55" or 65" portrait to show a full body at near life size.

### Gaps
- No verified current US price for the QM43C or QM75C (USD); the 75" figure is in CAD.
- No official Samsung typical/max power figure for the QM65C/QM75C. Only the QM55C EU-label value (102 W) was found.
- No authoritative supplier quote for 55"/65" tempered two-way mirror glass made for displays (for example Pilkington MirroView or similar). This was not searched in depth.
- Brand IR overlay prices (Samsung TSItouch, LG KT-T55E) were not captured.

---

## 2. Cameras: 4K/1080p webcams and depth cameras (fps, latency, prices)

### Takeaway
For a prototype or a commercial RGB-only unit, the Logitech MX Brio ($199.99, 4K30/1080p60) and the Insta360 Link 2 ($199.99 list, about $169 street, native 9:16 portrait modes) are the strongest options. The Elgato Facecam MK.2 ($149.99 MSRP) offers uncompressed 1080p60. For depth, the Orbbec Gemini 335 ($264, in stock, -10 to 45°C) is the practical choice. The Orbbec Femto Bolt ($418) is the official Azure Kinect successor, but it was sold out on 2026-12-01 and is rated only for 10–25°C ambient. RealSense is now an independent company (spun out of Intel in July 2025); current D455 pricing is inconsistent.

### Cited Findings
**Webcams**
- Logitech MX Brio: $199.99 on the Logitech US store (launched at $200). It records 4K at 30 fps or 1080p at 60 fps (no 4K60), uses an 8.5 MP Sony Starvis sensor, and has a selectable 65°/78°/90° FOV and 2 beamforming mics. — [Logitech MX Brio store](https://www.logitech.com/en-us/shop/p/mx-brio-4k-webcam.960-001545); [Tom's Hardware review](https://www.tomshardware.com/peripherals/webcams/logitech-mx-brio-review)
- Insta360 Link 2: list price $199.99, typically about $169 at Amazon and Best Buy. It records 4K up to 30 fps and 1080p up to 60 fps. The Link 2C is the same sensor without the gimbal. The Link 2 Pro is $249.99 (seen discounted to $210). — [Laptop Mag review](https://www.laptopmag.com/laptops/webcams/insta360-link-2-4k-webcam-review); [Windows Central review](https://www.windowscentral.com/accessories/insta360-link-2-review); [TechRadar Link 2 Pro review](https://www.techradar.com/computing/webcams/insta360-link-2-pro-review)
- Insta360 Link 2 portrait mode: 9:16 at 4K, 1080p, and 720p. 4K portrait runs at 30/25/24 fps. The camera must be mounted sideways on a tripod, and **4K and 1080p60 portrait do not support H.264 (MJPEG only)**. — [Insta360 Link 2 manual: Portrait Mode](https://onlinemanual.insta360.com/link2/en-us/operating-tutorials/reframe-live/portrait-mode)
- Elgato Facecam MK.2: launch MSRP $149.99; Best Buy $109.99 (shown with a Black Friday banner, so possibly temporary). It offers uncompressed 1080p60 and 720p120 among lower modes. — [Tom's Hardware review](https://www.tomshardware.com/peripherals/webcams/elgato-facecam-mk2-review); [Elgato Facecam MK.2](https://elgato.com/p/facecam-mk2)

**Depth cameras**
- Orbbec Femto Bolt: $418 on the Orbbec store, **"Sold out" on 2026-12-01**. Depth is iToF: 1024x1024 at 15 fps or 640x576 at 30 fps, WFOV 120°x120° / NFOV 75°x65°, range 0.25–5.46 m. RGB is 3840x2160 at 30 fps (80°x51°). Power is 4.7 W (DC + USB) or 4.3 W (USB only). It connects over USB-C 3.2 and has an 8-pin multi-device sync port. **Operating temperature is 10–25°C.** — [Orbbec store: Femto Bolt](https://store.orbbec.com/products/femto-bolt); [Orbbec Femto Bolt product page](https://www.orbbec.com/products/femto-bolt/)
- Femto Bolt is the Azure Kinect successor: Microsoft ended Azure Kinect DK production in 2023 (kits were sold through about the end of October 2023) and pointed users to Orbbec. Femto Bolt uses the same depth module, and existing apps can move over through an API bridge. — [The Robot Report](https://www.therobotreport.com/microsoft-ending-production-of-azure-kinect-developer-kit/); [Wikipedia: Azure Kinect](https://en.wikipedia.org/wiki/Azure_Kinect)
- Orbbec Gemini 335 (stereo): $264 on the Orbbec store, **in stock on 2026-12-01**. Depth is up to 1280x800 at 30 fps (image streams up to 60 fps). RGB is 1920x1080 at 30 fps. Range is 0.1–20+ m, with an ideal range of 0.26–3 m. Power averages under 3.0 W (peak under 6.5 W). It connects over USB 3.0 Type-C and is rated for indoor and outdoor use at -10 to 45°C. — [Orbbec store: Gemini 335](https://store.orbbec.com/products/gemini-335)
- Gemini 335 other retailers: DigiKey $215.23 single unit; RobotShop $304 (tariffs included). The Gemini 335L (longer baseline) is $359 on the Orbbec store. — [DigiKey Gemini 330 series](https://www.digikey.co.uk/en/product-highlight/o/orbbec/gemini-330-series-stereo-depth-cameras); [RobotShop Gemini 335](https://www.robotshop.com/products/orbbec-gemini-335-camera); [Orbbec store Gemini 335L](https://store.orbbec.com/products/gemini-335l)
- RealSense: RealSense, Inc. completed its spin-out from Intel on July 11, 2025, with a $50M Series A from Intel Capital, MediaTek's fund, and others. The company is focused on robotics and biometrics. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/realsense-completes-spin-out-from-intel-gets-usd50-million-in-funding-from-intel-capital-and-mediatek); [TechCrunch](https://techcrunch.com/2025/07/11/realsense-spins-out-of-intel-to-scale-its-stereoscopic-imaging-technology)
- RealSense D455 pricing: launched at $239 (Intel). Current CDW listings show $416.95 and $552.99, which conflict. SparkFun lists $489.95 but marks it retired. The D455f variant is sold on realsenseai.com without a visible price. — [Intel D455 launch](https://intel.com/content/www/us/en/newsroom/news/realsense-depth-camera-d455.html); [CDW D455](https://www.cdw.com/product/intel-realsense-d455-depth-camera/9020735); [RealSense D455f](https://realsenseai.com/products/real-sense-depth-camera-d455f/)

### Inferences
- In a hot-climate store (Gulf/Yemen), the Femto Bolt's 10–25°C rating is a deployment risk if it sits inside a warm kiosk enclosure next to a GPU. The Gemini 335's -10 to 45°C rating is safer.
- For a vertical mirror, mounting a webcam sideways (or using the Link 2's native 9:16 modes) gives more vertical pixels on the person. Note the MJPEG-only limitation at 4K portrait, which raises USB bandwidth and CPU decode load.
- Depth is optional for the try-on pipeline. 2D pose plus segmentation from RGB (section 5) covers most needs. Depth helps with body-measurement and size-recommendation features in the "advanced" tier.
- Camera-to-display ("glass-to-glass") latency for these webcams was not published by any manufacturer. Expect it to depend on USB mode (MJPEG vs. uncompressed), the decode pipeline, and the display's processing.

### Gaps
- No manufacturer-published latency figures for MX Brio, Link 2, Facecam MK.2, Femto Bolt, or Gemini 335.
- No current Logitech Brio 4K (original) price was captured.
- Current RealSense D455/D435i prices from RealSense, Inc.'s own store are unconfirmed.

---

## 3. Compute: RTX workstations/mini-PCs and NVIDIA Jetson (AGX Orin / Thor)

### Takeaway
GPU prices in November 2026 are badly inflated by memory shortages. The RTX 5090 (MSRP $1,999) sold for a lowest daily average of about $5,866–$6,643 on eBay, and the RTX 5080 (MSRP $999) for about $1,579–$2,250. Prebuilt RTX 5080 desktops (about $2,700–$3,800) are often cheaper than buying the GPU alone. The Jetson AGX Thor dev kit costs $3,499 (2,070 FP4 TFLOPS sparse, 128 GB, 40–130 W). The only published diffusion numbers on Thor are SDXL at 15 s total and FLUX.1 Schnell at 96 s, which is far from real time. The Jetson AGX Orin 64GB dev kit costs about $1,999 (275 TOPS, 15–60 W).

### Cited Findings
**Discrete GPUs (US street prices, late 2026)**
- RTX 5090: MSRP $1,999. GPU Poet's November 2026 data: lowest average (mean of the three lowest eBay listings per day) was $6,225, with a daily range of $5,866–$6,643, up 13.5% from the prior 3-month low of $5,486. — [GPU Poet RTX 5090 Nov 2026](https://gpupoet.com/gpu/learn/price/november-2026/nvidia-geforce-rtx-5090)
- Retailer check on Nov 8, 2026: Amazon ASUS TUF RTX 5090 $7,679.80 (available); Newegg MSI Suprim $5,899.99 and ASUS TUF $5,099.99 (not available direct); B&H ASUS TUF $4,599.99 and MSI Gaming Trio OC $4,499.99 (temporarily out of stock). Secondhand figures in the same article: Tom's Hardware tracker best US price $6,919 (Nov 3); a Walmart Gigabyte Aorus at $3,340 (Nov 2, an outlier); the NVIDIA store showed the Founders Edition at $1,999 but out of stock (Nov 2). — [WindowsForum (Nov 8, 2026)](https://windowsforum.com/news/rtx-5090-us-availability-7-680-amazon-listing-and-prebuilt-pc-options.451441/)
- TechSpot's October 2026 snapshot put the cheapest verified in-stock RTX 5090 in the US at $9,400, 370% above MSRP (reported Nov 5, 2026). Sources conflict widely, from $3,340 to $9,400 depending on retailer, date, and whether the seller is a marketplace seller. — [NeoTeo summarizing TechSpot (Nov 5, 2026)](https://www.neoteo.com/en/rtx-5090-price-increase-us-minimum-hit-9400)
- RTX 5070 Ti: lowest tracked US price rose from $1,179.99 (Oct 29) to $1,339.99 (Nov 6, 2026), against a $749 MSRP. — [TweakTown](https://www.tweaktown.com/news/114535/nvidia-rtx-5070-ti-prices-jump-dollars160-in-eight-days-now-79-percent-above-msrp-in-the-us/index.html)
- RTX 5080: about $1,579 (PNY at Walmart, Nov 2, 2026) to about $2,250 (undated roundup), against a $999 MSRP. TechPowerUp (Oct 28, 2026) put it at nearly $2,000 across US retailers and cited the shortage of 16 GB GDDR7. — [TechPowerUp](https://www.techpowerup.com/354216/nvidia-geforce-rtx-5080-reaches-nearly-usd-2-000-across-u-s-retailers); [Digital Citizen](https://www.digitalcitizen.life/nvidia-rtx-5080-reaches-2250-as-graphics-card-prices-surge-across-amd-intel-and-geforce-lineups/)
- GPU power: RTX 5090 is 575 W TGP (NVIDIA recommends a 1,000 W PSU; transients of about 650–740 W). RTX 5080 is 360 W TGP (850 W PSU recommended). — [Tom's Hardware PSU for RTX 5090](https://www.tomshardware.com/pc-components/power-supplies/what-sort-of-power-supply-do-you-actually-need-for-an-rtx-5090); [Seasonic](https://www.seasonic.com/insights/how-to-calculate-psu-power-for-rtx-5090-gpus/); [Corsair PSU for RTX 5080](https://www.corsair.com/ca/en/explorer/diy-builder/power-supply-units/best-psu-for-rtx-5080/)

**Prebuilt RTX 5080 desktops**
- Gamegpu (citing November 2026 retail offers): prebuilt PCs with an RTX 5080 and 32 GB RAM sell for $3,349–$3,799. Alienware RTX 5080 PCs tracked at $3,657 in October 2026 (Amazon median $3,185). HP Omen 35L RTX 5080 listings were $2,699–$2,799 (undated). — [Gamegpu](https://en.gamegpu.com/news/zhelezo/igrovoj-pk-meta-pcs-nocturne-s-rtx-5080-prodayut-za-usd4799-s-natsenkoj-do-usd1450); [Best Buy HP Omen 35L RTX 5080](https://www.bestbuy.com/product/hp-omen-35l-gaming-desktop-intel-core-i7-14700f-32gb-memory-nvidia-geforce-rtx-5080-1tb-ssd-shadow-black/JJGTWYTS68); [Mixed News Alienware](https://mixed-news.com/en/alienware-aurora-rtx-5080-32gb-amazon-385-off/)

**NVIDIA Jetson**
- Jetson AGX Thor Developer Kit: $3,499 (NVIDIA price to resellers; Newegg $3,499.99). It uses the Jetson T5000 module: up to 2,070 FP4 TFLOPS (sparse), 128 GB memory, configurable 40–130 W. NVIDIA claims 7.5x the AI compute and 3.5x the energy efficiency of AGX Orin. Some resellers charge much more (Waveshare $6,629). — [heise](https://heise.de/-10622015); [CNX Software](https://www.cnx-software.com/2025/08/19/3499-nvidia-jetson-agx-thor-developer-kit-2070-tops-jetson-t5000-som-for-robotics-and-edge-ai/?amp=1); [Newegg Jetson AGX Thor](https://newegg.com/p/N82E16813190035); [NVIDIA Jetson Thor](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/)
- Published diffusion numbers on Jetson AGX Thor (Antmicro, Kenning framework, Dec 22, 2025): **SDXL Base 1.0 used 12 GB RAM, took 15 s total inference, 0.3 s per iteration; FLUX.1 Schnell used 37 GB, took 96 s total, 1.92 s per iteration.** Steps, resolution, and runtime were not stated (ONNX Runtime per the search summary). In the same post, SAM 2.1 Hiera Tiny to Large took 3.8–4.2 s total and FastSAM 0.11 s. — [Antmicro blog](https://antmicro.com/blog/2025/12/testing-ai-models-on-jetson-thor-with-kenning)
- NVIDIA says software updates since launch have given Thor a 7x generative-AI throughput increase over Orin. This is a general claim, with no diffusion-specific latency. — [NVIDIA developer blog: Jetson Thor](https://developer.nvidia.com/blog/introducing-nvidia-jetson-thor-the-ultimate-platform-for-physical-ai/)
- Jetson AGX Orin 64GB Developer Kit: Newegg $1,999.00; SparkFun $1,999.95 (in stock); Stereolabs $2,199. It delivers up to 275 TOPS at 15–60 W. Jetson AI Lab reportedly cites 2.2 s for Stable Diffusion v1.5 on AGX Orin, while a forum user measured about 6.2 s at 20 steps. — [Newegg AGX Orin](https://www.newegg.com/nvidia-jetson-agx-orin-developer-kit-64gb-256-bit-lpddr5-204-8gb-s/p/N82E16813190036); [SparkFun AGX Orin](https://www.sparkfun.com/nvidia-jetson-agx-orin-64gb-developer-kit.html); [NVIDIA forum: SD v1.5 on AGX Orin](https://forums.developer.nvidia.com/t/how-to-run-stable-diffusion-v1-5-on-jetson-agx-orin/328860)

### Inferences
- Published Thor numbers (SDXL about 15 s per image) mean **Jetson is not a real-time diffusion platform**. It suits the pose and segmentation front end, or a "capture, then generate a still in seconds" try-on flow. A real-time or near-real-time generative try-on needs a desktop RTX GPU or a cloud or on-prem server GPU.
- Given the November 2026 pricing, the cost-effective commercial tier is a prebuilt RTX 5080 desktop (about $2.7k–$3.8k). An RTX 5090 tier (GPU alone about $6k+) suits only the "advanced" tier, or a central server that drives several mirrors.
- (Background knowledge, not re-verified this session:) the RTX 5090 has 32 GB of VRAM and the RTX 5080 16 GB. VRAM, more than TOPS, decides which diffusion try-on models fit. Verify on NVIDIA spec pages before finalizing.

### Gaps
- No current price data for the RTX 4070/4080/4090. The 40-series is probably sold out or available only second-hand, but no source confirmed this.
- No compact mini-PC with a discrete RTX 5080/5090 was priced (for example small-form-factor or MXM systems).
- No Jetson T4000 module price was captured.
- NVIDIA has published no SDXL or diffusion latency figure for Thor with stated steps and resolution.

---

## 4. Enclosure/kiosk housing, cooling, power, UPS

### Takeaway
Off-the-shelf 55" portrait floor kiosks (display not included) cost about $2,700–$3,800 from Peerless-AV and Chief. Peerless also sells a 55" portrait totem with a camera opening. A 1500 VA pure-sine-wave UPS (APC BR1500MS2, 900 W) costs about $300–$344, which roughly matches the load of an RTX 5080-class mirror.

### Cited Findings
- Peerless-AV KIPC2555 (55" portrait kiosk, lockable, steel, gloss black): SHI $2,763 (MSRP $4,113). — [SHI Peerless KIPC2555](https://www.shi.com/product/33791697/Peerless-AV-Portrait-Kiosk-KIPC2555)
- Peerless KIPC2555B (back-to-back, for two 55" displays): Full Compass $2,791.18 (list $4,189). — [Full Compass](https://fullcompass.com/prod/630248-peerless-kipc2555b-floorstanding-back-to-back-portrait-kiosk-for-two-55-displays-up-to-1-81-deep)
- Chief Impact LF55UBP (55" floor-standing portrait kiosk, keyed lock, up to 125 lb): CDW $3,332; Avendor $3,800.80 (regular $4,751). — [CDW Chief LF55UBP](https://cdw.com/product/chief-impact-portrait-50-screen-floor-standing-kiosk-black/7314787); [Avendor](https://www.avendor.com/products/chief-42-floor-standing-kiosk-portrait-55-black)
- Peerless sells a "Totem/Portrait Kiosk Enclosure with Camera for 55" displays" (SKU KIPC2555C), which suits a mirror build. Price was not captured. — [Adorama Peerless KIPC2555C](https://www.adorama.com/peerless-totem-portrait-kiosk-enclosure-camera-55-curve-displays/p/pekipc2555cs)
- APC Back-UPS Pro BR1500MS2 (1500 VA / 900 W, pure sine wave): Walmart $299.99; Zones $343.99. The cheaper BX1500M (1500 VA / 900 W) costs $189.99 at Walmart, but its waveform is stepped-approximation on battery. — [Walmart APC BR1500MS2](https://www.walmart.com/ip/APC-UPS-1500VA-900W-Sine-Wave-UPS-Battery-Backup-Black-BR1500MS2/306058241); [Zones](https://www.zones.com/site/product/index.html?id=53629722)

### Inferences
- Off-the-shelf signage kiosks are built for a display plus a media player, not a 360–575 W GPU. A mirror with an RTX GPU will probably need either (a) a separate PC in a ventilated back cabinet or stockroom, connected by HDMI/USB extenders, or (b) a custom enclosure with forced-air ventilation. A custom fabricated enclosure was not priced.
- A Jetson-based front end (40–130 W) fits much more easily inside a sealed kiosk than an RTX desktop.
- Size the UPS for the GPU's transient peaks (RTX 5090 transients about 650–740 W). A 1500 VA/900 W unit is adequate for a 5080 build plus a 55" display but marginal for a 5090 build. A 2200 VA+ unit would be prudent (not priced).

### Gaps
- No published cost for custom two-way-mirror kiosk fabrication (with integrated glass, camera bezel, and ventilation).
- No published cooling or ventilation specs for these kiosks with a GPU PC inside.
- No 2200 VA+ UPS price was captured.

---

## 5. Body tracking and segmentation: fps and licenses

### Takeaway
For commercial, closed-source products, the safe permissive choices are MediaPipe (Apache-2.0), RTMPose/RTMW/MMPose (Apache-2.0), DWPose (Apache-2.0), DensePose/Detectron2 (Apache-2.0), SAM 2/2.1 (Apache-2.0), EfficientTAM (Apache-2.0), and BodyPix/tfjs-models (Apache-2.0). **Meta Sapiens is CC-BY-NC-4.0 (non-commercial)**, and **Ultralytics YOLO (including YOLO-pose) is AGPL-3.0**, which requires releasing the whole application's source (network use included) unless you buy an Enterprise license.

### Cited Findings
- **MediaPipe** (Pose Landmarker, Selfie/Image Segmenter, Hands, Gesture Recognizer) is Apache License 2.0. — [MediaPipe LICENSE](https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE)
- MediaPipe Pose Landmarker comes in lite, full, and heavy variants. The detector input is 224x224 and the landmarker input 256x256 (float16). It outputs 33 landmarks per person (normalized plus 3D world coordinates) and an optional per-pixel person segmentation mask (`outputSegmentationMasks`, default false). `numPoses` defaults to 1. **The official page publishes no latency or fps benchmarks.** — [Google AI Edge: Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)
- **RTMPose (MMPose)** is Apache-2.0. Published speeds: RTMPose-m reaches 75.8% AP on COCO at **90+ FPS on an Intel i7-11700 CPU and 430+ FPS on a GTX 1660 Ti**; RTMPose-t 300+ CPU / 940+ GPU FPS; -s 200+/710+; -l 50+/280+. RTMPose-s runs at 70+ FPS on a Snapdragon 865. — [MMPose LICENSE](https://github.com/open-mmlab/mmpose/blob/main/LICENSE); [RTMPose README](https://github.com/open-mmlab/mmpose/blob/main/projects/rtmpose/README.md)
- **DWPose** (whole-body, used widely in diffusion pipelines) is Apache-2.0. — [DWPose LICENSE](https://github.com/IDEA-Research/DWPose/blob/onnx/LICENSE)
- **Meta Sapiens** (pose, body-part segmentation, depth, normals): the repo LICENSE is Creative Commons Attribution-NonCommercial 4.0, and the Hugging Face checkpoints (for example `facebook/sapiens-seg-1b`) are tagged `cc-by-nc-4.0`. **It is not licensed for commercial use.** — [Sapiens LICENSE](https://github.com/facebookresearch/sapiens/blob/main/LICENSE); [HF facebook/sapiens](https://huggingface.co/facebook/sapiens)
- **Ultralytics YOLO (YOLO-pose and segmentation)**: the repo LICENSE is GNU AGPL-3.0. Ultralytics says an Enterprise License is required to use YOLO without open-sourcing the whole project, covering internal tools and any commercial product or service. Models trained on your own data remain AGPL-3.0. Enterprise pricing is by quote. Roboflow is an authorized licensor (self-hosting needs its Enterprise add-on). — [Ultralytics LICENSE](https://github.com/ultralytics/ultralytics/blob/main/LICENSE); [Ultralytics licensing](https://www.ultralytics.com/license); [Roboflow: Ultralytics licensing](https://roboflow.com/ultralytics)
- **DensePose** (part of Detectron2) is Apache-2.0. — [Detectron2 LICENSE](https://github.com/facebookresearch/detectron2/blob/main/LICENSE)
- **SAM 2** is Apache-2.0, and the SAM 2.1 HF weights are tagged apache-2.0. Speeds measured on an A100 (original SAM 2 checkpoints): hiera_tiny 91.5 FPS, small 85.6, base_plus 64.8, large 39.7. — [SAM 2 LICENSE](https://github.com/facebookresearch/sam2/blob/main/LICENSE); [SAM 2 README](https://github.com/facebookresearch/sam2/blob/main/README.md); [HF sam2.1-hiera-large](https://huggingface.co/facebook/sam2.1-hiera-large)
- **EfficientTAM** is Apache-2.0 and runs at ">10 frames per second" with reasonable video segmentation quality on an iPhone 15. — [EfficientTAM LICENSE](https://github.com/yformer/EfficientTAM/blob/main/LICENSE); [EfficientTAM README](https://github.com/yformer/EfficientTAM)
- **BodyPix** (tfjs-models) is Apache-2.0. — [tfjs-models LICENSE](https://github.com/tensorflow/tfjs-models/blob/master/LICENSE)
- On Jetson AGX Thor (Antmicro), SAM 2.1 Hiera Tiny took 3.82 s "total inference time" and FastSAM 0.11 s. This likely includes setup, so it is not a per-frame fps figure. — [Antmicro](https://antmicro.com/blog/2025/12/testing-ai-models-on-jetson-thor-with-kenning)

### Inferences
- Recommended commercial stack: MediaPipe Pose Landmarker (CPU or browser, prototype tier) → RTMPose/RTMW or DWPose via ONNX/TensorRT (commercial tier) for whole-body keypoints → SAM 2.1 tiny or EfficientTAM for person/garment masks and tracking. All of these are Apache-2.0.
- Avoid Sapiens in production unless Meta grants a commercial license. Avoid Ultralytics unless you budget for an Enterprise license or are willing to open-source the whole mirror application under AGPL. AGPL's network clause matters for a kiosk that serves its UI over a network.
- Apache-2.0 still requires keeping NOTICE and attribution files. Check training-data terms separately: some checkpoints are trained on datasets with research-only terms (see section 6, SCHP).

### Gaps
- No published fps for RTMW (whole-body) or YOLO-pose was captured in this session.
- No official MediaPipe Pose or Selfie Segmentation fps benchmarks for CPU or GPU (the docs page lists none).
- No published DensePose fps.

---

## 6. Streaming/app stack, gestures, QR pairing, Arabic RTL, catalog DB, garment background removal and parsing

### Takeaway
The transport and app layer is almost entirely permissively licensed: aiortc (BSD), LiveKit (Apache-2.0), mediasoup (ISC), FastAPI (MIT), Electron (MIT), Next.js (MIT), and DeepStream (free NVIDIA EULA with deployment terms). The garment-preparation models carry the license traps: **BiRefNet is MIT (safe)**, while **RMBG-2.0 is CC BY-NC 4.0 (commercial use requires a BRIA agreement)**. **SegFormer, including the popular `segformer_b2_clothes`, falls under NVIDIA's non-commercial Source Code License**, and SCHP code is MIT but its checkpoints are trained on research datasets.

### Cited Findings
**Streaming and app**
- aiortc (Python WebRTC) has a BSD-style license. — [aiortc LICENSE](https://github.com/aiortc/aiortc/blob/main/LICENSE)
- LiveKit server is Apache-2.0. — [LiveKit LICENSE](https://github.com/livekit/livekit/blob/master/LICENSE)
- mediasoup is ISC. — [mediasoup LICENSE](https://github.com/versatica/mediasoup/blob/v3/LICENSE)
- FastAPI is MIT. — [FastAPI LICENSE](https://github.com/fastapi/fastapi/blob/master/LICENSE)
- Electron is MIT. — [Electron LICENSE](https://github.com/electron/electron/blob/main/LICENSE)
- Next.js is MIT. — [Next.js license](https://github.com/vercel/next.js/blob/canary/license.md)
- GStreamer core libraries are LGPL. — [GStreamer licensing FAQ](https://gstreamer.freedesktop.org/documentation/frequently-asked-questions/licensing.html)
- NVIDIA DeepStream SDK: governed by the DeepStream SDK EULA (shipped as LicenseAgreement.pdf). The NGC containers have a separate license that grants redistribution rights. Bundled TAO pretrained models fall under the NVIDIA AI Product License, and forum guidance says some pretrained models (for example PeopleNet) cannot be sold commercially. Safety-critical use needs a separate agreement. No official NVIDIA page states plainly that it is "free for commercial use"; that claim comes from forum posts. — [NGC DeepStream collection](https://catalog.ngc.nvidia.com/orgs/nvidia/collections/deepstream_sdk); [NVIDIA forum: DeepStream commercial licensing](https://forums.developer.nvidia.com/t/understanding-deepstream-sdk-commercial-licensing/277386)
- Gestures: MediaPipe's Gesture Recognizer and Hand Landmarker are part of the Apache-2.0 MediaPipe repo. — [MediaPipe Gesture Recognizer docs](https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer); [MediaPipe LICENSE](https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE)
- Arabic RTL (W3C guidance): set `dir="rtl"` (and `lang="ar"`) on the `<html>` element, because language does not set direction. Apply base direction in markup, not CSS. Use `dir="auto"` and `<bdi>` for user or product text of unknown direction. Use CSS logical properties (`margin-inline-start`, `text-align: start`) so layouts mirror automatically. — [W3C: Structural markup and right-to-left text in HTML](https://www.w3.org/International/questions/qa-html-dir)
- PostgreSQL uses the PostgreSQL License (a liberal open-source license). — [PostgreSQL licence](https://www.postgresql.org/about/licence/)

**Garment background removal and parsing**
- **BiRefNet** is MIT (repo LICENSE, and the HF `ZhengPeng7/BiRefNet` weights are tagged MIT). The standard BiRefNet runs at **17 FPS at 1024x1024 using 3.45 GB VRAM on a single RTX 4090 (FP16)**. The repo's reference table gives 57.7 ms FP16 and 95.8 ms FP32 on a 4090. — [BiRefNet LICENSE](https://github.com/ZhengPeng7/BiRefNet/blob/main/LICENSE); [BiRefNet README](https://github.com/ZhengPeng7/BiRefNet); [HF ZhengPeng7/BiRefNet](https://huggingface.co/ZhengPeng7/BiRefNet)
- **BRIA RMBG-2.0** (built on the BiRefNet architecture with BRIA's proprietary data) is released under **CC BY-NC 4.0 for non-commercial use**. The HF weights are gated (license "bria-rmbg-2.0"), and commercial use requires a commercial agreement with BRIA (paid self-hosted license or API). RMBG-1.4 is also tagged `license: other` (BRIA license). — [Bria RMBG-2.0 GitHub](https://github.com/Bria-AI/RMBG-2.0); [HF briaai/RMBG-2.0](https://huggingface.co/briaai/RMBG-2.0)
- **SCHP (Self-Correction Human Parsing)** code is MIT. Pretrained checkpoints are provided for LIP (20 labels, including upper-clothes, dress, coat, pants, skirt, and so on; 59.36% mIoU), ATR (18 labels, fashion-focused; 82.29% mIoU), and Pascal-Person-Part. — [SCHP LICENSE](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing/blob/master/LICENSE); [SCHP README](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing)
- **SegFormer (NVlabs)** is under the NVIDIA Source Code License: the work may be used "non-commercially," defined as "for research or evaluation purposes only." — [NVlabs SegFormer LICENSE](https://github.com/NVlabs/SegFormer/blob/master/LICENSE)
- **`mattmdjaga/segformer_b2_clothes`** (SegFormer-B2 fine-tuned on ATR for clothes segmentation) has HF license "other", and its model card points to the NVlabs SegFormer LICENSE, so it is **non-commercial**. — [HF segformer_b2_clothes](https://huggingface.co/mattmdjaga/segformer_b2_clothes)
- **Sapiens body-part segmentation** is CC-BY-NC-4.0 (see section 5). — [HF facebook/sapiens-seg-1b](https://huggingface.co/facebook/sapiens-seg-1b)

### Inferences
- Suggested architecture: a local Python service (FastAPI + aiortc, or a GStreamer/DeepStream pipeline on Jetson) handles camera capture and inference. An Electron or Chromium kiosk-mode shell runs a React/Next.js UI (`dir="rtl"`, logical CSS) on the mirror. LiveKit or mediasoup is needed only to stream the mirror view to phones or remote GPUs. A plain WebRTC peer (aiortc) is enough for single-device use.
- QR pairing pattern (design inference, not sourced): the mirror shows a QR code holding a short-lived, single-use session token (URL plus nonce). The phone opens a web page bound to that session over WebSocket/WebRTC, so the shopper can browse the catalog, save looks, or receive the result image. This avoids typing on the mirror and gives a consent step on the user's own device.
- For a commercial garment-ingest pipeline, use BiRefNet (MIT) for background removal. For garment parsing, either license SCHP-style checkpoints carefully (check LIP/ATR dataset terms), train your own SegFormer-architecture model using the Apache-2.0 Hugging Face Transformers implementation with your own data (the license of the NVlabs reference code and checkpoints would not then apply to your weights, but get legal review), or use SAM 2.1 with point or box prompts (Apache-2.0).
- GStreamer's LGPL is usually compatible with closed-source apps if you link dynamically. Some plugins (for example x264 in "ugly") are GPL. Audit the plugin set.

### Gaps
- License terms of the LIP/ATR datasets that SCHP and segformer_b2_clothes were trained on were not verified.
- The exact DeepStream EULA text for the current version (for example 9.x) was not read directly.
- No published latency comparison of aiortc vs. LiveKit vs. mediasoup for local kiosk loopback.

---

## 7. Privacy: kiosk best practices and laws (GDPR, Saudi PDPL, UAE PDPL, Yemen)

### Takeaway
Camera images of a shopper are personal data everywhere. They become "biometric/sensitive" data when processed to uniquely identify a person (GDPR Art. 9), and Saudi PDPL lists biometric data as sensitive. **Yemen has no comprehensive personal-data-protection law**; privacy is scattered across the constitution, the penal code, telecom law, and a 2012 access-to-information law. The UAE PDPL (Decree-Law 45/2021) is in force, but its executive regulations were still not issued as of mid-2026. Privacy by design suits all three markets: on-device processing, no image storage by default, no face recognition, and explicit opt-in for saving or sharing.

### Cited Findings
- **GDPR Art. 9(1)** prohibits processing "biometric data for the purpose of uniquely identifying a natural person" unless an exception applies. Art. 9(2)(a) allows it with "explicit consent … for one or more specified purposes" (unless member-state law prevents consent lifting the ban). — [GDPR Art. 9](https://gdpr-info.eu/art-9-gdpr/)
- GDPR Art. 4(14) defines biometric data as personal data from specific technical processing of physical characteristics that "allow or confirm the unique identification" of a person. Art. 25 requires data protection by design and by default. — [GDPR Art. 4](https://gdpr-info.eu/art-4-gdpr/); [GDPR Art. 25](https://gdpr-info.eu/art-25-gdpr/)
- **Saudi PDPL**: biometric and genetic data are "sensitive data". There is no separate legal-basis requirement as in GDPR, but extra safeguards apply. The maximum general fine is SAR 5 million. Disclosing sensitive data with intent to harm is a criminal offence (up to 2 years' prison and/or up to SAR 3 million). SDAIA is the regulator. The law came into force on 14 Sep 2023 and has been fully enforced since 14 Sep 2024. — [Chambers Data Protection & Privacy 2026: Saudi Arabia](https://practiceguides.chambers.com/practice-guides/data-protection-privacy-2026/saudi-arabia); [DLA Piper: Saudi Arabia](https://www.dlapiperdataprotection.com/index.html?c=SA&t=law)
- Saudi PDPL proposed amendments: SDAIA opened a public consultation (reported 6 Oct 2026) on amendments to the Implementing Regulations, including mandatory DPIAs for processing sensitive personal data. **Whether they have been finalized is unconfirmed.** — [Akin Gump](https://www.akingump.com/print/v2/content/1137625/saudi-data-and-ai-authority-proposes-amendments-to-implementing-regulations-of-the-pdpl-10-key-proposed-changes.pdf)
- **UAE PDPL** (Federal Decree-Law No. 45 of 2021): in effect since 2 Jan 2022. The definition of personal data expressly covers a person's picture and voice, and the law treats biometric data alongside sensitive data. It does not apply in the DIFC or ADGM, which have their own regimes. The UAE Data Office was set up by Decree-Law 44/2021. — [Clyde & Co](https://www.clydeco.com/en/insights/2021/11/uae-issues-landmark-personal-data-protection-law); [UAE legislation portal (law text)](https://uaelegislation.gov.ae/en/legislations/1972/download)
- UAE PDPL executive regulations: **still not issued as of mid-2026**, per Chambers 2026 and Morgan Lewis (June 2026). Morgan Lewis expects the newly created federal AI and data authority to finalize them. Marketing pages claiming they were "issued in 2026" have no traceable publication. — [Morgan Lewis (June 2026)](https://www.morganlewis.com/pubs/2026/06/uae-establishes-federal-authority-for-artificial-intelligence-and-data); [DLA Piper: UAE](https://www.dlapiperdataprotection.com/?t=law&c=AE)
- **Yemen**: no comprehensive, standalone personal-data-protection law was found. Privacy is spread across the Constitution, the Penal Code (Law No. 12 of 1994, which criminalizes unauthorized access to private communications), the Telecommunications Law (arts. 15–18), and Law No. 13 of 2012 on the Right of Access to Information. A 2020 government information-security policy applies to public bodies, and a National Cybersecurity Strategy was approved in January 2023. One low-quality site refers to a "Yemeni Data Protection Law" but cites no statute. — [WIPO Lex: Yemen Law No. 13 of 2012](https://www.wipo.int/wipolex/en/legislation/details/20003); [SAMRL privacy & data protection report (PDF)](https://samrl.org/pdf/Privicy_data_protection_En.pdf); [DataGuidance: Yemen](https://www.dataguidance.com/jurisdiction/yemen)

### Inferences
- Design principles for a store mirror (consistent with GDPR Art. 25 and the sensitive-data regimes above):
  1. Process camera frames in RAM on-device only. Never write raw frames to disk, and never send them to the cloud by default.
  2. Do not do face recognition or persistent identity. Pose and segmentation keypoints used only for rendering are not used to identify anyone, which keeps processing outside GDPR Art. 9's "uniquely identifying" purpose (legal review still advised).
  3. Purge session data automatically when the shopper walks away, on a timeout, or at the end of the session.
  4. Use explicit opt-in (preferably on the shopper's own phone through QR) before saving or sharing any try-on image, and auto-delete shared images after a short, stated retention period.
  5. Post visible signage or a notice that the camera is active.
  6. Encrypt and lock down any logs (no images in logs).
  7. Complete a DPIA before deployment in KSA, which is likely mandatory if the proposed amendments pass, and in the EU.
- For a Yemen deployment there is no specific data-protection regulator. Following Saudi PDPL or GDPR-grade practice is still advisable for reputation and for any cross-border cloud processing.

### Gaps
- No Yemen-specific regulator guidance on CCTV or retail cameras was found. The Chambers 2025 guide that may cover Yemen was not read in full.
- The status of the Saudi PDPL amendments after the October 2026 consultation is unconfirmed.
- Whether the UAE executive regulations were issued between July and December 2026 is unconfirmed.

---

## 8. Electricity consumption estimate for a full mirror unit

### Takeaway
Based on component specs, a 55" commercial mirror with an RTX 5080 PC draws roughly 250–600 W (idle to peak), about 3–6 kWh per 12-hour day. An advanced unit with a 65–75" display and RTX 5090 peaks at roughly 0.9–1.0 kW. A Jetson-based unit runs at about 150–250 W.

### Cited Findings (component inputs)
- Samsung QM55C display: 102 W on-mode (EU label); CDW lists 154 W operational. — [manuals.plus QM55C information sheet](https://manuals.plus/m/92c7d422319ca2df8e709c34332d68f9d086fee60b9783904e9dd7d5720c820f); [CDW QM55C](https://cdw.com/product/samsung-55-4k-uhd-commercial-display/7506872)
- RTX 5080: 360 W TGP (850 W PSU recommended). RTX 5090: 575 W TGP (1,000 W PSU recommended; transients about 650–740 W). — [Corsair](https://www.corsair.com/ca/en/explorer/diy-builder/power-supply-units/best-psu-for-rtx-5080/); [Seasonic](https://www.seasonic.com/insights/how-to-calculate-psu-power-for-rtx-5090-gpus/)
- Jetson AGX Thor: 40–130 W configurable. Jetson AGX Orin: 15–60 W. — [CNX Software](https://www.cnx-software.com/2025/08/19/3499-nvidia-jetson-agx-thor-developer-kit-2070-tops-jetson-t5000-som-for-robotics-and-edge-ai/?amp=1); [NVIDIA Jetson Orin](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/)
- Femto Bolt 4.3–4.7 W; Gemini 335 under 3 W average (under 6.5 W peak). — [Orbbec Femto Bolt store](https://store.orbbec.com/products/femto-bolt); [Orbbec Gemini 335 store](https://store.orbbec.com/products/gemini-335)

### Inferences (estimates, not measured)
| Tier | Components | Est. idle | Est. peak (inference) | Notes |
|---|---|---|---|---|
| Prototype | Laptop with RTX laptop GPU + USB webcam + laptop screen | ~30–60 W | ~150–250 W | Laptop figures are assumptions; no source captured |
| Commercial (RTX) | QM55C (~102–154 W) + RTX 5080 PC (GPU 360 W TGP; CPU/board/RAM assumed ~100–150 W) + depth camera (~5 W) + IR frame (~5 W, assumed) | ~200–280 W | ~550–650 W | Size the UPS at ≥1500 VA / 900 W |
| Commercial (Jetson) | QM55C + Jetson AGX Thor (40–130 W) + camera | ~150 W | ~250–300 W | Diffusion not real-time on Thor |
| Advanced | 65–75" display (power unconfirmed, assume ~150–250 W) + RTX 5090 PC (575 W TGP + ~150 W rest) + depth camera | ~300–400 W | ~900–1,000 W (transients higher) | Needs ≥2,200 VA UPS and dedicated ventilation |
- Daily energy example (inference): commercial RTX unit averaging ~400 W for 12 h ≈ 4.8 kWh/day ≈ 144 kWh/month. Multiply by the local tariff.

### Gaps
- No measured whole-system wall-power data for any try-on mirror product.
- No official power figures for the 65"/75" QMC displays or for IR touch frames.
- CPU and platform power for the prebuilt RTX 5080/5090 systems is assumed, not sourced.
