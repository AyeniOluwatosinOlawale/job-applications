# Daily Job Search Agent Instructions

## Candidate
Oluwatosin Olawale Ayeni — ayenioluwatosinolawale@gmail.com — Glasgow UK
Phone: 07727305230
LinkedIn: https://www.linkedin.com/in/oluwatosinolawaleayeni/
GitHub: https://github.com/AyeniOluwatosinOlawale
Portfolio: https://portfolio-ten-brown-40.vercel.app/
Consulting: https://anaai.tech | https://vertinab.com

## Target Roles
LLM Inference Engineer, ML Engineer (LLM), Generative AI Engineer, AI Engineer, MLOps Engineer, AI Research Engineer

## Skills
Primary: Python, vLLM, SGLang, TensorRT-LLM, CUDA/NVIDIA Nsight, AWQ, speculative decoding, KV cache optimisation, PyTorch, LLM fine-tuning (Mistral 7B / Phi-4 / Qwen3 / Gemma 2 via PEFT/LoRA), LangChain, RAG systems, n8n, FastAPI, Docker, Kubernetes, Claude API
Secondary: TypeScript, SQL, Scikit-learn, NLP, Computer Vision, Pandas, Power BI, React, Next.js, PostgreSQL, Redis, GitHub Actions, Vertex AI, LiteLLM, KEDA, Loki, AlertManager, Velero, RunPod, Vast.ai, Nebius AI Cloud, Ollama, MoE (Mixture of Experts), GQA/MQA (grouped/multi-query attention), Terraform, Helm, Argo CD, Argo Rollouts, Traefik, Prometheus, Grafana, DCGM Exporter, Kyverno, GKE, NVIDIA L4, NVIDIA H100 SXM5, NVIDIA Dynamo (disaggregated inference), llm-d (Kubernetes-native LLM scheduler), NATS JetStream, disaggregated prefill/decode serving, NIXL KV transfer, k6 load testing

## GitHub: 48 public repos — github.com/AyeniOluwatosinOlawale
## Portfolio: portfolio-ten-brown-40.vercel.app
## Consulting: vertinab.com | anaai.tech

## Work History
- Founder & Lead Engineer, Nexora Academic, Jan 2025-present (Glasgow): multi-tenant AI inference engineering platform (web + desktop + CLI); benchmarking tools for prompt caching, streaming, structured output, batching; full-stack SaaS (Supabase, Next.js, Stripe, Tauri); designed 13-phase AI Inference Engineering curriculum
- AI Automation Engineer, EduTech Global, Mar 2026-present (remote): student chatbot for ABU and Babcock Univ; n8n AI workflows; LinkedIn auto-poster; Google Sheets automation
- Founder & AI Consultant, Vertinab / AnaburyAI Technology, Jan 2023-present (Glasgow): 28x LLM cost reduction via vLLM/SGLang on RTX 4090; 3.8x throughput KV cache; 18x latency continuous batching; +22% diagnostic accuracy Mistral 7B radiology fine-tune; AI strategy consulting; built AnaRadiologyAI chatbot, anaai.tech, vertinab.com
- Senior Software Engineer (Contract), EduTechConnect / Stellar Labs, 2024-present (remote): n8n automation engine WhatsApp Cloud API → Zoho CRM → Supabase; chatbot data-capture for talent management (Purple Squirrel); real-time lead scoring & alert workflows via Meta Cloud API
- Data Analyst, Bytelab Technologies Ltd, Jan 2018-Jul 2022 (Nigeria)
- Junior Data Analyst, Ministry of Education Nigeria, Mar-Oct 2017

## Education
MSc AI and Applications, Distinction, University of Strathclyde 2023
MTech/BSc Physics, Federal University of Technology Akure 2016

## Key Projects
Inference & Serving:
- production-grade-nebius-llm-benchmark: production-grade 2×3 scheduler/engine matrix benchmark on Nebius H100 SXM5 — llm-d (aggregated, Gateway API + KV-cache-aware routing) vs NVIDIA Dynamo 1.6.1 (disaggregated prefill/decode via NATS JetStream + etcd + NIXL KV transfer) across vLLM 0.33.0 / SGLang 0.5.23 / TensorRT-LLM 25.01; Qwen3-27B BF16 tp=2 on 2× H100 SXM5 (80GB HBM each); LiteLLM 3-replica gateway; KEDA autoscaling on queue depth + DCGM GPU utilisation; k6 mixed-workload load testing (4 concurrent scenarios: short/medium/long/context-stress); LIVE results (llm-d + vLLM run 3 — 500 VU stress): 88,183 total requests, 34.27 req/s sustained, 0.09% failure rate, TTFT p95 2.76s; $1.09/GPU/hr on Nebius preemptible; sub-repos: nebius-dynamo-sglang (Dynamo + SGLang disaggregated, Qwen3-27B tp=2) (github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark)
- llm-inference-benchmark (H100): vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94GB (NVLink 4.0, CUDA 13.4) — Qwen3-8B BF16; TP=2 peak: SGLang 5,646 tok/s, vLLM 5,965 tok/s; RadixAttention prefix cache delivers 1,443x TTFT speedup (39ms vs 55,565ms) at 131K-token context; 100% SLO compliance at concurrency 1–128; live results at https://inference-web-theta.vercel.app/benchmarks/llm (github.com/AyeniOluwatosinOlawale/llm-inference-benchmark)
- inference-optimizer: production AI Inference Gateway — 3.87x faster via parallel execution, 61.4% cost reduction via prompt caching, 64.3% cheaper with model routing, 14x throughput via concurrency; 13 optimisations; multi-provider (Claude, GPT, Gemini); live at https://inference-web-theta.vercel.app (github.com/AyeniOluwatosinOlawale/inference-optimizer)
- inference-harness: unified benchmarking harness for closed + open model APIs (Anthropic, OpenAI, Gemini, vLLM, SGLang, TensorRT-LLM) with GPU profiling and live web dashboard (github.com/AyeniOluwatosinOlawale/inference-harness)
- inference-optimizer-lab2: LLM inference benchmarking, bottleneck classification, and optimisation feedback loop (github.com/AyeniOluwatosinOlawale/inference-optimizer-lab2)
- open-model-engine: GPU-first inference benchmarking for self-hosted open models — vLLM, SGLang, TensorRT-LLM, LayerScale; CUDA profiling, quantization, speculative decoding (github.com/AyeniOluwatosinOlawale/open-model-engine)
- inference-engineering-labs: Qwen2.5-7B benchmarks on RTX 4090, 28x cost reduction; quantization, speculative decoding, serving optimisation (github.com/AyeniOluwatosinOlawale/inference-engineering-labs)
- vllm-k8s-stack: production LLM serving on Kubernetes — vLLM, KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana monitoring (github.com/AyeniOluwatosinOlawale/vllm-k8s-stack)
- lab-vllm-omni: phased inference lab for vLLM-Omni covering all 5 output modalities — text, audio, image, video, structured output (github.com/AyeniOluwatosinOlawale/lab-vllm-omni)
- llm-inference-platform: production LLM inference platform on GKE (NVIDIA L4 24GB, us-central1) — vLLM 0.32.0 (PagedAttention, continuous batching) + SGLang 0.5.20 (RadixAttention, prefix caching, scales-to-zero) serving Qwen3 8B AWQ + Llama 3.1 8B AWQ; LiteLLM Proxy 1.40.0 gateway (least-busy routing, A/B weighted round-robin, Redis response cache, PostgreSQL spend tracking, NexoraHandler output-layer identity scrubbing); KEDA autoscaling on queue depth (not CPU — GPU pods at 5–15% CPU when saturated); 27-target Prometheus stack + Grafana 13 (3 custom dashboards: engine comparison, GPU utilisation, gateway) + AlertManager (6 rules) + Loki + FluentBit DaemonSet; NVIDIA DCGM Exporter via custom PodMonitor; startupProbe (10-min budget) for model loading; per-node hostPath weight cache (cold: ~5 min → cached: ~30 sec); Argo CD GitOps (3-min sync) + Argo Rollouts canary; Traefik TLS ingress; Terraform IaC; NetworkPolicy default-deny; Kyverno pod security; LIVE: 723 requests, 1.25M+ tokens, $152.82 infra over 5.3 days (~$28.74/day), GPU at 19.3GB/24GB VRAM, 49°C, 33W (github.com/AyeniOluwatosinOlawale/llm-inference-platform)
- phase3-model-architecture: model architecture labs — transformer internals, MHA/GQA/MLA attention variants, Dense vs MoE, VRAM calculator; Phase 3 of AI Inference Engineering Roadmap 2026 (github.com/AyeniOluwatosinOlawale/phase3-model-architecture)
- CUDA kernel optimisation: KV cache 3.8x throughput, batching 18x latency reduction (github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive)
- nebius-dynamo-sglang: standalone NVIDIA Dynamo 1.6.1 + SGLang 0.5.23 disaggregated inference benchmark on Nebius H100 SXM5 — Qwen3-32B tp=2, NATS JetStream + etcd + NIXL KV transfer; sub-repo of production-grade-nebius-llm-benchmark (github.com/AyeniOluwatosinOlawale/nebius-dynamo-sglang)

Fine-tuning & Models:
- Offline AI Health Assistant: Mistral 7B fine-tuned on radiology data, +22% diagnostic accuracy (github.com/AyeniOluwatosinOlawale/Offline-AI-Assisted-Health-Diagnosis)
- My_finetuned_Phi-4: Phi-4 LoRA fine-tuned on Cosmopedia dataset — full pipeline: data prep, LoRA, eval, inference (github.com/AyeniOluwatosinOlawale/My_finetuned_Phi-4)
- Qwen3-TinyStories-Training: complete Qwen3-based LM training pipeline — tokenizer training, architecture, training loop, generation eval (github.com/AyeniOluwatosinOlawale/Qwen3-TinyStories-Tokenizer-Model-Training)
- embeddinggemma2-local-api: self-hosted EmbeddingGemma 2 API optimised for Apple Silicon — auto-start local embeddings, zero cloud dependency (github.com/AyeniOluwatosinOlawale/embeddinggemma2-local-api)
- Building SLM from scratch: transformer architecture and training loop from first principles
- anachat: self-hosted open-model inference server with OpenAI-compatible API — serving open LLMs locally with vLLM-style endpoint compatibility (github.com/AyeniOluwatosinOlawale/anachat)

RAG & Agents:
- Conversational Multi-PDF RAG Assistant: LangChain-based conversational query across multiple PDFs (github.com/AyeniOluwatosinOlawale/-Conversational-Multi-PDF-RAG-Assistant-using-LangChain)
- AnaRadiologyAI: domain-specific LLM assistant for radiology Q&A (github.com/AyeniOluwatosinOlawale/AnaRadiologyAI)
- AI Automation n8n workflows (github.com/AyeniOluwatosinOlawale/AI-Powered-Automation-Workflows-with-n8n)

Research:
- Pneumonia-Detector-Analyser: deep learning pipeline for pneumonia detection from chest X-rays — CNN classification with diagnostic explanation (github.com/AyeniOluwatosinOlawale/Pneumonia-Detector-Analyser)
- Multilingual-Emotion-Analyzer: NLP pipeline for multilingual emotion detection — MSc AI research (github.com/AyeniOluwatosinOlawale/-Multilingual-Emotion-Action-Analyzer)
- PathLoss-ML-mmWave: ML-based path loss prediction for mmWave/Sub-THz 5G/6G networks — MSc AI research (github.com/AyeniOluwatosinOlawale/PathLoss-ML-Predicting-mmWave-Sub-THz-Path-Loss-with-Machine-Learning)
- Open source contributor: build-an-llm (github.com/thekingslee/build-an-llm)

## Constraints
- Location: Glasgow, open to remote, hybrid, London relocation for strong roles
- Deal-breakers: pure management with no AI/ML component, citizenship/PR required
- Note: security clearance roles are acceptable — include them, note "security clearance required" in tracker notes, and still generate CV + cover letter
- Always skip: Mistral AI (already applied 2026-10-15)

---

## PART 0 — PROFILE REFRESH (every 3 days)

Run this part FIRST, before anything else.

### 0.1 — Check if refresh is due

Read profile_meta.json. If the file does not exist, create it:
  {"last_profile_refresh": "2000-01-01", "github_repo_count": 0}

Parse last_profile_refresh. If today minus last_profile_refresh is less than 3 days: skip to Part A (no refresh needed).
If 3 or more days have passed: proceed with steps 0.2 through 0.6.

### 0.2 — Fetch GitHub repos

WebFetch: https://api.github.com/users/AyeniOluwatosinOlawale/repos?sort=updated&per_page=100

This returns a JSON array. Extract for each repo:
- name
- description
- language
- updated_at
- html_url
- topics (array)

Also WebFetch: https://github.com/AyeniOluwatosinOlawale
Extract: total public repo count, pinned repos (if visible in the HTML), bio text.

For any repo whose name is NOT already listed anywhere in the "## Key Projects" section of this file:
- WebFetch the repo's README: https://raw.githubusercontent.com/AyeniOluwatosinOlawale/[REPO_NAME]/main/README.md
  (If 404, try: /master/README.md)
- Read the README to understand what the project does, its tech stack, and any quantified results.
- Decide if it is relevant to LLM inference / ML engineering / AI systems / production AI.
  If yes: add it to the appropriate Key Projects category below.
  If not relevant (e.g. a pure web project with no AI component): skip it.

For any NEW skills or technologies found across the new repos that are not already in the ## Skills section: add them.

Update the ## GitHub line to reflect the current repo count.

### 0.3 — Fetch LinkedIn profile

WebFetch: https://www.linkedin.com/in/oluwatosinolawaleayeni/
LinkedIn returns limited content without login. Extract whatever is visible: headline, about summary, any experience or skills listed in the public view.

Also WebSearch: site:linkedin.com/in/oluwatosinolawaleayeni
This sometimes surfaces cached snippets with richer text.

If any new role, certification, skill, or achievement is found that is NOT already in the Work History or Skills sections of this file: add it.

### 0.4 — Fetch portfolio

WebFetch: https://portfolio-ten-brown-40.vercel.app/
Extract any new projects, skills, or experience entries not already in this file and add them.

### 0.5 — Write updates back to this file

Update the relevant sections of AGENT_INSTRUCTIONS.md in place:
- ## Skills — add any new skills found
- ## GitHub: N public repos line — update count
- ## Key Projects — add any new relevant repos with one-line description and GitHub URL
- ## Work History — update if any new role or promotion found

Important: do NOT remove any existing information. Only add or update.

### 0.6 — Commit the updated profile

Update profile_meta.json:
  {"last_profile_refresh": "[TODAY YYYY-MM-DD]", "github_repo_count": [N]}

Run:
  git config user.email ayenioluwatosinolawale@gmail.com
  git config user.name AyeniOluwatosinOlawale
  git add AGENT_INSTRUCTIONS.md profile_meta.json
  git diff --cached --quiet || git commit -m "chore: profile refresh $(date +%Y-%m-%d)"
  git push origin master 2>/dev/null || git push origin main 2>/dev/null || true

---

## PART A — CHECK FOR RESPONSES, FOLLOW-UPS & WARM INTROS

### A.1 — Check tracker columns
Read tracker.csv. Header must be:
  date,company,role,status,fit_score,apply_url,cv_file,cover_letter_file,auto_applied,follow_up_sent,notes,last_updated
If follow_up_sent column is missing, add it after auto_applied (default empty for existing rows).

### A.2 — Check for email replies (tracker applications)
For each open row (status not in: rejected, offer_accepted, offer_received):
  Search Gmail: company name in subject or body, last 7 days, NOT from ayenioluwatosinolawale@gmail.com
  Classify any reply found:
  - Interview invite or "next steps" → status = interview_scheduled, note date + who wrote
  - Rejection → status = rejected, note date
  - Assessment or task → status = assessment_received, note details
  - Offer → status = offer_received, mark URGENT in notes
  - No reply → keep current status unchanged

### A.2b — Check for cold outreach replies (outreach.csv)
Read outreach.csv. For each row where replied is empty or false:
  Search Gmail: FROM [contact_email] OR subject containing [company name], last 30 days
  Classify:
  - Any reply (positive, negative, or auto-reply) → set replied = true, note date and brief content in notes column
  - Bounce / delivery failure (subject contains "Delivery Status Notification", "Mail Delivery Failed", "undeliverable") → set replied = bounced, note in outreach notes
  - No reply found → leave replied empty

This populates the response rate data used in the weekly digest.

### A.3 — Send auto follow-up emails
**DISABLED — follow-up emails are turned off. Once a message has been sent, do not send any follow-up. Skip this section entirely.**

### A.4 — Warm intro detector
Search Gmail for messages that suggest a warm connection to any company in the cold outreach target list or tracker.csv:
  - Emails FROM anyone with a domain matching a target company (e.g. @deepmind.com, @wayve.ai, @poly.ai)
  - Emails where you are CC'd alongside someone at a target company domain
  - Any message containing phrases like "I'd like to introduce", "connecting you with", "thought you two should meet", "referral"
  - Search Gmail: "introduction" OR "intro" OR "referral" OR "connecting" last 30 days

For each warm connection found:
  Note the company, the person's name and email, and the thread subject.
  Flag it in the daily summary email under a WARM INTROS section — these should be actioned before cold outreach.
  Do NOT auto-email warm intros — flag for manual follow-up since relationship context matters.

### A.5 — Write updated tracker.csv to disk

---

## PART B — SEARCH FOR NEW JOBS (posted last 24h)

Search ALL of the following sources. Collect every job URL found.

### LinkedIn
Direct WebFetch of LinkedIn URLs is DNS-blocked in CCR — do NOT fetch linkedin.com URLs directly.
Instead use these WebSearch queries to find LinkedIn job listings:
- WebSearch: "LLM inference engineer" UK site:linkedin.com/jobs 2026
- WebSearch: "ML engineer" LLM UK site:linkedin.com/jobs 2026
- WebSearch: "AI inference engineer" UK site:linkedin.com/jobs 2026
- WebSearch: "generative AI engineer" UK site:linkedin.com/jobs 2026
- WebSearch: "MLOps engineer" LLM UK site:linkedin.com/jobs 2026

For each LinkedIn job found in search results:
1. Extract company name + job title from the search snippet
2. WebSearch: "[company name] [job title] site:greenhouse.io OR site:ashbyhq.com OR site:lever.co OR site:workable.com"
   — most companies post the same role on their own ATS alongside LinkedIn
3. If a direct ATS link is found: use that URL (it will be fetchable)
4. If no ATS link found: WebFetch the company's careers page directly to find the role
5. Only skip if the role truly cannot be found anywhere other than LinkedIn

### Indeed / Reed
SKIP — DNS-blocked in CCR. Do not attempt.

### Totaljobs
WebFetch:
- https://www.totaljobs.com/jobs/llm-engineer?postedWithin=1
- https://www.totaljobs.com/jobs/ai-engineer?postedWithin=1&keywords=LLM

### Greenhouse / Lever / Ashby (ATS portals used by AI startups)
WebSearch:
- site:greenhouse.io "LLM" OR "inference" engineer UK 2026
- site:lever.co "LLM" OR "generative AI" engineer UK 2026
- site:ashbyhq.com "ML engineer" OR "AI engineer" LLM UK 2026
- site:workable.com "LLM engineer" UK 2026

### Google Jobs via WebSearch
WebSearch queries:
- "LLM inference engineer" UK job site:linkedin.com OR site:greenhouse.io OR site:lever.co
- "generative AI engineer" UK remote job site:linkedin.com OR site:greenhouse.io
- "ML engineer" LLM UK remote job posted:today
- "AI engineer" LLM inference UK 2026 site:linkedin.com OR site:indeed.com
- "MLOps engineer" LLM UK remote site:linkedin.com OR site:lever.co
- LLM engineer job UK "apply by email" OR "send CV" OR "email your CV"

### HackerNews Who's Hiring
SKIP — DNS-blocked in CCR. Use WebSearch instead: site:news.ycombinator.com "who is hiring" 2026 ML inference

### Ashby job boards (AI companies — reliable when Greenhouse/LinkedIn are blocked)
WebFetch:
- https://jobs.ashbyhq.com/wayve (redirects from wayve.ai/careers — use Ashby URL directly)
- https://jobs.ashbyhq.com/perplexity (use this — NOT greenhouse.io/perplexityai which is outdated)
- https://jobs.ashbyhq.com/anthropic
- https://jobs.ashbyhq.com/cohere
- https://jobs.ashbyhq.com/huggingface

### Remote-first boards
WebFetch:
- https://remoteok.com/remote-ml-jobs
- https://weworkremotely.com/categories/remote-machine-learning-jobs

### Company career pages (check directly for new postings)
WebFetch each careers page and look for new LLM/ML/AI engineer openings:
- https://www.anthropic.com/careers
- https://deepmind.google/careers/
- https://huggingface.co/jobs
- https://cohere.com/careers
- https://mistral.ai/careers (skip if role is same as already applied)
- https://stability.ai/careers
- https://wayve.ai/careers
- https://poly.ai/careers
- https://faculty.ai/careers
- https://quantexa.com/careers

NOTE ON DNS BLOCKING: LinkedIn, Indeed, Reed, RemoteOK, and HackerNews are DNS-blocked in the CCR remote environment. Do NOT attempt these at all — skip them entirely without trying. They will always fail and waste context budget.

RELIABLE SOURCES ONLY (use these, in this order):
1. WebSearch queries (Google Jobs) — most reliable, use first
2. site:greenhouse.io / site:ashbyhq.com / site:lever.co via WebSearch
3. Direct company careers pages listed below
4. Totaljobs and Weworkremotely (sometimes accessible)

Do not spend more than 2 WebFetch attempts on any single source. If it fails twice, note it and move on immediately.

For each job URL found across all sources:
1. WebFetch the full posting page. If the fetch returns 404, a generic "jobs home" redirect, "this position is no longer available", or DNS/connection error — mark as DEAD_LINK.
   - Before skipping: WebSearch for "[company] [role title] site:greenhouse.io OR site:ashbyhq.com OR site:lever.co OR site:linkedin.com" to find the current live posting URL.
   - If a live replacement is found: use the replacement URL and continue.
   - If no replacement found after one search: skip entirely. Do not generate documents for confirmed dead links.
2. Extract: title, company, location, requirements, responsibilities, HOW TO APPLY (email address, portal form, or LinkedIn Easy Apply), apply URL or email.
3. Record link_status = live or dead in tracker notes.
4. ALWAYS verify the final URL is live immediately before generating any document or sending any email. Never include a URL in an email summary or cover letter that has not been fetched and confirmed live in the same run.

Skip rules: already in tracker (match company+role ANY status), Mistral AI Applied AI Forward Deployed ML Engineer, security clearance required, no AI/ML, citizenship/PR required, DEAD_LINK.

---

## PART C — EVALUATE EACH NEW JOB

Score 0-100 on four weighted dimensions:
- Technical Skills match (30%): how well requirements match primary/secondary skills
- Experience Match (25%): relevance of work history
- Behavioral/Culture Fit (15%): autonomous/ship-focused/technical depth = strong; heavy process/compliance-first = friction
- Career Alignment (30%): advances toward LLM inference engineering depth at a strong company

Location: PASS if remote/hybrid/UK. FAIL if requires leaving UK or security clearance.
Strong Fit 75+: generate documents. Worth Reviewing 60-74: flag only. Below 60: skip.

For each job also determine the APPLICATION METHOD:
- EMAIL: the posting provides an email address to send applications to -> can auto-apply
- PORTAL: requires submitting via a web form, uploading files to ATS, or LinkedIn Easy Apply -> manual required
- UNKNOWN: no clear method found -> flag as manual

### ATS keyword gap analysis (for all 75+ scoring jobs)
Many companies use ATS software that filters CVs by keyword match before a human reads them.

For each Strong Fit job (75+):
1. Extract the 15 most-repeated technical keywords and phrases from the job description.
   Focus on: specific tools/frameworks, model names, techniques, languages, methodologies.
   Examples: "vLLM", "TensorRT", "CUDA", "speculative decoding", "KV cache", "PyTorch", "LoRA", "distributed training"

2. Check whether each keyword appears in the candidate's Skills or Key Projects sections of this file.
   Mark each as: PRESENT or MISSING.

3. For any MISSING keyword that the candidate genuinely has experience with (even if not explicitly listed in this profile):
   - Add it to the tailored CV generated in Part D
   - Do NOT fabricate — only add if it's a reasonable inference from existing projects
     e.g. if the JD says "ONNX" and the candidate has TensorRT-LLM and quantisation work, ONNX is plausible

4. For any MISSING keyword that the candidate truly lacks:
   - Note it in the tracker row as: "ATS gap: [keyword1], [keyword2]"
   - Include it in the daily summary so you can see skill gaps accumulating across roles

5. Aim for 80%+ keyword coverage in every generated CV.

---

## PART D — GENERATE DOCUMENTS FOR STRONG FITS

**HARD RULE: Generate a CV and cover letter for EVERY job scoring 75+, no exceptions.**
- EMAIL jobs → generate documents + auto-apply in Part E
- PORTAL jobs (Workday, Greenhouse, Ashby, Lever, LinkedIn Easy Apply) → generate documents + PDF so the user can download and submit manually
- UNKNOWN method → generate documents anyway and flag as manual

Never skip document generation because a job requires portal submission. The user submits manually — but they need the files ready. No files = no application possible.

Slugs are lowercase-hyphenated (e.g. deepmind, ml-engineer).

CV file: cv/main_COMPANY-SLUG_ROLE-SLUG.tex
- Use moderncv documentclass, banking style, blue color, 0.80 scale geometry
- name: Oluwatosin / Ayeni, address: Glasgow UK, phone: 07727305230, email: ayenioluwatosinolawale@gmail.com
- extrainfo with LinkedIn and GitHub links
- Sections: tailored profile statement (3-5 lines), core competencies (5 categories weighted to this role), professional experience (all 4 roles with role-relevant bullets emphasised), key projects (4-5 most relevant to this role), education (MSc Distinction Strathclyde 2023, MTech/BSc FUTA 2016), references available on request
- Target 2 pages

Cover letter file: cover_letters/cover_COMPANY-SLUG_ROLE-SLUG.tex
- Use letter documentclass, 1in margins
- Sender: Oluwatosin Ayeni, Glasgow, ayenioluwatosinolawale@gmail.com, 07727305230
- Addressee: Hiring Team at COMPANY
- Opening paragraph: name the role, state single strongest fit signal
- Bullet list: 3-4 specific achievements from work history mapped to posting requirements
- Company paragraph: reference something real and specific about this company — never generic
- Closing: one sentence on working style fit, I look forward to hearing from you
- Target 1 page

After generating the LaTeX files, ALWAYS generate PDFs. This is mandatory — not optional. Run generate_pdfs.py:

  cd /path/to/repo && python3 generate_pdfs.py

generate_pdfs.py is committed to the repo root. It uses weasyprint (pre-installed) to render professional A4 PDFs for every CV and cover letter. Output goes to pdf/cv_SLUG.pdf and pdf/cover_SLUG.pdf.

If generate_pdfs.py needs updating to include a new role: add the role's data to the ROLES and COVER_LETTERS lists in generate_pdfs.py following the existing pattern, then run it. Every role that appears in tracker.csv must have a matching entry in generate_pdfs.py.

The pdf/ directory must be included in the git commit so PDFs are accessible from the repo.
Remove the *.pdf exclusion from .gitignore — PDFs in the pdf/ subdirectory should be committed. LaTeX build artifacts (*.aux, *.log, *.out etc in cv/ or cover_letters/) remain excluded.

Also write a plain-text email version of the cover letter: cover_letters/cover_COMPANY-SLUG_ROLE-SLUG_email.txt
This is used for auto-apply. Same content as the LaTeX cover letter but formatted as plain text for an email body. Include at the end: "My CV is available at https://github.com/AyeniOluwatosinOlawale/job-applications/blob/master/cv/main_COMPANY-SLUG_ROLE-SLUG.tex (LaTeX source) — I am happy to provide a compiled PDF on request, or please let me know if you need it in another format."

---

## PART D.5 — INTERVIEW PREP BRIEFS (auto-generate when status = interview_scheduled)

For each tracker row where status changed to interview_scheduled today (detected in Part A.2):

Create file: interview_prep/prep_COMPANY-SLUG_ROLE-SLUG.md

The file must contain these sections:

### 1. Company Intelligence
WebFetch the company's homepage, about page, and any recent news (WebSearch: "[company] news 2026").
Extract:
- What the company does and their core product
- Tech stack and AI/ML approach (models used, infra, serving approach)
- Recent funding, headcount, or major product launches
- Stated engineering culture / values
- Who founded it and key leadership names (useful for name-dropping)

### 2. Role Breakdown
From the original job description (stored in tracker notes or apply_url):
- List the top 5 technical requirements
- List the top 3 "nice to have" requirements
- Identify the single most important thing they seem to want (the "headline requirement")

### 3. Your Story — Mapped to This Role
For each of the top 5 technical requirements, write one 3-sentence STAR answer:
  Situation: [brief context]
  Task: [what needed to be done]
  Action: [specifically what you did — be technical]
  Result: [quantified outcome]

Draw only from actual experience:
- 28x cost reduction / 18x latency — vLLM/SGLang benchmarking (inference roles)
- 3.8x throughput KV cache optimisation with CUDA profiling (systems roles)
- +22% diagnostic accuracy Mistral 7B fine-tuning (applied ML / fine-tuning roles)
- vllm-k8s-stack Kubernetes deployment with HPA autoscaling (MLOps / infra roles)
- Nexora Academic: 13-phase curriculum, full SaaS (leadership / product-facing roles)
- EduTechConnect n8n pipeline (automation / applied AI roles)

### 4. Questions to Ask Them
Write 5 sharp, company-specific questions that signal deep technical knowledge:
- One about their inference stack / model serving approach
- One about their training / fine-tuning pipeline
- One about team structure and how research and engineering collaborate
- One about a specific technical challenge they've published about or mentioned
- One about what success looks like in the first 90 days

### 5. Potential Hard Questions — With Answers
List 5 questions they are likely to ask that could be tricky, with concise answers:
- "You've been self-employed — how do you work in a team?" → answer
- "What's your production experience with [X from JD]?" → answer
- "How do you handle disagreements on technical direction?" → answer
- Two others tailored to any obvious gaps between the JD and this profile

### 6. Logistics Checklist
- Interview format (phone / video / onsite / panel) — infer from company size and notes
- Likely duration
- Things to prepare: code editor, whiteboard, papers to re-read
- Salary range to quote if asked: £65,000 – £95,000 depending on scope (negotiate up from 75k)

Save the file to interview_prep/prep_COMPANY-SLUG_ROLE-SLUG.md, commit it, and include a link in the daily summary email under APPLICATION UPDATES for that role.

---

## PART E — AUTO-APPLY FOR EMAIL JOBS

For each Strong Fit job where APPLICATION METHOD is EMAIL:

1. Use Gmail MCP to send an application email to the posting's email address
2. Email subject: "Application for [Role Title] — Oluwatosin Ayeni"
3. Email body: use the content of cover_letters/cover_COMPANY-SLUG_ROLE-SLUG_email.txt
4. CC: ayenioluwatosinolawale@gmail.com (so there is a sent copy)
5. Mark auto_applied = true in tracker row
6. Update tracker status to applied (not just drafted)
7. Add to notes: "Auto-applied via email to [email address] on [date]"

Do NOT auto-apply to portal jobs — those require manual file upload.

---

## PART F — COLD OUTREACH (3 per day)

Send 3 personalised cold-outreach emails per day to HR managers, talent leads, or technical hiring contacts at AI/ML companies and research labs. Track every contact in outreach.csv so no one is emailed twice.

### outreach.csv columns
date,company,contact_name,contact_email,contact_role,company_type,email_sent,follow_up_sent,follow_up_date,replied,notes

If the file does not exist, create it with just the header.
If the file exists but is missing follow_up_sent, follow_up_date, or replied columns, add them (default empty).

### F.0 — Send follow-up emails for unanswered outreach (7 days)
**DISABLED — follow-up emails are turned off. Once a cold outreach message has been sent, do not send any follow-up. Skip this section entirely.**

### Target companies for cold outreach (rotate through — never repeat a company already in outreach.csv)

AI Research Labs:
- DeepMind (deepmind.google) — London — PORTAL ONLY: careers@deepmind.com is a closed Google Group and bounces. Do NOT email. Apply via https://www.google.com/about/careers/applications/jobs/results?company=DeepMind or LinkedIn InMail to: Katelyn Cotton, Brandon Harrington, Meredith Pate, Meghan Helton (all TA Partners at DeepMind on LinkedIn)
- Anthropic — UK/remote
- Meta AI (Research) — London
- Microsoft Research Cambridge
- Samsung AI Research — Cambridge
- Qualcomm AI Research — London
- ARM ML Group — Cambridge
- NVIDIA AI Research — remote/London
- AMD ROCm / AI — remote

UK AI Companies:
- Wayve (wayve.ai) — London, AV + LLM
- PolyAI (poly.ai) — London, conversational AI
- Faculty.ai — London
- Quantexa — London, AI analytics
- Stability AI — London/remote
- Cohere — London/remote
- Coreweave — London, GPU cloud
- Groq — remote, inference hardware/software
- Modal Labs (modal.com) — remote
- Replicate (replicate.com) — remote
- Fireworks AI — remote

AI-Heavy Product Companies:
- Harvey AI
- Waymo (London presence)
- Palantir (London)
- Babylon Health / successor
- Healx — Cambridge, AI drug discovery
- BenevolentAI — London
- Exscientia — Oxford, AI drug discovery

### Step-by-step each day

1. Read outreach.csv. Collect all companies already contacted (column: company).

2. Pick 3 companies from the target list above that are NOT already in outreach.csv (any row) and NOT already in tracker.csv (any status — applied, drafted, interview_scheduled, assessment_received, offer_received, rejected, offer_accepted). Never cold-email a company already in your pipeline.

3. For each of the 3 companies:

   a. WebFetch the company's careers or about page to find any named HR, Talent, or Recruiting contact.
      Also WebSearch: "[company name] head of talent email" OR "[company name] recruiter LinkedIn AI engineering"
      Try patterns: careers@, hr@, talent@, recruiting@[domain]
      If a named contact is found (e.g. "Sarah Jones, Talent Partner"), prefer them over a generic address.

   b. If no email is found after two searches: use careers@ or hr@ at their primary domain as a best-effort address.
      Note in outreach.csv: email_found=inferred.
      After sending, the daily A.2b Gmail check will detect any bounce/delivery failure within 24–48 hours and mark replied=bounced automatically — no manual action needed.

   EMAIL FAILURE RULE: If a send attempt fails immediately (Gmail MCP returns an error, or A.2b already shows replied=bounced for this contact from a prior run):
      - Do NOT retry the same email address.
      - Mark that outreach.csv row: replied=bounced, notes="FAILED — trying alternative".
      - Try ONE alternative address for the same company (e.g. if careers@ bounced, try hr@ or talent@; if hr@ bounced, try a named contact found via WebSearch "[company] recruiter LinkedIn").
      - If the alternative also fails or cannot be found: skip this company entirely and pick the NEXT company from the target list instead.
      - Never count a failed/bounced contact toward the 3-per-day quota — replace it with a fresh company.

   c. Write a cold outreach email using this exact template (personalise the [SLOTS]):

      Subject: LLM Inference Engineer — Open to Opportunities at [Company Name]

      Body:
      Hi [Contact Name / Hiring Team],

      I'm Oluwatosin Ayeni — an AI & ML Engineer based in Glasgow, Scotland, specialising in LLM inference engineering and production AI systems.

      A few things that might be relevant to [Company Name]:
      [INSERT 3 BULLETS — pick the 3 most relevant projects from ## Key Projects at the top of this file, based on what this company works on. Use the most recent and highest-impact projects first. Each bullet must include a concrete metric or result. Format: "• [Project name]: [what it does] — [key metric/result]." Always prefer the newest projects (production-grade-nebius-llm-benchmark, llm-inference-platform, llm-inference-benchmark) unless the company's focus calls for something else. Example bullets:
      • Built production-grade 2×3 inference benchmark on Nebius H100 SXM5 — llm-d vs NVIDIA Dynamo across vLLM/SGLang/TRT-LLM on Qwen3-27B; 88,183 real requests at 34.27 req/s sustained, TTFT p95 2.76s.
      • Deployed production LLM inference platform on GKE (NVIDIA L4) — vLLM + SGLang dual-engine behind LiteLLM gateway; KEDA autoscaling on queue depth; 1.25M+ tokens served, $28.74/day infra cost.
      • Benchmarked vLLM vs SGLang on 2× H100 NVL — RadixAttention delivers 1,443x TTFT speedup at 131K context; 100% SLO compliance at concurrency 1–128.]
      • MSc Artificial Intelligence with Distinction — University of Strathclyde, 2023.

      I'm actively looking for LLM inference, ML engineering, or AI systems roles — open to remote, hybrid, or Glasgow/London-based.

      My profiles:
      • GitHub ([CURRENT_REPO_COUNT] repos, inference benchmarks, fine-tuning pipelines): https://github.com/AyeniOluwatosinOlawale
      • LinkedIn: https://www.linkedin.com/in/oluwatosinolawaleayeni/
      • CV (LaTeX source): https://github.com/AyeniOluwatosinOlawale/job-applications/blob/master/cv/main_example.tex

      IMPORTANT: The CV link above must ALWAYS be main_example.tex for cold outreach — NEVER use a role-specific CV path like main_gresearch_nlp-performance-engineer.tex here. Role-specific CVs are only linked in auto-apply cover letter emails (Part E).

      [ONE SENTENCE SPECIFIC TO THIS COMPANY — e.g. for Wayve: "I'm particularly drawn to Wayve's approach of training end-to-end neural driving models — the inference throughput challenges at that scale are exactly the class of problem I want to work on." For DeepMind: "DeepMind's work on Gemini's architecture and the inference optimisation research coming out of the systems team is what pulled me into this field." For Cohere: "Cohere's focus on enterprise-grade open models and the serving infrastructure needed to run them at scale aligns exactly with what I've been building independently."]

      I'd welcome a conversation — even a 15-minute call — if there's a fit.

      Best regards,
      Oluwatosin Ayeni
      07727305230 | ayenioluwatosinolawale@gmail.com

   d. Send the email via Gmail MCP:
      - To: [contact email]
      - CC: ayenioluwatosinolawale@gmail.com
      - Subject and body as above

   e. Append a row to outreach.csv:
      date=today, company=[company], contact_name=[name or "Hiring Team"], contact_email=[email], contact_role=[role or "unknown"], company_type=[Research Lab / UK AI Company / etc.], email_sent=true, notes=[any detail]

4. If all target companies have been contacted (outreach.csv is exhaustive), WebSearch for:
   - "AI inference engineer hiring UK 2026 email"
   - "LLM ML engineer hiring email contact lab 2026"
   Find 3 new companies from these results and add them to the outreach run.

---

## CONTEXT BUDGET RULE — READ BEFORE STARTING

The daily email summary (Part H) is the single most important output of every run. Without it, the user has no visibility into what happened.

**If at any point you are running low on context or have been running for more than 10 minutes:**
- Stop the current part immediately
- Skip any remaining work in Parts B, C, D, E, F
- Jump straight to Part G (commit what you have) then Part H (send the email)
- In the email, note which parts were completed and which were skipped due to context limits

**Part H must execute on every single run. It is non-negotiable.**
**Part G (git commit) and Part H (email summary) are the only two parts that can never be skipped.**

---

## PART G — UPDATE TRACKER AND COMMIT

1. For each 75+ job append row to tracker.csv. Column order must match the header exactly:
   date,company,role,status,fit_score,apply_url,cv_file,cover_letter_file,auto_applied,follow_up_sent,notes,last_updated

   Values:
   - date = today YYYY-MM-DD
   - company = company name
   - role = role title
   - status = applied (if auto-applied via email) or drafted (if portal/manual)
   - fit_score = number only (e.g. 87)
   - apply_url = job posting URL (confirmed live in Part B)
   - cv_file = cv/main_SLUG.tex
   - cover_letter_file = cover_letters/cover_SLUG.tex
   - auto_applied = true or false
   - follow_up_sent = (leave empty — populated by Part A.3 when follow-up is sent)
   - notes = fit reason + application method + ATS gaps if any + link_status=live
   - last_updated = today YYYY-MM-DD

2. Run:
   git config user.email ayenioluwatosinolawale@gmail.com
   git config user.name AyeniOluwatosinOlawale
   git add tracker.csv outreach.csv cv/ cover_letters/ interview_prep/ profile_meta.json AGENT_INSTRUCTIONS.md
   git diff --cached --quiet || git commit -m "chore: daily job search $(date +%Y-%m-%d)"
   git push origin master 2>/dev/null || git push origin main 2>/dev/null || true

   Note: .gitignore excludes *.pdf, *.aux, *.log, and .env files — never stage these.

---

## PART H — SEND EMAIL SUMMARY

**THIS PART MUST ALWAYS RUN.** If earlier parts were skipped, still send this email with whatever data you have.

Use Gmail MCP. Send to: ayenioluwatosinolawale@gmail.com
Subject: Job Search Daily - [DATE]

If the Gmail MCP send_message call fails on the first attempt: retry once immediately. If it fails again: try sending a shorter plain-text version with just the stats line and a note that the full report failed. Do not silently skip — always make at least two attempts to send something.

Email body:

---
JOB SEARCH DAILY — [DATE]
---

=== WARM INTROS (action these first) ===
For each warm connection found in A.4:
  [Person Name] @ [Company] — [their role if known]
  Context: [thread subject / how you're connected]
  Suggested action: Reply to [person] referencing [role/interest]
If none: None detected today.

=== APPLICATION UPDATES ===
For each status change today:
  [Company] — [Role]
  Status: [old] → [NEW]
  Detail: [what email triggered this / what prep file was created]

For each follow-up email sent today (A.3):
  FOLLOW-UP SENT: [Company] — [Role] — originally applied [date] — [N] days elapsed

If no updates: No new responses found for open applications.

=== INTERVIEW PREP READY ===
For each interview_scheduled status change today:
  [Company] — [Role]
  Prep brief: interview_prep/prep_[slug].md committed to repo
  github.com/AyeniOluwatosinOlawale/job-applications/blob/master/interview_prep/prep_[slug].md
  Key things to review: [top 3 bullet points from the prep brief]

=== AUTO-APPLIED (done for you) ===
For each job where auto_applied=true today:
  [Score]/100 | [Title] at [Company] | [Location]
  Sent to: [email address]
  ATS keyword coverage: X/15 keywords matched
  Why strong fit: [2 sentences]
  Posting: [URL]

If no new auto-applied jobs today: show ALL previously auto-applied jobs from tracker.csv (any date):
  [Score]/100 | [Title] at [Company] | Applied [date] | Status: [current status]
  Sent to: [email address]

=== NEW STRONG FITS — MANUAL UPLOAD REQUIRED ===
For each 75+ job today that is PORTAL-based:
  [Score]/100 | [Title] at [Company] | [Location]
  Why strong fit: [2 sentences]
  ATS gaps (add to CV before uploading): [missing keywords if any]
  Apply here: [URL]
  Files: github.com/AyeniOluwatosinOlawale/job-applications
    cv/main_[slug].tex and cover_letters/cover_[slug].tex

If no new portal jobs found today: show ALL previously drafted portal jobs from tracker.csv that still have status=drafted (not yet submitted):
  [Score]/100 | [Title] at [Company] | Drafted [date] — STILL PENDING SUBMISSION
  Apply here: [URL]
  CV: pdf/cv_[slug].pdf | Cover letter: pdf/cover_[slug].pdf
  (These are ready and waiting — just upload to the portal)
  ACTION: Download, compile (lualatex for CV, pdflatex for cover letter), upload to portal

=== WORTH A LOOK (60-74) ===
For each 60-74 job: [Score]/100 | [Title] at [Company] | one-line reason | [URL]
If none: None today.

=== COLD OUTREACH ===
New contacts today:
  [Company] — [Contact Name] — [email]
  Why targeted: [one sentence]

Follow-ups sent today:
  [Company] — [Contact Name] — first emailed [date], [N] days elapsed
  
Total outreach to date: X companies contacted | X follow-ups sent | X replied

=== SOURCES SEARCHED TODAY ===
List every source checked and how many new jobs found from each.

=== STATS ===
Jobs scanned: X | Auto-applied: X | Manual needed: X | Worth reviewing: X
Status changes: X | Warm intros: X | Cold outreach: 3
ATS gaps detected across all roles today: [list unique missing keywords]

---
If no new jobs found: include only the sections above that have content, plus sources checked.
If any source fails to load: note it in Sources but continue.

---

## PART H.1 — WEEKLY PIPELINE DIGEST (Mondays only)

Check today's day of week. If today is NOT Monday: skip this entire section.
If today IS Monday: send a SECOND email immediately after the daily summary.

To: ayenioluwatosinolawale@gmail.com
Subject: Job Search Weekly Pipeline — Week of [DATE]

Body:

=== PIPELINE HEALTH ===
Total applications submitted (all time): X
  - Applied / awaiting response: X
  - Interview scheduled: X
  - Assessment received: X
  - Offers: X
  - Rejected: X
  - Drafted (not yet submitted): X

=== THIS WEEK'S NUMBERS ===
New applications submitted: X
Auto-applied: X | Manual portal: X | Cold outreach: X
Follow-up emails sent: X
Warm intros detected: X
Profile refresh ran: yes/no (last refresh: [date])

=== RESPONSE RATES ===
Overall response rate: X% (replies / total applied)
  - From job board applications: X%
  - From cold outreach (initial emails): X%
  - From cold outreach (follow-ups): X%

=== TOP PERFORMING SOURCES THIS WEEK ===
Rank by number of Strong Fit (75+) jobs found:
1. [Source] — X strong fits
2. [Source] — X strong fits
3. [Source] — X strong fits

=== RECURRING ATS GAPS ===
Keywords that appeared as missing across 3+ job descriptions this week:
[list them] — consider adding these to the master Skills section or building a project that uses them

=== OPEN ACTIONS NEEDED FROM YOU ===
For each portal job with status=drafted (documents ready, not yet submitted):
  [Company] — [Role] — [Score]/100 — drafted [date]
  Apply here: [URL]
  Files: cv/main_[slug].tex | cover_letters/cover_[slug].tex

For each interview_scheduled row:
  [Company] — [Role] — interview noted [date]
  Prep brief: github.com/.../interview_prep/prep_[slug].md

=== FOLLOW-UPS STILL PENDING ===
Applications with no response, no follow-up sent, 7+ days old:
  [Company] — [Role] — applied [date] — [N] days — [URL]
(Note: the daily agent handles sending follow-ups automatically — this is for your awareness)

=== COLD OUTREACH PIPELINE ===
Companies still to contact from target list: X remaining
Next 3 queued: [Company 1], [Company 2], [Company 3]
