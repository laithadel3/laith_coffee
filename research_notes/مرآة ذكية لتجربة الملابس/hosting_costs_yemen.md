# GPU Hosting Options, Costs and Accessibility from Yemen for a Real-Time AI Video Try-On Mirror (observed 2026-12-01)

Method note: all prices were observed on **2026-12-01** unless another date is given. Live machine-readable sources were queried directly where possible: the Vast.ai public offers API (`console.vast.ai/api/v0/bundles`), the AWS public on-demand price maps (`b0.p.awsstatic.com/.../ec2-ondemand-without-sec-sel/...`), the AWS spot feed (`website.spot.ec2.aws.a2z.com/spot.js`) and the Azure Retail Prices API (`prices.azure.com/api/retail/prices`). Google Cloud prices come from the third-party mirror gcloud-compute.com, which was last updated 2026-11-29, because Google's own pricing page did not render for the fetch tool. On 2026-12-01 every cited URL was checked with curl. Most returned HTTP 200. Where a site returned 403 to the automated check (bot protection: guru3d, neowin, petapixel, fastcompany, newarab, notebookcheck, bakermckenzie, climatechangenews, github), the note says so, and the content comes from search-result extracts.

## Q1. Hourly GPU prices by provider (on-demand, spot/interruptible, reserved)

### Takeaway
For a single real-time stream, the cheapest suitable GPUs are consumer and prosumer cards on marketplaces: RTX 4090 at about $0.34–0.89/h on RunPod and a median of about $0.47/h on Vast.ai, and RTX 5090 at about $0.69–1.39/h on RunPod and a median of about $0.64/h on Vast.ai. Hyperscalers cost 2–5x more per GPU-hour. Their nearest regions have GPUs, but only a few types: AWS UAE has L4/A10G/L40S, GCP Dammam has L4, and Azure UAE North has A10 and H100.

### Cited Findings
**RunPod (pods, per hour; per-second billing; no spot tier)** — [runpod.io/pricing](https://www.runpod.io/pricing), observed 2026-12-01
- Secure Cloud / Community Cloud / Serverless per hour: RTX 4090 $0.89 / $0.34 / $1.34; RTX 5090 $1.39 / $0.69 / $1.89; L4 $0.69 / $0.44 / $0.75 (group rate); L40S $1.09 / $0.79 / $1.89 (group rate); RTX 6000 Ada $1.09 / $0.74; RTX PRO 6000 $2.69 / $1.69 / $3.69; **RTX PRO 6000 MIG 24GB slice $0.69 / $0.50**; **PRO 6000 MIG 48GB slice $1.39 / $1.00**; RTX A6000 $0.69 / $0.33; RTX 3090 $0.50 / $0.22; A100 PCIe $2.09 / $1.19; A100 SXM $2.19 / $1.39; H100 PCIe $2.89 / $1.99; H100 SXM $4.39 / $2.69; H200 $5.29 / $3.59; B200 $8.99 / $5.98 — [RunPod pricing](https://www.runpod.io/pricing)
- RunPod states it has no spot tier ("Runpod sells on-demand pods, billed per second"). Reservations and Reserved Clusters (1 to 12+ months) are "contact sales", with no published discount — [RunPod pricing](https://www.runpod.io/pricing)
- Caveat: the fetch tool read the Community Cloud figures from the page's structured data. The Secure Cloud figures are the displayed prices — [RunPod pricing](https://www.runpod.io/pricing)

**Vast.ai (live marketplace, single-GPU offers, total $/h incl. default storage; queried via public API 2026-12-01)** — [Vast.ai pricing](https://vast.ai/pricing) (live API backing the console)
- On-demand (min / median / max, number of offers returned): RTX 4090 $0.068 / **$0.473** / $1.604 (n=64, capped); RTX 5090 $0.389 / **$0.642** / $1.367 (n=64, capped); RTX 3090 $0.101 / $0.216 / $1.737 (n=60); L4 $0.104 / $0.294 / $0.944 (n=12); L40S $0.601 / $0.801 / $0.870 (n=13); RTX 6000 Ada $0.539 / $0.663 / $0.804 (n=6); RTX PRO 6000 WS $0.869 / **$1.524** / $2.404 (n=35); RTX PRO 6000 Server $1.202 / $1.602 / $2.273 (n=25); A100 PCIe $0.348 / $0.666 / $1.462 (n=20); A100 SXM4 $0.430 / $0.802 / $1.338 (n=18); H100 PCIe $2.315 / $2.602 / $2.847 (n=5); H100 SXM $2.017 / $4.403 / $4.766 (n=4) — Vast.ai public API (`console.vast.ai/api/v0/bundles/`, type=on-demand). Note: the bare endpoint returns 403 without a query; with a query it returned data.
- Interruptible (minimum bid; min / median): RTX 4090 $0.053 / $0.340; RTX 5090 $0.270 / $0.513; L4 $0.028 / $0.202; L40S $0.267 / $0.533; RTX PRO 6000 WS $0.507 / $0.987; A100 SXM4 $0.200 / $0.333; H100 SXM $0.653 / $0.827 — Vast.ai public API (type=bid)
- Vast.ai describes three tiers: on-demand ("Guaranteed uptime"), interruptible ("50%+ cheaper… may be reclaimed") and reserved ("Up to 50% Off", 1/3/6-month terms) — [Vast.ai pricing](https://vast.ai/pricing)
- Host geography in the returned samples: mostly US, CZ, CA, CN, KR, TW, JP and EU. The only Middle East-adjacent hosts seen were Türkiye (L40S, RTX 6000 Ada), plus one Israel host offering a GB10. No Gulf hosts were seen — Vast.ai public API

**Modal (serverless, per-second; GPU price only, plus CPU/RAM)** — [modal.com/pricing](https://modal.com/pricing)
- Per second (per hour equivalent): T4 $0.000150 ($0.54/h); L4 $0.000206 ($0.74/h); A10 $0.000275 ($0.99/h); L40S $0.000553 ($1.99/h); A100 40GB $0.000608 ($2.19/h); A100 80GB $0.000747 ($2.69/h); RTX PRO 6000 $0.000942 ($3.39/h); H100 $0.001192 ($4.29/h); H200 $0.001386; B200 $0.002081 — [Modal pricing](https://modal.com/pricing)
- CPU $0.0000131 per physical core-second; memory $0.00000222 per GiB-second; egress $0.04/GiB; Starter plan $0 with $30/month free credits; Team plan $250/month with $100 credits; region selection costs 1.15–1.75x base prices; the page also lists a "non-preemptible" 3x multiplier — [Modal pricing](https://modal.com/pricing)

**Hugging Face** — [huggingface.co/pricing](https://huggingface.co/pricing)
- Spaces GPU: T4 small $0.40/h; T4 medium $0.60/h; 1x L4 $0.80/h; 1x L40S $1.80/h; A10G small $1.00/h; A10G large $1.50/h; A100 80GB $2.50/h. No H100 is listed — [HF pricing](https://huggingface.co/pricing)
- Inference Endpoints (AWS only for GPUs): L4 $0.80/h; L40S $1.80/h; A100 80GB $2.50/h. The page lists no GCP or Azure GPU endpoints and gives no regions — [HF pricing](https://huggingface.co/pricing)

**AWS EC2 (Linux on-demand, per instance-hour, from AWS public price maps, 2026-12-01)** — [AWS EC2 pricing](https://aws.amazon.com/ec2/pricing/on-demand/) (data source: `b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/<region>/Linux/index.json`)
- **Middle East (UAE, me-central-1):** g5.xlarge (1x A10G) $1.234; g6.xlarge (1x L4) $0.9882; g6.2xlarge $1.2004; g6e.xlarge (1x L40S) $2.283; g6e.2xlarge $2.7505; p5en.48xlarge (8x H200) $75.955. No g4dn, p4d or p5 is listed there.
- **Middle East (Bahrain, me-south-1):** only g4dn.xlarge (1x T4) $0.645 among the GPU types checked.
- **EU (Frankfurt):** g4dn.xlarge $0.658; g5.xlarge $1.258; g6.xlarge $1.0064; g6e.xlarge $2.327; g6f.xlarge (fractional L4) $0.297; gr6.4xlarge $1.9248; g7e.2xlarge (RTX PRO 6000 Blackwell class) $5.7192; p4d.24xlarge (8x A100) $27.433; p5.4xlarge (1x H100) $8.60; p5.48xlarge (8x H100) $68.80.
- **US East (N. Virginia):** g4dn.xlarge $0.526; g5.xlarge $1.006; g6.xlarge $0.8048; g6e.xlarge $1.861; g6f.large $0.202; g7e.2xlarge $3.3631; p4d.24xlarge $21.958; p5.4xlarge $6.88; p5.48xlarge $55.04; p6-b200.48xlarge $113.93.
- **AWS spot (from the feed behind AWS's Spot pricing page, 2026-12-01):** me-central-1 g5.xlarge $0.5008; me-south-1 g4dn.xlarge $0.1575; eu-central-1 g5.xlarge $0.526; us-east-1 g5.xlarge $0.5006; us-east-1 g6.xlarge $0.105 (an unusually deep discount, so treat it with caution); us-east-1 p5.48xlarge $57.76 — [AWS spot feed](https://website.spot.ec2.aws.a2z.com/spot.js)
- AWS reserved/Savings Plan prices: the public RI price-map paths returned 404, so these are **unconfirmed**.

**Google Cloud (Compute Engine; machine-type price including the GPU; from gcloud-compute.com, last updated 2026-11-29)**
- g2-standard-4 (1x L4): us-central1 on-demand $0.7068, spot $0.4230, 1-yr CUD ≈$0.4453, 3-yr CUD ≈$0.3181. europe-west4 $0.7429 / spot $0.4457. europe-west3 (Frankfurt) $0.8330 / spot $0.4998. **me-central2 (Dammam, Saudi Arabia) on-demand $1.1309, spot $0.6782, 1-yr CUD ≈$0.7125, 3-yr CUD ≈$0.5089** (CUD hourly figures were derived from monthly totals ÷ 730). No g2 listing appears for me-central1 (Doha) or me-west1 (Tel Aviv) — [gcloud-compute.com g2-standard-4](https://gcloud-compute.com/g2-standard-4.html)
- a2-ultragpu-1g (1x A100 80GB): us-central1 $5.0688 on-demand, $3.0411 spot. europe-west4 $5.5809 / $3.0653. No Middle East listing. The page's CUD figures equalled on-demand, which looks like a data error, so CUD is **unconfirmed** — [gcloud-compute.com a2-ultragpu-1g](https://gcloud-compute.com/a2-ultragpu-1g.html)
- a3-highgpu-1g (1x H100 80GB): us-central1 $11.0612 on-demand, $6.5876 spot, 1-yr CUD $5,601.26/month, 3-yr CUD $3,546.37/month. europe-west3 $13.0539. No Middle East listing — [gcloud-compute.com a3-highgpu-1g](https://gcloud-compute.com/a3-highgpu-1g.html)
- Google's official page ([cloud.google.com/compute/gpus-pricing](https://cloud.google.com/compute/gpus-pricing)) could not be parsed by the fetch tool (content truncated). The gcloud-compute.com figures should be re-checked in the GCP console.

**Microsoft Azure (Azure Retail Prices API, Linux, 2026-12-01)** — [Azure Retail Prices API](https://prices.azure.com/api/retail/prices)
- **UAE North:** NV36ads A10 v5 (1x full A10, 36 vCPU) $4.576/h, spot $0.8456/h, 1-yr RI $25,655 (≈$2.93/h), 3-yr RI $52,913 (≈$2.01/h). NC40ads H100 v5 (1x H100 NVL) $9.98/h, spot $1.8443/h, 1-yr RI $65,569 (≈$7.49/h), 3-yr RI $144,251 (≈$5.49/h). ND96isr H100 v5 (8x H100) $140.598/h. NC4as T4 v3 and NC24ads A100 v4 returned no UAE North prices.
- **Qatar Central:** NV36ads A10 v5 $4.576/h (same as UAE North). No H100/A100/T4 prices were returned.
- **West Europe:** NC4as T4 v3 $0.658/h; NC8ads A10 v4 $1.43/h (spot $0.2643); NV36ads A10 v5 $4.16/h; NC24ads A100 v4 $4.775/h (spot $0.9703); NC40ads H100 v5 $9.08/h.
- **East US:** NC4as T4 v3 $0.526/h (spot $0.1804; 1-yr RI ≈$0.31/h; 3-yr ≈$0.20/h); NC24ads A100 v4 $3.673/h (spot $0.6788; 1-yr RI $21,033 ≈$2.40/h; 3-yr RI $35,821 ≈$1.36/h); NC40ads H100 v5 $6.98/h.

**Alibaba Cloud (international)**
- ecs.gn7i-c8g1.2xlarge (1x A10 24GB, 8 vCPU, 30 GiB): on-demand $2.344/h US-Virginia, $2.618/h Singapore, $2.863/h Frankfurt; spot $0.82–1.00/h; mainland China $1.268–1.409/h. The aggregator listed **no Dubai (me-east-1) or Riyadh (me-central-1) price** for this type (observed 2026-12-01T08:46) — [sparecores.com](https://sparecores.com/server/alicloud/ecs.gn7i-c8g1.2xlarge)
- Alibaba's own international pricing calculator was not checked, because it is JS-rendered. Treat these as third-party mirrored figures.

### Inferences
- The cheapest always-on single GPU with enough performance for real-time diffusion is a marketplace RTX 4090 or 5090: RunPod Community $0.34/$0.69, Vast.ai median $0.47/$0.64. Hyperscaler L4 in the Gulf costs $0.99 (AWS UAE) or $1.13 (GCP Dammam). An L4 is much slower than a 4090 (general knowledge, not measured here), so it may not sustain real-time try-on.
- Among in-region (Gulf) options, AWS UAE (L4/A10G/L40S) and GCP Dammam (L4) are the only confirmed per-GPU instance types that are practical for this use. Azure UAE North's A10 offering is a large 36-vCPU VM and is expensive.

### Gaps
- AWS 1-yr/3-yr Savings Plan/RI prices for g5/g6/g6e in UAE: unconfirmed (the price-map path returned 404).
- GCP official numbers for L4/A100/H100 in me-central2, and whether A100/H100 exist in any Middle East GCP region: unconfirmed. The third-party mirror shows none.
- Alibaba Cloud GPU availability and prices in the Dubai/Riyadh regions: unconfirmed.
- Vast.ai API returns at most 64 offers per query, so the 4090/5090 medians cover a sample, not the full market.

## Q2. Is Yemen allowed by each provider? (Sanctions status and terms of service)

### Takeaway
Yemen is **not** a comprehensively embargoed jurisdiction under US OFAC rules. US sanctions target Ansarallah (the Houthis), re-designated as an FTO effective 2025-03-05, and listed persons, not Yemen as a whole. None of the ToS checked (RunPod, Vast.ai, Modal, Hugging Face) names Yemen as an embargoed country. Microsoft explicitly lists Yemen as a country where new customers can buy Azure directly (billed in USD). However, any customer or entity linked to Ansarallah or SDN-listed parties is barred everywhere, and a provider's actual risk-based acceptance of Yemeni cards or addresses is not published by any of them.

### Cited Findings
- OFAC's sanctions-programs table lists a "Yemen-related Sanctions" program (last updated Nov 18, 2021) alongside Counter Terrorism and other programs. The page does not describe it as comprehensive — [OFAC Sanctions Programs](https://ofac.treasury.gov/sanctions-programs-and-country-information)
- The State Department re-designated Ansarallah as a Foreign Terrorist Organization on March 4, 2025, effective on Federal Register publication on March 5, 2025 — [Federal Register 2025-03629](https://www.federalregister.gov/documents/2025/03/05/2025-03629/foreign-terrorist-organization-designation-of-ansarallah); [WUSF/NPR](https://www.wusf.org/2025-03-04/trump-administration-again-labels-the-houthis-a-foreign-terrorist-organization)
- On March 5, 2025, OFAC changed Ansarallah's SDN tag from [SDGT] to [FTO] [SDGT]. It issued or amended GLs 22A, 23A ("Telecommunications, Mail, and Certain Internet-Based Communications"), 24A (personal remittances), 25A, 26A and 28A, plus FAQ 1219 — [OFAC Recent Actions 2025-03-05](https://ofac.treasury.gov/recent-actions/20250305)
- Per a secondary summary of the March 2025 changes, GL 23A now covers telecom transactions involving Ansarallah only "within" Yemen, no longer "to or from" Yemen. Earlier OFAC guidance states Yemen is not subject to jurisdiction-based sanctions — search extract of OFAC documents, e.g. [OFAC FAQ 1219](https://ofac.treasury.gov/faqs/1219); [Baker McKenzie Sanctions News](https://sanctionsnews.bakermckenzie.com/us-redesignates-ansarallah-as-a-foreign-terrorist-organization) (403 to automated check)
- **RunPod** ToS (Last Updated March 24, 2026): "Embargoed Countries" are "Cuba, Iran, North Korea, Syria, and the Crimea, so-called Donetsk People's Republic, and so-called Luhansk People's Republic regions of Ukraine", plus a restriction on the Government of Venezuela. **Yemen is not mentioned.** Users must not be on US or other prohibited-party lists — [RunPod Terms](https://www.runpod.io/legal/terms-of-service)
- **Vast.ai** Terms (Version Date: September 1, 2026): prohibits users "located in, organized under the laws of, or ordinarily resident in Cuba, Iran, North Korea, Syria, or the Crimea, Donetsk, Luhansk, Kherson or Zaporizhzhia regions of Ukraine" or "any other region subject to comprehensive U.S. embargo". It also bars SDN-listed parties. **Yemen is not mentioned** — [Vast.ai Terms](https://vast.ai/terms)
- **Modal** Terms (effective May 2026): only a general clause ("comply with all applicable laws… including without limitation export control laws"). No country list; Yemen not mentioned — [Modal Terms](https://modal.com/legal/terms)
- **Hugging Face** ToS (effective Sept 15, 2022): Services "may be subject to export control and sanctions laws of the U.S." No country list; Yemen not mentioned — [HF Terms](https://huggingface.co/terms-of-service)
- **Microsoft Azure:** the MCA FAQ (updated 2026-11-26) lists **Yemen** among the countries where "new customer[s] purchasing Azure services directly from Azure.com" can sign the Microsoft Customer Agreement, with billing currency "Yemen | US Dollar ($)". Saudi Arabia, UAE, Oman, Qatar, Bahrain and Kuwait are also listed — [Microsoft Learn MCA FAQ](https://learn.microsoft.com/en-us/azure/cost-management-billing/microsoft-customer-agreement/microsoft-customer-agreement-faq)
- **Google Cloud:** Google's "Regional Modifications" terms group Yemen with other MENA countries under a regional governing-law clause for customers whose billing address is in that region. This implies Yemen billing addresses are contemplated, but it is not an explicit availability statement — [Google Cloud Regional Modifications](https://cloud.google.com/terms/regional-modifications). Google's Cloud Billing currency page does not list Yemen (nor Saudi Arabia, UAE or Oman). For unlisted countries it says charges may be in USD, and it names Russia as the only explicit sign-up pause — [Google Cloud Billing currency](https://docs.cloud.google.com/billing/docs/resources/currency)
- Google's **GDC air-gapped hardware** restricted-destination list includes Yemen (export licensing for physical appliances, dated May 2025). This does not cover ordinary cloud services — [Google GDC restricted locations](https://cloud.google.com/terms/gdcag/restrictedlocations)
- **AWS:** no Yemen-specific statement was found. AWS says it accepts most major credit/debit cards, and prepaid card acceptance depends on the issuer — [AWS accepted payment methods](https://aws.amazon.com/premiumsupport/knowledge-center/accepted-payment-methods)
- **Alibaba Cloud international:** no published restricted-country list was found. Alibaba's SEC 20-F (FY2020) cites US restrictions on Crimea, Cuba, Iran, North Korea and Syria. International real-name verification accepts a passport or driver's licence only — [Alibaba 20-F FY2020](https://www.sec.gov/Archives/edgar/data/1577552/000110465920082409/baba-20200331x20f.htm) (403 to automated check); [Alibaba real-name FAQ](https://www.alibabacloud.com/help/en/account/user-guide/real-name-registration-faqs)

### Inferences
- On paper, a private Yemeni retailer with no Ansarallah or SDN nexus is not excluded by RunPod's, Vast.ai's, Modal's or HF's country lists. Azure explicitly supports Yemen as a direct-purchase country. Ansarallah controls Sanaa and much of the north (per the Carnegie/Global Voices coverage in Q6), so a business in Houthi-controlled areas faces higher compliance scrutiny. Under GL 23A, any dealing that involves Ansarallah-controlled entities, such as state telecom or utilities there, may raise sanctions questions. This is an inference, not legal advice.
- Card issuers and payment processors may apply their own country-risk blocks on Yemeni-issued cards regardless of a provider's ToS. No provider publishes this.

### Gaps
- No provider publishes whether it **actually accepts** Yemeni-issued cards or Yemeni billing addresses in practice (AWS, GCP, RunPod, Vast.ai, Modal, HF, Alibaba). This needs direct testing or a support ticket.
- Whether OFAC modified GL 23A after March 2025: unconfirmed.
- Alibaba Cloud international's current sanctions or country addendum: not found.

## Q3. Payment methods; Stripe/PayPal in Yemen; neutral description of workarounds

### Takeaway
RunPod and Vast.ai take cards via Stripe and also accept cryptocurrency (RunPod via Crypto.com; Vast.ai via BitPay/Crypto.com, older docs say Coinbase). Modal invoices against a card or service order. HF bills by card through a processor. Hyperscalers require a card or invoicing. Stripe does **not** onboard merchants in Yemen. Of the nearby countries checked, it supports only the UAE. PayPal service in Yemen could not be verified from an official PayPal page.

### Cited Findings
- RunPod's ToS names "Stripe, Inc. and its affiliates" and "Crypto.com" as third-party payment service providers (card acceptance, merchant settlement) — [RunPod Terms](https://www.runpod.io/legal/terms-of-service)
- Vast.ai docs: major credit cards via Stripe; crypto via BitPay and Crypto.com (older console docs say Coinbase). Autobilling is card-only. Vast recommends keeping a card on file even when paying in crypto. Crypto-purchased credits are not refunded — [Vast.ai billing docs](https://docs.vast.ai/guides/reference/billing). The Vast.ai Terms say "All payments shall be in U.S. dollars" — [Vast.ai Terms](https://vast.ai/terms)
- Modal's Terms describe invoicing ("Modal will invoice Customer either monthly or according to the billing frequency stated in the Service Order") — [Modal Terms](https://modal.com/legal/terms)
- HF: payment is processed through a third-party payment/credit-card processor — [HF Terms](https://huggingface.co/terms-of-service)
- Stripe merchant availability list: the UAE is included; **Yemen, Saudi Arabia, Oman, Bahrain, Jordan and Egypt are not listed** — [Stripe Global](https://stripe.com/global)
- PayPal: the official country list page did not render for the fetch tool, and paypal.com/ye/* returned 403 to curl. Only low-quality blog posts discuss PayPal in Yemen (most say receiving is not possible) — [PayPal country list](https://www.paypal.com/us/webapps/mpp/country-worldwide) (unverified)
- Remittance rails into Yemen exist, e.g. MoneyGram account deposit to Al Kuraimi Islamic Bank with a 10,000 USD receive limit — [MoneyGram developer docs (YE)](https://developer.moneygram.com/moneygram-developer/docs/direct-send-options-for-ye)
- AWS's new sign-up path says "most new customers will not be required to provide a payment method to get started" but may ask for one as a security step. Prepaid cards depend on the issuer — [AWS accepted payment methods](https://aws.amazon.com/premiumsupport/knowledge-center/accepted-payment-methods)
- Azure bills Yemen-address MCA customers in USD — [Microsoft Learn MCA FAQ](https://learn.microsoft.com/en-us/azure/cost-management-billing/microsoft-customer-agreement/microsoft-customer-agreement-faq)

### Inferences
- Stripe's merchant list concerns where businesses can *receive* payments. A Yemeni customer *paying* a Stripe-using provider such as RunPod or Vast.ai needs a card that the issuer and Stripe's risk checks accept. Whether Yemeni-issued cards pass is unconfirmed.
- Practical routes seen in the market (described neutrally, not recommended): (a) a legally registered affiliate company or partner in a country such as the UAE or Saudi Arabia that contracts and pays for the cloud service in its own name; (b) paying through a regional reseller or Cloud Solution Provider (Microsoft explicitly offers the MCA through CSPs worldwide per the MCA FAQ); (c) crypto top-ups where a provider supports them (RunPod, Vast.ai). Any of these must comply with US/UN sanctions, provider KYC and the true end-user location. Misrepresenting location or end-user breaches the RunPod and Vast.ai warranties and may violate sanctions law.

### Gaps
- An official PayPal statement on Yemen (send/receive status): not found.
- Whether Stripe blocks Yemeni-issued cards: not found.
- RunPod's current accepted crypto assets and minimums: not checked.

## Q4. Local hardware: late-2026 street prices and power draw

### Takeaway
GPU street prices in Nov 2026 are far above MSRP, which reports attribute to the AI-driven DRAM/memory shortage. The cheapest new **RTX 5090 is about $6,599** (Tom's Hardware index, Nov 25, 2026), versus $1,999 MSRP. The **RTX 4090 is about $4,450–4,799**. The **RTX PRO 6000 Blackwell lists at $16,000** (retail about $15,000–18,000), versus $8,565 at launch. **Used A100 80GB SXM4 sells for about $4,700–5,400**. Power ratings: 4090 450 W, 5090 575 W, PRO 6000 Workstation 600 W, PRO 6000 Max-Q 300 W, L40S 350 W, A100 80GB PCIe 300 W.

### Cited Findings
- RTX 5090: the cheapest in-stock US price in Tom's Hardware's index was $6,599 on Nov 25, 2026 (3.3x the $1,999 MSRP). Newegg's lowest was $6,199.99 (Nov 13). Other trackers show averages of about $6,730, VideoCardPrices shows $6,499.99 new at Newegg and $6,000 used on eBay, and some outlets cite more than $9,000 — search extracts of [Tom's Hardware GPU price tracking](https://www.tomshardware.com/pc-components/gpus/lowest-gpu-prices-tracking); [VideoCardPrices RTX 5090](https://videocardprices.com/card/nvidia-rtx-5090/); [Thunder Compute RTX 5090 pricing (Nov 2026)](https://www.thundercompute.com/blog/nvidia-rtx-5090-pricing). Sources conflict, and Tom's page itself did not render for the fetch tool.
- RTX 4090: a Tom's tracker snapshot showed a best US price of $4,799 (lowest-ever $1,599; MSRP $1,599), undated. A secondary source cites $4,450 (Tom's tracker, Oct 26, 2026) — search extract of [Tom's Hardware GPU price tracking](https://www.tomshardware.com/pc-components/gpus/lowest-gpu-prices-tracking). Unconfirmed for Nov 2026.
- RTX PRO 6000 Blackwell (96 GB): NVIDIA US Marketplace lists $16,000 (out of stock), up from $13,250 (June 2026) and $8,565 at launch (April 2025). Retail: Central Computer (PNY) $14,999.99 in stock; Newegg $17,995 (Nov 17, 2026), with marketplace sellers from $16,399 — [Aliteq RTX PRO 6000 price](https://aliteq.com/rtx-pro-6000-price); [Neowin](https://www.neowin.net/news/rtx-pro-6000-blackwell-workstation-edition-price-doubles-as-nvidia-launches-new-ai-model/) (403 to automated check); TweakTown (403)
- Used A100 SXM4 80GB: about $4,700–5,400 realised over the last 12 months (down about 35% year on year) — [AM Compute appraisal](https://www.amcompute.com/appraisals/a100-sxm4-80gb). Other estimates: $4,000–9,000 used ([Jarvislabs](https://docs.jarvislabs.ai/blog/a100-price)); PCIe 80GB often $8,000–12,000 ([PC Server & Parts 2026 guide](https://pcserverandparts.com/news/used-gpu-server-buying-guide-2026-l40s-vs-a100-vs-rtx-4090/)). SXM modules need an SXM server baseboard.
- L40S: no reliable 2026 street price found. One guide says an RTX 4090 costs "about a quarter of the price" of an L40S — [PC Server & Parts](https://pcserverandparts.com/news/used-gpu-server-buying-guide-2026-l40s-vs-a100-vs-rtx-4090/)
- Complete systems and RAM: an HP Omen Max 45L (RTX 5090, Ryzen 9, 64 GB, 4 TB) was listed at $7,999.99 but out of stock. A 192 GB DDR5 kit costs $2,225, and a 32 GB DDR5-6400 kit costs about $530. The shortage is attributed to AI firms buying DRAM supply years ahead — [TechRadar](https://www.techradar.com/computing/memory/high-end-ddr5-ram-kits-now-costing-more-than-an-nvidia-rtx-5090-proves-we-live-in-the-worst-timeline); [Guru3D](https://www.guru3d.com/story/geforce-rtx-5090-prices-reach-as-complete-rtx-5090-gaming-pcs-cost-less/) (403 to automated check); [Notebookcheck](https://notebookcheck.net/Nvidia-RTX-5090-is-now-disappearing-from-prebuilt-gaming-PCs-even-at-HP-and-Lenovo.1446789.0.html) (403)
- Power: RTX 5090 575 W; RTX 4090 450 W — [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/leakers-revise-rtx-5090-and-rtx-5080-power-draw-to-575w-and-360w-respectively-up-to-27-percent-higher-than-last-generation-rtx-40-gpus); [NVIDIA RTX 5090](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090.html). RTX PRO 6000 Blackwell Workstation 600 W; Max-Q 300 W (about 12% less performance) — [Tom's Hardware RTX PRO 6000 up close](https://www.tomshardware.com/pc-components/gpus/nvidia-rtx-pro-6000-up-close-blackwell-rtx-workstation-max-q-workstation-and-server-variants-shown); [PetaPixel](https://petapixel.com/2025/03/18/nvidias-rtx-pro-6000-blackwell-gpu-is-very-powerful-and-power-hungry) (403). L40S max 350 W — [NVIDIA L40S](https://www.nvidia.com/en-eu/data-center/l40s.md). A100 80GB PCIe 300 W board power — search extract of NVIDIA PCIe product brief / [Lenovo Press LP1734](https://lenovopress.lenovo.com/lp1734)

### Inferences
- Estimated complete single-GPU workstation, assuming $1,500–2,500 for CPU, 64 GB RAM, PSU, case, SSD and a small UPS at current inflated RAM prices: **RTX 4090 box ≈ $6,000–7,300; RTX 5090 box ≈ $8,100–9,100; RTX PRO 6000 box ≈ $17,000–20,500.** The rest-of-system cost is an assumption.
- Wall-power assumption: GPU rating plus about 200 W for the rest of the system at full load. That gives ≈650 W (4090), ≈775 W (5090), ≈800 W (PRO 6000 WS) and ≈500 W (PRO 6000 Max-Q). Real try-on inference may draw less than the rating.
- Prices in Yemen will add shipping, customs and import margins. Yemen is on Google's hardware export-restricted list for certain export classification numbers (Q2), and US export rules may require licences for some high-end GPUs. This is unconfirmed for consumer RTX cards.

### Gaps
- Retail GPU prices inside Yemen (Sanaa/Aden) and import duties: not found.
- Reliable Nov 2026 RTX 4090 and L40S street prices: only secondary or undated figures.
- Export-licence requirements for shipping RTX 5090 or RTX PRO 6000 to Yemen: not researched.

## Q5. Electricity cost and reliability in Yemen

### Takeaway
Grid power is unreliable, with rationing and blackouts in Aden and heavy reliance on solar in Houthi areas. Tariffs are in flux: Aden's government proposed raising commercial tariffs from 300 to 700 YER/kWh (July 2026), and a Sanaa public EV-charging price of 120 YER/kWh (≈$0.22) was reported. No firm USD commercial tariff was found. The cost model below uses assumptions of $0.22 and $0.40/kWh.

### Cited Findings
- The Ministry of Electricity and Energy (government areas) confirmed documents proposing commercial tariffs rise from 300 to 700 YER per kWh (≈+133%), also applying to government users and residential users above 1,000 kWh/month — [South24, July 2026](https://south24.net/news/news.php?nid=5623)
- Aden faced harsh rationing despite support and the tariff rise (Aug 2026) — [Al-Araby](https://www.alaraby.co.uk/economy/%D8%AA%D9%82%D9%86%D9%8A%D9%86-%D9%82%D8%A7%D8%B3%D9%8D-%D9%84%D9%83%D9%87%D8%B1%D8%A8%D8%A7%D8%A1-%D8%B9%D8%AF%D9%86-%D8%B1%D8%BA%D9%85-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D9%88%D8%B1%D9%81%D8%B9-%D8%A7%D9%84%D8%AA%D8%B9%D8%B1%D9%81%D8%A9) (403 to automated check); power cuts in Aden and fuel price surges — [The New Arab](https://www.newarab.com/news/aden-hadramut-energy-crisis-deepens-southern-yemen) (403 to automated check)
- Sanaa: a public EV charging price of 120 YER/kWh (≈$0.22) was reported. Many Houthi-area households rely almost entirely on solar because the grid is unavailable for long periods — [Climate Home News](https://www.climatechangenews.com/?p=86074) (403 to automated check); [Al Jazeera, June 2026](https://www.aljazeera.com/amp/features/2026/6/8/homes-turned-into-ovens-millions-of-yemenis-swelter-amid-heat-blackouts)
- Hospitals struggle with persistent outages (Oct 2026) — [Al Jazeera](https://www.aljazeera.com/gallery/2026/10/5/photos-yemens-hospitals-struggle-to-operate-amid-persistent-power-outages)

### Inferences
- Electricity cost per year for a local box (assumption: $0.22/kWh low case, $0.40/kWh for a generator- or solar-backed high case, full load):
  - RTX 4090 box (650 W): 24/7 ≈ $1,253 / $2,278; 12 h/day ≈ $626 / $1,139
  - RTX 5090 box (775 W): 24/7 ≈ $1,494 / $2,716; 12 h/day ≈ $747 / $1,358
  - RTX PRO 6000 WS box (800 W): 24/7 ≈ $1,542 / $2,803; 12 h/day ≈ $771 / $1,402
  - RTX PRO 6000 Max-Q box (500 W): 24/7 ≈ $964 / $1,752; 12 h/day ≈ $482 / $876
- Given rationing, a local server realistically needs a UPS or inverter, batteries and possibly solar. That capital cost is not included and is unconfirmed.

### Gaps
- The final adopted Aden commercial tariff and the YER/USD rate used for it; the Sanaa grid commercial tariff; the cost per kWh of diesel-generator or solar-plus-battery power in Yemen. No reliable sources were found.

## Q6. Internet connectivity in Yemen and network latency to the nearest GPU regions

### Takeaway
Yemen's connectivity is weak for cloud-dependent live video. Median fixed download speed is about 16 Mbps (upload about 6.7 Mbps) and mobile about 3–8.5 Mbps. Very few networks operate (3 ASNs), market concentration is high, and there is effectively one data centre. The Internet Society resilience score is 31/100, and the country is exposed to Red Sea cable cuts. Starlink (launched Sept 2024) is now a major access route. The nearest GPU cloud regions are AWS UAE (me-central-1), GCP Dammam (me-central2), Azure UAE North/Qatar Central and AWS Bahrain (T4 only). Marketplaces (RunPod/Vast.ai) mostly host in the US and EU, with a few hosts in Türkiye.

### Cited Findings
- Internet Society Pulse (Yemen): resilience score 31/100; 2026 average download broadband 16.02 Mbps and mobile 8.48 Mbps; 3 active networks (ASNs); upstream diversity "Fair"; 1 data centre; 3% of top-1000 sites cached locally; IPv6 6%; ISP choice "very poor"; market share figures Public Telecommunication Corporation 79%, SpaceX Starlink 45%, Aden Net 3% (percentages as shown; they exceed 100%, so the measures likely differ); 0 shutdowns in the last 12 months — [ISOC Pulse YE](https://pulse.internetsociety.org/en/reports/YE/)
- Fixed broadband averages 16.12 Mbps down and 6.7 Mbps up (rank about 145/146 of 149, May 2026 measurements) — search extract of [worlddata.info Yemen telecommunication](https://www.worlddata.info/asia/yemen/telecommunication.php). DataReportal reports a median fixed download of 16.60 Mbps at end-2025 (+119% year on year) — [DataReportal Digital 2026 Yemen](https://datareportal.com/reports/digital-2026-yemen)
- Mobile: one secondary article citing Ookla Dec 2025 ranks Yemen slowest at 2.99 Mbps. This is weak and secondary — search extract of [voxbooster](https://voxbooster.com/tr/blog/internet-speed-statistics-2026/)
- Starlink went live in Yemen in September 2024, announced by the Aden government telecom. The Houthis oppose it — [Global Voices](https://globalvoices.org/2025/03/21/starlink-in-yemen-a-digital-revolution-or-a-security-threat/); [Al Jazeera, May 2026](https://www.aljazeera.com/features/2026/5/3/in-yemen-starlink-internet-brings-opportunities-for-some)
- Red Sea subsea cable cuts in September 2025 forced rerouting. Microsoft warned of higher latency for Middle East traffic — search extract of [Fast Company](https://www.fastcompany.com/91401266/red-sea-cable-cuts-starlink-satellite) (403 to automated check). Al Jazeera (May 2026) notes buried land cables are sometimes cut, abruptly disconnecting parts of the country — [Al Jazeera](https://www.aljazeera.com/features/2026/5/3/in-yemen-starlink-internet-brings-opportunities-for-some)
- Nearest GPU regions confirmed in the pricing data: AWS Middle East (UAE) has g5/g6/g6e; AWS Bahrain has g4dn only; GCP me-central2 (Dammam) has g2/L4; Azure UAE North has NV A10 v5 and NC H100 v5; Azure Qatar Central has NV A10 v5 — see Q1 sources ([AWS price maps](https://aws.amazon.com/ec2/pricing/on-demand/), [gcloud-compute.com](https://gcloud-compute.com/g2-standard-4.html), [Azure Retail Prices API](https://prices.azure.com/api/retail/prices))

### Inferences
- Physics lower bounds: great-circle distance at about 200 km/ms in fibre gives a theoretical minimum RTT of roughly 20 ms from Sanaa/Aden to Dubai (~1,900 km) and roughly 50 ms to Frankfurt (~4,800 km). Real routes via subsea cables and Starlink gateways will be several times higher. Israel-located hosts and regions (il-central-1, me-west1) were excluded as requested.
- Bandwidth: a live mirror sends camera video up and receives generated video down. At about 2–4 Mbps per stream each way, a typical 6.7 Mbps fixed uplink supports only 1–3 concurrent mirrors to the cloud, with no headroom for outages. At 3 Mbps for 12 h/day, one stream moves about 16 GB/day (≈486 GB/month). At Modal's $0.04/GiB egress, the return leg alone costs about $18/month per stream.
- A local server avoids the uplink bottleneck and international latency entirely. Given the measured speeds, a single fixed link and cable-cut risk, cloud-only live try-on from Yemen carries a high risk of stutter. A hybrid design (local GPU with cloud fallback) is the more robust inference.

### Gaps
- Measured RTT from Yemeni ISPs (YemenNet, Aden Net) and Starlink-Yemen to Dubai, Dammam, Bahrain and Frankfurt: **no published measurements found**. A ping or WebRTC test from the store is needed.
- An official 2026 Ookla Speedtest Global Index page for Yemen was not retrieved.

## Q7. Can one GPU serve multiple mirrors (streams) concurrently?

### Takeaway
It depends on the model's per-frame cost. Published real-time diffusion "AI fitting room" demos reach about 15–30 fps at 512×512 for **one** stream on an RTX 4090, which implies roughly one mirror per 4090/5090-class GPU at that quality. More streams per GPU need lighter or distilled models, lower resolution or frame rate, or bigger GPUs. The RTX PRO 6000 can be hardware-partitioned (MIG; RunPod rents 24 GB and 48 GB slices), and professional cards have no NVENC session cap. GeForce cards have a capped number of concurrent NVENC encode sessions.

### Cited Findings
- FluxRT (real-time image-diffusion stream editor, which includes an "AI fitting room" demo using a clothing image as reference) reports 15–30 FPS at 512×512 on an RTX 4090 with about 0.3 s end-to-end latency. Frame rate improves with spatial caching when little of the frame changes — search extract of [FluxRT GitHub](https://github.com/thinhlpg/fluxrt) (403 to automated check)
- MagicTryOn (video try-on DiT) compresses sampling to four steps "enabling real-time inference", but no fps or GPU figure was found in the extract — [arXiv 2505.21325](https://arxiv.org/abs/2505.21325v3). Dress&Dance and Fashion-VDM are offline (not live) generators — [arXiv 2508.21070](https://arxiv.org/abs/2508.21070); [arXiv 2411.00225](https://arxiv.org/html/2411.00225v2)
- NVENC: NVIDIA lifted some limits on consumer GPUs. Workstation and data-centre boards have no fixed session restriction, so concurrency depends on hardware, codec and quality — [Tom's Hardware](https://www.tomshardware.com/news/nvidia-increases-concurrent-nvenc-sessions-on-consumer-gpus); Guru3D reported the consumer limit was raised to 5 simultaneous sessions — [Guru3D](https://www.guru3d.com/news-story/nvidia-removes-encoding-limitations-on-consumer-gpus-allowing-up-to-5-simultaneous-streams.html) (403 to automated check). The authoritative current per-SKU limit is in [NVIDIA's Video Encode/Decode support matrix](https://developer.nvidia.com/video-encode-and-decode-gpu-support-matrix-new) (not parsed).
- RTX PRO 6000 Blackwell supports MIG ("Universal MIG", compute plus graphics in the Server Edition) — [NVIDIA MIG supported profiles](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-mig-profiles.html). RunPod rents "Pro 6000 MIG 24GB" at $0.69/h (Secure) and "MIG 48GB" at $1.39/h — [RunPod pricing](https://www.runpod.io/pricing)
- RTX PRO 6000 Blackwell has 4 NVENC and 4 NVDEC engines with "unrestricted" sessions, per a hosting provider's blog (secondary) — search extract of [MassiveGRID](https://massivegrid.com/blog/nvenc-video-transcoding-gpu-server/)

### Inferences
- Rough sizing (inference): 1 mirror ≈ 1 RTX 4090/5090 for a diffusion-based try-on at about 15–30 fps and 512 px. A 96 GB RTX PRO 6000 split into 4×24 GB MIG slices could host about 4 isolated model instances if each fits in 24 GB. Per-slice compute is about a quarter of the card, so per-stream fps drops unless the model is light. Lightweight non-diffusion warping or segmentation try-on pipelines could run several streams per GPU. The actual count must be benchmarked with the chosen model.
- With GeForce cards, WebRTC encoding for several streams can hit the consumer NVENC session cap. Software (CPU) encoding or professional cards avoid this.

### Gaps
- No benchmark was found for a specific production real-time video try-on model with multi-stream throughput per GPU.
- How NVENC engines are allocated across MIG instances on the RTX PRO 6000: unconfirmed.

## Q8. 1-year and 3-year cost comparison: local server vs cloud (24/7 vs 12 h/day)

### Takeaway
At late-2026 hardware prices, **renting a marketplace RTX 4090/5090 only during store hours (12 h/day) is cheaper than buying over both 1 and 3 years.** For example, a RunPod Community RTX 5090 costs ≈$3,022/yr and ≈$9,067 over 3 years, versus ≈$8,850–9,850 (1 yr) and ≈$10,340–11,340 (3 yr) for a local 5090 box at $0.22/kWh. Running 24/7, a local 5090 roughly breaks even with RunPod Secure within about 1 year and beats it over 3 years. Gulf-region hyperscaler L4 instances cost more than marketplace 4090s for less performance. The cloud's hidden costs in Yemen are uplink bandwidth, latency and outages (Q6); the local box's hidden costs are backup power and import.

### Cited Findings
(The inputs are the cited prices in Q1, Q4 and Q5. Hours: 24/7 = 8,760 h/yr; 12 h/day = 4,380 h/yr.)
- Cloud hourly inputs: RunPod RTX 4090 $0.34 (Community) / $0.89 (Secure); RTX 5090 $0.69 / $1.39; L40S $1.09 (Secure); RTX PRO 6000 $1.69 / $2.69; PRO 6000 MIG-24GB $0.69 — [RunPod](https://www.runpod.io/pricing). Vast.ai medians: 4090 $0.473, 5090 $0.642 (interruptible $0.513), PRO 6000 WS $1.524 — Vast.ai API. Modal L4 $0.742/h (GPU only) — [Modal](https://modal.com/pricing). HF L4 $0.80/h — [HF](https://huggingface.co/pricing). AWS g6.xlarge UAE $0.988/h — AWS price map. GCP g2-standard-4 Dammam $1.131 on-demand, $0.678 spot, ≈$0.713 1-yr CUD, ≈$0.509 3-yr CUD — [gcloud-compute.com](https://gcloud-compute.com/g2-standard-4.html). Azure NV36ads A10 v5 UAE North $4.576/h, 1-yr RI $25,655, 3-yr RI $52,913 — Azure Retail Prices API.
- Hardware inputs: RTX 5090 $6,599 (Nov 25, 2026); RTX 4090 ≈$4,450–4,799; RTX PRO 6000 $15,000–18,000 — Q4 sources.

### Inferences
**Cloud cost per single GPU (computed; USD):**

| Option (observed 2026-12-01) | $/h | 1 yr 24/7 | 1 yr 12 h/day | 3 yr 24/7 | 3 yr 12 h/day |
|---|---|---|---|---|---|
| RunPod RTX 4090 Community | 0.34 | 2,978 | 1,489 | 8,935 | 4,468 |
| RunPod RTX 4090 Secure | 0.89 | 7,796 | 3,898 | 23,389 | 11,695 |
| Vast.ai RTX 4090 (median on-demand) | 0.473 | 4,143 | 2,072 | 12,430 | 6,215 |
| RunPod RTX 5090 Community | 0.69 | 6,044 | 3,022 | 18,133 | 9,067 |
| RunPod RTX 5090 Secure | 1.39 | 12,176 | 6,088 | 36,529 | 18,265 |
| Vast.ai RTX 5090 (median on-demand) | 0.642 | 5,624 | 2,812 | 16,872 | 8,436 |
| Vast.ai RTX 5090 (median interruptible) | 0.513 | 4,494 | 2,247 | 13,482 | 6,741 |
| RunPod L40S Secure | 1.09 | 9,548 | 4,774 | 28,645 | 14,323 |
| RunPod RTX PRO 6000 Community | 1.69 | 14,804 | 7,402 | 44,413 | 22,207 |
| RunPod RTX PRO 6000 Secure | 2.69 | 23,564 | 11,782 | 70,693 | 35,347 |
| RunPod PRO 6000 MIG 24 GB Secure | 0.69 | 6,044 | 3,022 | 18,133 | 9,067 |
| Modal L4 (GPU only, excl. CPU/RAM/egress) | 0.742 | 6,496 | 3,248 | 19,489 | 9,745 |
| HF Inference Endpoint L4 | 0.80 | 7,008 | 3,504 | 21,024 | 10,512 |
| AWS g6.xlarge L4, UAE, on-demand | 0.988 | 8,657 | 4,328 | 25,971 | 12,985 |
| AWS g6e.xlarge L40S, UAE, on-demand | 2.283 | 19,999 | 10,000 | 59,997 | 29,999 |
| GCP g2-standard-4 L4, Dammam, on-demand | 1.131 | 9,907 | 4,953 | 29,720 | 14,860 |
| GCP g2-standard-4, Dammam, spot | 0.678 | 5,941 | 2,971 | 17,823 | 8,912 |
| GCP g2-standard-4, Dammam, 1-yr CUD (pays 24/7) | ≈0.713 | 6,242 | n/a (commit) | — | — |
| GCP g2-standard-4, Dammam, 3-yr CUD (pays 24/7) | ≈0.509 | — | — | 13,374 | n/a (commit) |
| Azure NV36ads A10 v5, UAE North, on-demand | 4.576 | 40,086 | 20,043 | 120,257 | 60,129 |
| Azure NV36ads A10 v5, UAE North, 3-yr RI | ≈2.013 | — | — | 52,913 | n/a (commit) |
| Alibaba gn7i A10, Frankfurt, on-demand | 2.863 | 25,080 | 12,540 | 75,240 | 37,620 |

**Local server (purchase + electricity; no resale value, UPS/solar, cooling, import duties or maintenance; electricity at $0.22 / $0.40 per kWh):**

| Local box (est. price) | 1 yr 24/7 | 1 yr 12 h/day | 3 yr 24/7 | 3 yr 12 h/day |
|---|---|---|---|---|
| RTX 4090 box ($6,000–7,300; 650 W) | 7,253–8,553 / 8,278–9,578 | 6,626–7,926 / 7,139–8,439 | 9,758–11,058 / 12,833–14,133 | 7,879–9,179 / 9,416–10,716 |
| RTX 5090 box ($8,100–9,100; 775 W) | 9,594–10,594 / 10,816–11,816 | 8,847–9,847 / 9,458–10,458 | 12,581–13,581 / 16,247–17,247 | 10,340–11,340 / 12,173–13,173 |
| RTX PRO 6000 WS box ($17,000–20,500; 800 W) | 18,542–22,042 / 19,803–23,303 | 17,771–21,271 / 18,402–21,902 | 21,625–25,125 / 25,410–28,910 | 19,313–22,813 / 21,205–24,705 |
| RTX PRO 6000 Max-Q box ($17,000–20,500; 500 W) | 17,964–21,464 / 18,752–22,252 | 17,482–20,982 / 17,876–21,376 | 19,891–23,391 / 22,256–25,756 | 18,445–21,945 / 19,628–23,128 |

(The cell format is "at $0.22/kWh / at $0.40/kWh"; each is a range across the box-price range.)

- **12 h/day, one mirror:** cloud marketplace rental (4090 at $1.5–3.9k/yr, 5090 at $2.8–6.1k/yr) is cheaper than buying in year 1 and remains cheaper or comparable over 3 years. RunPod Community 5090 over 3 years ($9,067) versus a local 5090 ($10,340–13,173) favours the cloud. RunPod Secure 5090 over 3 years ($18,265) favours local.
- **24/7:** a local 5090 over 3 years ($12.6–17.2k) beats RunPod Secure 5090 ($36.5k) and hyperscaler L4/L40S. It is comparable to RunPod Community or Vast.ai 5090 ($13.5–18.1k).
- **Multiple mirrors:** costs scale roughly linearly per GPU in the cloud. Locally, one RTX PRO 6000 ($17–20.5k) versus four 5090 boxes (~$32–36k) could be cheaper per stream *if* the model fits in about 24 GB slices and the per-slice fps is acceptable. Not verified.
- The hardware market is unusually inflated (5090 at 3.3x MSRP). If prices normalise, the local option improves sharply. This is speculative.

### Gaps
- Resale value of GPUs after 1 or 3 years, Yemen import and customs costs, UPS/solar/battery capex, and AWS Savings Plan rates were not available. Hyperscaler totals exclude storage, egress and IP charges; Modal excludes CPU/RAM/egress.
- Network egress pricing for AWS, GCP and Azure was not collected.
