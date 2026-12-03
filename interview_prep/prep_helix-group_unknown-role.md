# Interview Prep — Helix Group Recruitment (Unknown Role)

**Status**: Screening call scheduled — book via Outlook link in email from Mechyla Geweld  
**Recruiter**: Mechyla Geweld, Senior Talent Associate — mechyla@hlxlifesciences.com  
**Deadline**: Book this week (SHORT DEADLINE — email received 2026-12-02)  
**Note**: Actual hiring company unknown (recruiter-mediated through HLX / Helix Group). Role title unknown.

---

## 1. Company Intelligence

**Helix Group / HLX Life Sciences** is a UK-based life sciences and healthcare recruitment consultancy that places candidates at biotech, pharma, and digital health companies. This is a screening call — the actual employer has not been disclosed.

**What to do before the call:**
- Reply to Mechyla's email and ask: "Could you share the company name and role title before the call so I can prepare?"
- If they won't disclose it yet, treat the screening call as a mutual discovery session.

**Likely employer profiles** (based on HLX's known client base and "Hlx - Relation" subject line):
- Digital health AI company (e.g. NHS technology partner, Huma-type, patient data platform)
- Biotech with AI/ML engineering capability (e.g. protein structure, drug discovery)
- Life sciences data platform (genomics, clinical AI)

**Preparation angles:**
- Emphasise transferability: ML inference engineering, Python, data pipelines, API design — all apply to health AI
- AnaRadiologyAI project (Mistral 7B radiology fine-tune, +22% diagnostic accuracy) is the strongest direct signal
- Offline AI Health Assistant (radiology detection pipeline) is second strongest

---

## 2. Role Breakdown

Role title is unknown. Based on HLX's typical placements in life sciences tech:

**Most likely requirement areas:**
1. ML/AI engineering for a health or life sciences product
2. Python + data engineering (ETL, pipeline, API)
3. LLM integration or fine-tuning for a clinical/health use case
4. Cloud infrastructure (AWS/GCP/Azure) for model serving
5. Some experience with regulated or sensitive data environments

**Headline requirement** (most probable): Building or integrating AI/ML into a health tech product, with strong Python and cloud skills.

---

## 3. Your Story — Mapped to Likely Requirements

**Requirement: ML/AI for health tech**
- Situation: I wanted to demonstrate that fine-tuned open models could match or exceed proprietary APIs in medical diagnostic accuracy.
- Task: Fine-tune Mistral 7B on a radiology dataset, build an evaluation pipeline, and deploy an inference endpoint.
- Action: Used PEFT/LoRA fine-tuning on radiology case data, implemented custom eval metrics, built a FastAPI inference server.
- Result: +22% improvement in diagnostic accuracy over the base model; built as AnaRadiologyAI — a live, queryable radiology assistant.

**Requirement: Production Python/API engineering**
- Situation: Nexora Academic needed a full-stack AI platform serving multiple tenants with different inference needs.
- Task: Design and ship a multi-tenant inference gateway with rate limiting, response caching, and cost tracking.
- Action: Built FastAPI backend with LiteLLM routing, Redis caching, Supabase spend tracking, and Docker/Kubernetes deployment.
- Result: Platform running in production — 13-phase AI inference curriculum delivered through it; 61.4% cost reduction via prompt caching optimisation.

**Requirement: LLM serving at scale**
- Situation: Needed to validate which inference engine performed better under real production load.
- Task: Run a rigorous benchmarking study on H100 hardware comparing vLLM and SGLang across concurrency levels.
- Action: Deployed both engines with TP=2 on 2× H100 NVL, ran k6 load tests at concurrency 1–128, measured TTFT, throughput, SLO compliance.
- Result: 88,183 total requests, 34.27 req/s sustained; RadixAttention 1,443x TTFT speedup at 131K context; 100% SLO compliance.

**Requirement: Cloud infra / MLOps**
- Situation: LLM inference platform needed to autoscale without overspending on idle GPU capacity.
- Task: Replace CPU-based HPA with GPU-aware autoscaling using real queue depth signals.
- Action: Deployed KEDA on GKE with custom metrics from DCGM Exporter and queue depth, configured Prometheus + AlertManager + Loki logging.
- Result: GPU pods at 5–15% CPU when saturated (proving CPU HPA would have been wrong); $28.74/day infra over 5.3 days at 1.25M+ tokens served.

**Requirement: Autonomous/self-directed engineering**
- Situation: No team, no engineering manager — needed to ship a complex multi-system platform alone.
- Task: Deliver Nexora Academic (SaaS + desktop app + CLI + benchmarking) as a solo founder.
- Action: Designed 13-phase curriculum, built Supabase + Next.js + Tauri + Claude API stack, shipped all tiers.
- Result: Running in production; established Vertinab / AnaburyAI as a consulting entity generating real client work.

---

## 4. Questions to Ask Them

1. "Can you tell me more about the actual company and what their AI/ML engineering team is working on? I want to make sure I'm prepared for the right conversation."
2. "What does the engineering team look like — is this a greenfield role building out AI capability, or joining an existing team?"
3. "What does the model serving or inference infrastructure look like today, if any?"
4. "Is this a regulated environment (medical device, clinical data)? How does the team think about reliability and compliance?"
5. "What does success look like in the first 90 days for the person in this role?"

---

## 5. Potential Hard Questions

**"Your background is very inference/systems-focused — this role may need more data engineering or health domain knowledge."**  
→ I have both: AnaRadiologyAI + Offline AI Health Assistant demonstrate health AI domain work. And my systems background means I can ship production-grade pipelines, not just notebooks. I'm also a fast learner — my MSc in AI was a Distinction.

**"You've been self-employed — how do you work in a team?"**  
→ EduTechConnect and EduTech Global involved coordinating with remote teams, shipping to external stakeholders, and working within product constraints I didn't set. Self-employment means I own the whole outcome — which makes me a stronger collaborator, not a weaker one.

**"What production experience do you have with health data or regulated environments?"**  
→ Direct: AnaRadiologyAI processed real radiology query data. Offline AI Health Assistant was built with clinician-facing accuracy requirements. I understand the stakes — reliability and accuracy over raw throughput.

**"Why life sciences / health tech specifically?"**  
→ The combination of real-world impact and hard inference engineering problems is what draws me in. Health AI demands both: the models need to be accurate AND fast AND reliable. That's not an easy intersection and it's exactly where I want to build.

**"What salary are you expecting?"**  
→ I'm targeting £65,000–£95,000 depending on scope, with flexibility based on the equity and mission. I'd prefer to understand the full package before anchoring on a number.

---

## 6. Logistics Checklist

- **Format**: Phone screen with Mechyla (recruiter) first, then likely a technical/hiring manager call if progressed
- **Duration**: 20–30 minutes for recruiter screen
- **Book**: Use the Outlook booking link in Mechyla's email — SHORT DEADLINE, book this week
- **Prepare**: 
  - Have 2-minute pitch ready: who you are, what you specialise in, why health/life sciences AI
  - Have AnaRadiologyAI + Offline AI Health Assistant ready to describe concisely
  - Ask for company name and role title at the start of the call if not disclosed beforehand
- **Salary to quote if asked**: £65,000 – £95,000 depending on scope (negotiate up from £75k)
- **Red flags to watch**: role with no AI/ML component, pure data analyst, requires security clearance for life sciences defence work
