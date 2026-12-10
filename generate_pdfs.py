#!/usr/bin/env python3
"""Generate PDF CVs and cover letters using weasyprint."""
import os
from weasyprint import HTML, CSS

OUTPUT = "/home/user/job-applications/pdf"
os.makedirs(OUTPUT, exist_ok=True)

CSS_CV = """
@page { size: A4; margin: 18mm 18mm 18mm 18mm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Helvetica Neue", Arial, sans-serif; font-size: 9.5pt; color: #222; line-height: 1.4; }
h1 { font-size: 22pt; font-weight: 700; color: #1a4a8a; letter-spacing: 0.5px; }
.subtitle { font-size: 9pt; color: #555; margin-top: 2px; }
.contact { font-size: 8.5pt; color: #444; margin-top: 4px; }
.contact a { color: #1a4a8a; text-decoration: none; }
hr.title-rule { border: none; border-top: 2px solid #1a4a8a; margin: 8px 0 12px; }
h2 { font-size: 10pt; font-weight: 700; color: #1a4a8a; text-transform: uppercase;
     letter-spacing: 1px; border-bottom: 1px solid #1a4a8a; padding-bottom: 2px; margin: 12px 0 6px; }
.entry { display: flex; gap: 10px; margin-bottom: 7px; }
.entry-left { min-width: 80px; max-width: 80px; font-size: 8pt; color: #666; text-align: right; padding-top: 1px; }
.entry-right { flex: 1; }
.entry-title { font-weight: 700; font-size: 9.5pt; }
.entry-org { font-style: italic; color: #444; font-size: 9pt; }
.entry-loc { color: #666; font-size: 8.5pt; }
ul { margin: 4px 0 0 14px; }
li { margin-bottom: 2px; font-size: 9pt; }
.cvitem { display: flex; gap: 8px; margin-bottom: 4px; font-size: 9pt; }
.cvitem-label { font-weight: 700; min-width: 110px; max-width: 110px; color: #1a4a8a; font-size: 8.5pt; }
.cvitem-val { flex: 1; }
a { color: #1a4a8a; text-decoration: none; }
.tagline { font-size: 9pt; color: #333; margin-bottom: 8px; line-height: 1.5; }
"""

CSS_CL = """
@page { size: A4; margin: 25mm 22mm 20mm 22mm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Helvetica Neue", Arial, sans-serif; font-size: 10.5pt; color: #222; line-height: 1.55; }
.sender { font-size: 9.5pt; color: #444; margin-bottom: 18px; }
.sender strong { display: block; font-size: 11pt; color: #1a4a8a; margin-bottom: 3px; }
.recipient { margin-bottom: 18px; font-size: 9.5pt; }
.date { margin-bottom: 18px; font-size: 9.5pt; color: #555; }
p { margin-bottom: 10px; }
ul { margin: 8px 0 10px 18px; }
li { margin-bottom: 6px; }
.closing { margin-top: 20px; }
a { color: #1a4a8a; text-decoration: none; }
.sig-links { font-size: 9pt; color: #555; margin-top: 6px; }
"""

# ── CV DATA ──────────────────────────────────────────────────────────────────

COMMON = {
    "name": "Oluwatosin Ayeni",
    "contact": "Glasgow, Scotland, UK &nbsp;·&nbsp; 07727305230 &nbsp;·&nbsp; ayenioluwatosinolawale@gmail.com<br>"
               '<a href="https://github.com/AyeniOluwatosinOlawale">github.com/AyeniOluwatosinOlawale</a> &nbsp;·&nbsp; '
               '<a href="https://www.linkedin.com/in/oluwatosinolawaleayeni/">linkedin.com/in/oluwatosinolawaleayeni</a>',
    "education": [
        ("2022–2023", "MSc Artificial Intelligence and Applications, <strong>Distinction</strong>", "University of Strathclyde", "Glasgow, UK"),
        ("2010–2016", "MTech / BSc Physics", "Federal University of Technology Akure", "Nigeria"),
    ],
    "repos": "43 public repos — <a href='https://github.com/AyeniOluwatosinOlawale'>github.com/AyeniOluwatosinOlawale</a>",
}

EXPERIENCE_FULL = """
<div class="entry">
  <div class="entry-left">Jan 2025–present</div>
  <div class="entry-right">
    <span class="entry-title">Founder &amp; Lead Engineer</span> — <span class="entry-org">Nexora Academic</span>, <span class="entry-loc">Glasgow, UK</span>
    <ul>
      <li>H100 NVL benchmark: vLLM v0.30 vs SGLang v0.5.20 — Qwen3-8B BF16, TP=2. Peak: 5,965 tok/s; RadixAttention: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 100% SLO compliance up to concurrency 128. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app</a></li>
      <li>Built <em>inference-optimizer</em>: production AI Inference Gateway — 3.87× faster (parallel execution), 61.4% cost reduction (prompt caching), 14× throughput (concurrency), 64.3% cheaper (model routing). 13 optimisations, 4 providers.</li>
      <li>Built <em>vllm-k8s-stack</em>: Kubernetes LLM serving — KV-cache-aware routing, HPA autoscaling on GPU pools, Prometheus/Grafana observability.</li>
      <li>Built <em>inference-harness</em>: unified benchmark framework spanning closed APIs + vLLM/SGLang/TensorRT-LLM with GPU profiling and live dashboard.</li>
      <li>Designed 13-phase AI Inference Engineering curriculum covering GPU architecture, CUDA optimisation, serving frameworks, and distributed inference.</li>
    </ul>
  </div>
</div>
<div class="entry">
  <div class="entry-left">Jan 2023–present</div>
  <div class="entry-right">
    <span class="entry-title">Founder &amp; AI Consultant</span> — <span class="entry-org">Vertinab / AnaburyAI Technology</span>, <span class="entry-loc">Glasgow, UK</span>
    <ul>
      <li>28× LLM cost reduction deploying Qwen2.5-7B on RTX 4090 via vLLM/SGLang with continuous batching and KV cache optimisation.</li>
      <li>CUDA KV cache kernel profiling with NVIDIA Nsight: identified memory bandwidth bottleneck; 3.8× throughput improvement; 18× latency reduction via continuous batching redesign.</li>
      <li>Fine-tuned Mistral 7B with LoRA/PEFT on radiology corpus: +22% diagnostic accuracy, −35% hallucination rate; deployed as production clinical inference API.</li>
    </ul>
  </div>
</div>
<div class="entry">
  <div class="entry-left">2024–present</div>
  <div class="entry-right">
    <span class="entry-title">Senior Software Engineer (Contract)</span> — <span class="entry-org">EduTechConnect / Stellar Labs</span>, <span class="entry-loc">Remote</span>
    <ul><li>Real-time NLP pipeline (WhatsApp → Zoho CRM → Supabase) with sub-500 ms end-to-end latency under concurrent load.</li></ul>
  </div>
</div>
<div class="entry">
  <div class="entry-left">Mar 2026–present</div>
  <div class="entry-right">
    <span class="entry-title">AI Automation Engineer</span> — <span class="entry-org">EduTech Global</span>, <span class="entry-loc">Remote</span>
    <ul><li>LLM-backed student chatbots with structured output extraction and multi-step reasoning for Ahmadu Bello and Babcock universities.</li></ul>
  </div>
</div>
<div class="entry">
  <div class="entry-left">2018–2022</div>
  <div class="entry-right">
    <span class="entry-title">Data Analyst</span> — <span class="entry-org">Bytelab Technologies Ltd</span>, <span class="entry-loc">Nigeria</span>
  </div>
</div>
"""

ROLES = [
    {
        "slug": "gresearch_nlp-performance-engineer",
        "title": "NLP Performance Engineer",
        "company": "G-Research",
        "tagline": "AI &amp; ML Engineer specialising in LLM inference optimisation and GPU performance engineering. Proven track record benchmarking vLLM and SGLang on H100 NVL — 1,443× TTFT speedup via RadixAttention, 5,965 tok/s peak. Deep expertise in CUDA kernel profiling, KV cache optimisation, continuous batching, and quantisation. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Inference Engines", "vLLM, SGLang, TensorRT-LLM, Hugging Face TGI, ONNX Runtime"),
            ("GPU &amp; CUDA", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth analysis, warp occupancy, KV cache CUDA ops"),
            ("Optimisation", "Speculative decoding, continuous batching, AWQ/GPTQ quantisation, tensor parallelism, KV cache-aware routing, prefix caching"),
            ("LLM Stack", "PyTorch, Transformers, PEFT/LoRA, flash attention, BFloat16/FP8, Qwen3, Mistral, Phi-4, Gemma 2"),
            ("Infrastructure", "Kubernetes (HPA, GPU node pools), Docker, Prometheus, Grafana, FastAPI, Python, TypeScript"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL 94 GB — Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("open-model-engine", "GPU-first inference benchmarking: vLLM, SGLang, TensorRT-LLM — CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
            ("inference-optimizer", "Production Inference Gateway: 3.87× faster, 61.4% cost reduction, 14× throughput. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("vllm-k8s-stack", "Kubernetes LLM serving: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("inference-harness", "Unified benchmark harness across closed + open APIs with GPU profiling. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
        ],
    },
    {
        "slug": "wayve_inference-optimisation",
        "title": "Staff ML Performance Engineer (Inference Optimisation)",
        "company": "Wayve",
        "tagline": "AI &amp; ML Engineer with deep expertise in LLM inference optimisation, CUDA kernel performance, and GPU serving infrastructure. Benchmarked vLLM and SGLang on H100 NVL — 5,965 tok/s peak throughput, 1,443× TTFT improvement via RadixAttention; profiled CUDA memory bandwidth bottlenecks to deliver 3.8× throughput gains. Experienced building production Kubernetes GPU stacks. Open to London relocation.",
        "competencies": [
            ("Inference Engines", "vLLM, SGLang, TensorRT-LLM, ONNX Runtime, Hugging Face TGI"),
            ("GPU &amp; CUDA", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth analysis, kernel fusion, KV cache ops, warp occupancy"),
            ("Optimisation", "Speculative decoding, continuous batching, KV cache optimisation, tensor parallelism TP=2/4, AWQ/GPTQ quantisation, prefix caching, flash attention"),
            ("ML &amp; Models", "PyTorch, PEFT/LoRA fine-tuning, Qwen3, Mistral, Phi-4, Gemma 2, BFloat16/FP8"),
            ("Infrastructure", "Kubernetes (HPA, GPU pools), Docker, Prometheus, Grafana, FastAPI, Python, GitHub Actions"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "2× H100 NVL 94 GB, NVLink 4.0, CUDA 13.4. Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. SLO 100%. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("vllm-k8s-stack", "Production Kubernetes LLM serving: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("open-model-engine", "GPU inference benchmarking: CUDA profiling, AWQ/GPTQ, speculative decoding, Pareto curves. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
            ("inference-optimizer", "Production Inference Gateway: 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("inference-harness", "Unified benchmark harness: closed + open engines, GPU profiling, live dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
        ],
    },
    {
        "slug": "perplexity_ai-inference-engineer",
        "title": "Member of Technical Staff (AI Inference Engineer)",
        "company": "Perplexity AI",
        "tagline": "AI Inference Engineer with production experience optimising LLM serving latency and throughput at GPU level. Benchmarked vLLM vs SGLang on H100 NVL — 1,443× TTFT speedup via RadixAttention, 5,965 tok/s peak. Built inference gateways delivering 3.87× latency reduction, 14× throughput, 61.4% cost reduction. Strong foundation in CUDA profiling, continuous batching, KV cache optimisation, and speculative decoding.",
        "competencies": [
            ("Inference Engines", "vLLM, SGLang, TensorRT-LLM, ONNX Runtime, Hugging Face Transformers"),
            ("GPU &amp; Performance", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth, warp utilisation, kernel fusion"),
            ("Optimisation", "Speculative decoding, continuous batching, prefix/RadixAttention caching, tensor parallelism, AWQ/GPTQ, flash attention, BFloat16/FP8"),
            ("Benchmarking", "End-to-end LLM serving benchmarks (throughput, TTFT, TPOT, SLO compliance), Pareto latency/cost curves, automated regression testing"),
            ("Infrastructure", "Kubernetes, Docker, FastAPI, Prometheus, Grafana, Python, TypeScript, PostgreSQL, Redis"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20, H100 NVL, Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("inference-optimizer", "Production Inference Gateway: 13 optimisations, 4 providers, 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("inference-harness", "Unified benchmark harness: closed + open APIs, GPU profiling, automated dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
            ("open-model-engine", "GPU inference benchmarking: CUDA profiling, AWQ/GPTQ, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
            ("vllm-k8s-stack", "Kubernetes LLM serving: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
        ],
    },
    {
        "slug": "anthropic_staff-inference-engineer",
        "title": "Staff Software Engineer, Inference",
        "company": "Anthropic",
        "tagline": "Staff-calibre AI Inference Engineer with expertise in distributed LLM serving, GPU optimisation, batching pipelines, and Kubernetes GPU infrastructure. Benchmarked H100 NVL — 5,965 tok/s peak, 1,443× TTFT speedup, 100% SLO compliance at concurrency 128. Built production inference gateways (3.87× faster, 14× throughput) and Kubernetes LLM serving stacks. Deep alignment with Anthropic's mission — I use Claude in production and build the same infrastructure layer that serves it.",
        "competencies": [
            ("Distributed Inference", "Tensor parallelism TP=2/4, pipeline parallelism, KV cache-aware routing, multi-node GPU orchestration, batching strategies (continuous, dynamic, chunked prefill)"),
            ("Inference Engines", "vLLM, SGLang, TensorRT-LLM, ONNX Runtime — benchmarking, profiling, production deployment"),
            ("GPU &amp; CUDA", "NVIDIA Nsight Systems/Compute, memory bandwidth profiling, kernel fusion, warp occupancy, BFloat16/FP8"),
            ("ML Infrastructure", "Kubernetes (HPA, GPU node pools), Docker, Prometheus, Grafana, FastAPI, Supabase, GitHub Actions, Python"),
            ("LLM Techniques", "Speculative decoding, prefix/RadixAttention caching, AWQ/GPTQ quantisation, flash attention, PEFT/LoRA, multi-provider routing"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "2× H100 NVL 94 GB, CUDA 13.4. vLLM v0.30 vs SGLang v0.5.20, Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("inference-optimizer", "Production Inference Gateway: multi-provider (Claude, GPT, Gemini), 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("vllm-k8s-stack", "Kubernetes LLM serving: vLLM, KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("inference-harness", "Unified benchmark harness: Anthropic, OpenAI, Gemini + vLLM, SGLang, TensorRT-LLM — GPU profiling, automated reporting. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
            ("open-model-engine", "GPU-first benchmarking: CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
        ],
    },
    {
        "slug": "doubleword_inference-research",
        "title": "Member of Technical Staff: Inference Research",
        "company": "Doubleword",
        "tagline": "AI Inference Research Engineer with production experience optimising LLM serving across vLLM, SGLang, and TensorRT-LLM on H100 and RTX 4090 hardware. Benchmarked 1,443× TTFT speedup via RadixAttention; profiled CUDA KV cache kernels for 3.8× throughput gain; ran end-to-end speculative decoding and quantisation experiments. Interested in multi-LoRA serving, memory-constrained GPU inference, and the research-to-production pipeline. MSc AI with Distinction, Strathclyde 2023.",
        "competencies": [
            ("Inference Engines", "vLLM, SGLang, TensorRT-LLM, ONNX Runtime, Hugging Face Transformers/TGI"),
            ("GPU &amp; CUDA", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth analysis, kernel fusion, warp occupancy, BFloat16/FP8"),
            ("Inference Research", "Speculative decoding, RadixAttention/prefix caching, AWQ/GPTQ quantisation, KV cache compression, multi-LoRA serving, flash attention, continuous batching"),
            ("LLM Fine-tuning", "PyTorch, PEFT/LoRA, Mistral 7B, Qwen3, Phi-4, Gemma 2 — full pipeline: data prep, training, eval, inference"),
            ("Infrastructure", "Kubernetes, Docker, FastAPI, Prometheus, Grafana, Python, GitHub Actions"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang, H100 NVL, Qwen3-8B BF16 TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("open-model-engine", "Inference benchmarking: vLLM, SGLang, TensorRT-LLM — CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
            ("inference-harness", "Unified benchmark harness: closed + open serving engines, GPU profiling, automated dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
            ("lab-vllm-omni", "vLLM-Omni phased inference lab: all 5 output modalities — text, audio, image, video, structured output. <a href='https://github.com/AyeniOluwatosinOlawale/lab-vllm-omni'>GitHub</a>"),
            ("My_finetuned_Phi-4", "Phi-4 LoRA fine-tuning: full pipeline — data prep, training, eval, inference. <a href='https://github.com/AyeniOluwatosinOlawale/My_finetuned_Phi-4'>GitHub</a>"),
        ],
    },
    {
        "slug": "leonardo_ai-platform-engineer",
        "title": "AI Platform Engineer",
        "company": "Leonardo UK",
        "tagline": "AI Platform Engineer with production experience deploying and operating LLM inference services on Kubernetes, building AI gateway infrastructure, and managing GPU workloads at scale. Benchmarked vLLM and SGLang on H100 NVL achieving 5,965 tok/s peak and 100% SLO compliance; built KV-cache-aware routing, HPA autoscaling, and Prometheus/Grafana observability stacks. Experienced designing multi-provider AI gateways with authentication, rate limiting, and model routing. Based in Glasgow — Edinburgh hybrid is ideal.",
        "competencies": [
            ("Inference &amp; Serving", "vLLM, SGLang, TensorRT-LLM, LiteLLM-style AI gateways, model routing, rate limiting, multi-provider API management"),
            ("Containers &amp; Orchestration", "Kubernetes (HPA, GPU node pools, resource quotas), Docker, Helm, container networking, pod security policies"),
            ("GPU &amp; Performance", "NVIDIA Nsight Systems/Compute, GPU utilisation monitoring, CUDA kernel profiling, tensor parallelism, KV cache optimisation, BFloat16/FP8"),
            ("Observability &amp; SRE", "Prometheus, Grafana, distributed tracing, SLO/SLA compliance monitoring, alerting, incident response"),
            ("Platform Engineering", "Python, Bash, FastAPI, PostgreSQL, Redis, GitHub Actions CI/CD, infrastructure as code, secure service design, authentication/access control"),
        ],
        "projects": [
            ("vllm-k8s-stack", "Production Kubernetes LLM serving: vLLM, KV-cache-aware routing, HPA GPU autoscaling, Prometheus/Grafana observability. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("inference-optimizer", "Production AI Gateway: 4 providers, authentication, model routing, rate limiting, caching, monitoring. 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang, H100 NVL — throughput, TTFT, TPOT, SLO compliance at concurrency 1–128. 100% SLO. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live dashboard</a>"),
            ("inference-harness", "Unified benchmark harness: closed + open APIs, GPU profiling, automated reporting. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
        ],
    },
    {
        "slug": "msr-cambridge_ml-research-engineer",
        "title": "Senior Machine Learning Research Engineer",
        "company": "Microsoft Research Cambridge",
        "tagline": "AI &amp; ML Engineer specialising in LLM training, fine-tuning, inference, and evaluation at GPU scale. Full pipeline experience: LoRA/PEFT on Phi-4, Qwen3, Mistral 7B — data prep, training loop, evaluation, production deployment. H100 NVL benchmarks: 5,965 tok/s peak, 1,443× TTFT speedup via RadixAttention, 100% SLO compliance. Built automated benchmark harness spanning closed APIs and open serving engines. MSc Artificial Intelligence, Distinction, University of Strathclyde 2023. Open to relocating to Cambridge.",
        "competencies": [
            ("ML Training &amp; Fine-tuning", "PyTorch, PEFT/LoRA, Mistral 7B, Phi-4, Qwen3, Gemma 2 — full pipeline: data prep, training loop, eval, serving; multi-GPU (TP=2/4)"),
            ("Inference &amp; Serving", "vLLM, SGLang, TensorRT-LLM, KV cache optimisation, speculative decoding, continuous batching, prefix caching, AWQ/GPTQ"),
            ("Evaluation &amp; Benchmarking", "Automated harness across closed/open APIs; TTFT, TPOT, throughput, SLO metrics; GPU profiling with NVIDIA Nsight"),
            ("GPU &amp; Systems", "CUDA kernel profiling, memory bandwidth analysis, warp occupancy, BFloat16/FP8, multi-GPU parallelism, RTX 4090 and H100 NVL"),
            ("Infrastructure", "Kubernetes (HPA, GPU pools), Docker, Prometheus, Grafana, FastAPI, Python, GitHub Actions CI/CD"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL 94 GB, Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("My_finetuned_Phi-4", "Phi-4 LoRA fine-tuning on Cosmopedia: full pipeline — data prep, LoRA adapter training, evaluation metrics, inference benchmarking. <a href='https://github.com/AyeniOluwatosinOlawale/My_finetuned_Phi-4'>GitHub</a>"),
            ("Qwen3-TinyStories", "Complete Qwen3-based LM: tokeniser training, architecture config, training loop, generation evaluation. <a href='https://github.com/AyeniOluwatosinOlawale/Qwen3-TinyStories-Tokenizer-Model-Training'>GitHub</a>"),
            ("Offline AI Health Assist.", "Mistral 7B fine-tuned on radiology corpus: +22% diagnostic accuracy, −35% hallucination rate; production clinical inference API. <a href='https://github.com/AyeniOluwatosinOlawale/Offline-AI-Assisted-Health-Diagnosis'>GitHub</a>"),
            ("inference-harness", "Unified benchmark harness: closed + open serving engines (vLLM, SGLang, TensorRT-LLM), GPU profiling (Nsight), automated evaluation dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
        ],
    },
    {
        "slug": "doubleword_senior-infra-engineer",
        "title": "Senior Infrastructure Engineer (LLM Inference Systems)",
        "company": "Doubleword",
        "tagline": "Infrastructure Engineer specialising in LLM serving systems: batch inference throughput, request routing, and GPU cluster operations. Built and operated production Kubernetes LLM stacks achieving 5,965 tok/s peak on 2× H100 NVL with 100% SLO compliance at concurrency 128; KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana/Loki/AlertManager. Profiled CUDA kernel bottlenecks for 3.8× throughput gains and 18× latency reduction.",
        "competencies": [
            ("Inference Infrastructure", "vLLM, SGLang, TensorRT-LLM, batch inference pipelines, request scheduling, KV-cache-aware load balancing, KEDA autoscaling"),
            ("Kubernetes &amp; Platform", "Kubernetes (HPA, GPU node pools), Docker, Velero backup, Prometheus/Grafana/Loki/AlertManager, KEDA, GitHub Actions"),
            ("GPU &amp; Performance", "CUDA kernel profiling (NVIDIA Nsight Systems/Compute), memory bandwidth, tensor parallelism, BFloat16/FP8, continuous batching"),
            ("Cloud &amp; Serving", "RunPod, Vast.ai, LiteLLM gateway, FastAPI, multi-provider model routing, structured output"),
            ("Languages", "Python (primary), TypeScript, SQL; Rust (in progress — building inference tooling)"),
        ],
        "projects": [
            ("llm-inference-platform", "Production LLM serving on RunPod and Vast.ai: vLLM + SGLang + LiteLLM gateway, KEDA autoscaling, Prometheus/Grafana/Loki/AlertManager, Velero backup. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("vllm-k8s-stack", "Production Kubernetes LLM serving: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang, H100 NVL — 5,965 tok/s peak, 100% SLO compliance. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("inference-optimizer", "Production Inference Gateway: 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
        ],
    },
    {
        "slug": "inworldai_ml-engineer-serving",
        "title": "Staff/Principal Machine Learning Engineer (Serving/Inference)",
        "company": "Inworld AI",
        "tagline": "Production-focused ML engineer with deep hands-on experience in LLM inference optimisation, GPU serving infrastructure, and multimodal AI systems. Benchmarked vLLM v0.30 and SGLang v0.5.20 on dual NVIDIA H100 NVL 94GB — 5,965 tok/s throughput and 1,443× TTFT speedup via RadixAttention at 131K-token context. Delivered 28× cost reduction via continuous batching and KV-cache optimisation. Built multimodal inference lab covering all 5 output modalities. UK Remote.",
        "competencies": [
            ("Inference Serving", "vLLM, SGLang, TensorRT-LLM, LiteLLM — multi-modal serving pipelines (text, audio, image, structured output)"),
            ("GPU / Systems", "CUDA kernel optimisation, NVIDIA Nsight, KV-cache tuning, speculative decoding, continuous batching, quantisation (AWQ)"),
            ("MLOps / K8s", "Kubernetes, KEDA autoscaling, Prometheus/Grafana/Loki, HPA, Velero backup, RunPod, Vast.ai"),
            ("LLM / Frameworks", "PyTorch, PEFT/LoRA fine-tuning (Mistral 7B, Phi-4, Qwen3, Gemma 2), RAG, LangChain, Claude API"),
            ("Engineering", "Python, FastAPI, Docker, Redis, PostgreSQL, n8n, GitHub Actions, Next.js, TypeScript"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20, 2× H100 NVL 94GB, Qwen3-8B BF16 TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. 100% SLO at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("lab-vllm-omni", "vLLM-Omni phased inference lab: all 5 output modalities — text, audio, image, video, structured output. <a href='https://github.com/AyeniOluwatosinOlawale/lab-vllm-omni'>GitHub</a>"),
            ("llm-inference-platform", "Production serving on RunPod and Vast.ai: vLLM + SGLang + LiteLLM gateway, KEDA autoscaling, Prometheus/Grafana/Loki. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("inference-optimizer", "Production Inference Gateway: 3.87× speed, 61.4% cost reduction, 64.3% cheaper routing, 14× throughput. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("open-model-engine", "GPU-first inference benchmarking: CUDA profiling, quantization, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
        ],
    },
    {
        "slug": "doubleword_inference-systems",
        "title": "Member of Technical Staff: Inference Systems",
        "company": "Doubleword",
        "tagline": "AI Inference Systems Engineer with production experience building distributed LLM serving infrastructure, GPU-backed Kubernetes stacks, and high-throughput batching pipelines. H100 NVL benchmarks: 5,965 tok/s peak, 100% SLO compliance at concurrency 128. KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. Profiled CUDA bottlenecks for 3.8× throughput improvement. Strong Python, growing Rust interest; PostgreSQL at production scale.",
        "competencies": [
            ("Inference Systems", "vLLM, SGLang, TensorRT-LLM, distributed batch inference, job scheduling, request routing, KV-cache-aware load balancing"),
            ("Infrastructure", "Kubernetes (HPA, GPU node pools), Docker, Prometheus, Grafana, GitHub Actions, FastAPI"),
            ("GPU &amp; Performance", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth, BFloat16/FP8, tensor parallelism"),
            ("Data &amp; Storage", "PostgreSQL, Supabase, Redis — high-load query optimisation, schema design, real-time observability"),
            ("Languages", "Python (primary), TypeScript, SQL; Rust (learning — building inference tooling)"),
        ],
        "projects": [
            ("vllm-k8s-stack", "Production Kubernetes LLM serving: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang, H100 NVL, Qwen3-8B BF16 TP=2. Peak: 5,965 tok/s. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("inference-optimizer", "Production Inference Gateway: 13 optimisations, 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("inference-harness", "Unified benchmark harness: closed + open serving engines, GPU profiling. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
        ],
    },
    {
        "slug": "nebius_ml-engineer-llm-inference",
        "title": "ML Engineer, LLM Training &amp; Inference Optimization",
        "company": "Nebius",
        "tagline": "ML Engineer with production experience in LLM training, fine-tuning, and inference optimisation across H100 NVL and RTX 4090 hardware. Benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL — 1,443× TTFT speedup via RadixAttention, 5,965 tok/s peak, 100% SLO compliance at concurrency 128. Full LLM lifecycle: LoRA/PEFT fine-tuning (Mistral 7B, Phi-4, Qwen3), trained LM from scratch, AWQ/GPTQ quantisation, CUDA KV cache profiling. Open to London, Amsterdam, or remote-Europe.",
        "competencies": [
            ("LLM Inference &amp; Training", "vLLM, SGLang, TensorRT-LLM, ONNX Runtime; PyTorch, PEFT/LoRA, Transformers; BFloat16/FP8"),
            ("GPU &amp; CUDA Optimisation", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth analysis, warp occupancy, KV cache ops"),
            ("Inference Research", "Speculative decoding, continuous batching, RadixAttention/prefix caching, AWQ/GPTQ quantisation, flash attention, tensor parallelism"),
            ("LLM Architecture", "MHA/GQA/MLA, Dense vs MoE, VRAM modelling, tokeniser training, Qwen3, Mistral, Phi-4, Gemma 2"),
            ("Infrastructure &amp; Serving", "Kubernetes (HPA, GPU pools), Docker, Prometheus, Grafana, FastAPI, Python, GitHub Actions"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL 94 GB, Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("inference-harness", "Unified benchmark harness spanning closed APIs + vLLM/SGLang/TensorRT-LLM with GPU profiling and live dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
            ("phase3-model-architecture", "Model architecture labs: transformer internals, GQA/MQA/MLA, Dense vs MoE, VRAM modelling, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/phase3-model-architecture'>GitHub</a>"),
            ("Qwen3-TinyStories", "LM trained from scratch: tokeniser training, architecture config, training loop, generation evaluation. <a href='https://github.com/AyeniOluwatosinOlawale/Qwen3-TinyStories-Tokenizer-Model-Training'>GitHub</a>"),
            ("My_finetuned_Phi-4", "Phi-4 LoRA fine-tuning on Cosmopedia: full pipeline — data prep, training, evaluation, inference. <a href='https://github.com/AyeniOluwatosinOlawale/My_finetuned_Phi-4'>GitHub</a>"),
        ],
    },
    {
        "slug": "fractile_ml-runtime-engineer",
        "title": "ML Runtime Engineer",
        "company": "Fractile",
        "tagline": "ML Runtime Engineer with deep hands-on experience in vLLM and SGLang runtime integration, KV cache kernel profiling, and paged attention characterisation. Benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL — 1,443× TTFT speedup, 5,965 tok/s peak, 100% SLO compliance. Profiled CUDA KV cache ops on RTX 4090 with NVIDIA Nsight: identified memory bandwidth bottleneck, 3.8× throughput improvement, 18× latency reduction. Open to London or Bristol relocation.",
        "competencies": [
            ("Inference Runtimes", "vLLM, SGLang, TensorRT-LLM, ONNX Runtime — integration, profiling, KV cache management, paged attention"),
            ("GPU &amp; CUDA", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth analysis, warp occupancy, kernel access patterns, BFloat16/FP8"),
            ("KV Cache &amp; Attention", "Paged attention scheduling, KV block eviction, prefix/RadixAttention caching, memory pressure characterisation, flash attention"),
            ("Inference Research", "Speculative decoding, continuous batching, AWQ/GPTQ quantisation, tensor parallelism, GQA/MQA/MLA architectures"),
            ("Infrastructure", "Kubernetes (HPA, GPU pools), Docker, Prometheus, Grafana, FastAPI, Python"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20, 2× H100 NVL 94 GB, Qwen3-8B BF16, TP=2. Characterised paged attention and KV cache scheduling under memory pressure at 131K-token context. RadixAttention: 1,443× TTFT speedup. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("open-model-engine", "GPU inference benchmarking: CUDA profiling, AWQ/GPTQ, speculative decoding experiments. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
            ("phase2-llm-inference-deep-dive", "CUDA KV cache kernel profiling: memory bandwidth bottleneck identification, 3.8× throughput improvement, 18× latency reduction. <a href='https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive'>GitHub</a>"),
            ("phase3-model-architecture", "Transformer internals, GQA/MQA/MLA attention variants, VRAM modelling, speculative decoding experiments. <a href='https://github.com/AyeniOluwatosinOlawale/phase3-model-architecture'>GitHub</a>"),
            ("vllm-k8s-stack", "Production Kubernetes LLM serving: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
        ],
    },
    {
        "slug": "fuseenergy_ai-inference-engineer",
        "title": "AI Inference Engineer",
        "company": "Fuse Energy",
        "tagline": "Founding-calibre AI Inference Engineer with deep expertise in production LLM serving, autoscaling infrastructure, and performance optimisation. Built and ran complete GKE inference platform (NVIDIA L4 24 GB): vLLM 0.32.0 + SGLang 0.5.20 serving Qwen3 8B AWQ and Llama 3.1 8B AWQ; LiteLLM Proxy gateway with least-busy routing, A/B weighted round-robin, Redis response cache, and PostgreSQL spend tracking; KEDA autoscaling on queue depth; 27-target Prometheus + Grafana + AlertManager + Loki. LIVE: 723 requests, 1.25M+ tokens, $28.74/day. H100 NVL benchmarks: 5,965 tok/s peak, 1,443× TTFT speedup via RadixAttention, 100% SLO compliance at concurrency 128. Experienced owning the full serving stack — from hardware utilisation and KV cache tuning to routing policies, SLA enforcement, and capacity planning.",
        "competencies": [
            ("Inference Serving", "vLLM, SGLang, TensorRT-LLM, LiteLLM Proxy — production deployment, benchmarking, routing, SLA management"),
            ("Serving Optimisation", "KV cache management, continuous batching, quantisation (AWQ/GPTQ), speculative decoding, prefix caching"),
            ("Autoscaling &amp; Capacity", "KEDA autoscaling on queue depth, HPA on GPU node pools, Kubernetes, capacity planning, cost-efficiency tuning"),
            ("GPU &amp; Profiling", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, VRAM utilisation, BFloat16/FP8, DCGM Exporter"),
            ("Observability &amp; Ops", "Prometheus, Grafana, AlertManager, Loki, FluentBit, per-node weight caching, Argo CD GitOps, Terraform"),
        ],
        "projects": [
            ("llm-inference-platform (GKE)", "Production LLM serving on GKE: vLLM 0.32.0 + SGLang 0.5.20, KEDA autoscaling, LiteLLM Proxy gateway, 27-target Prometheus stack. 723 requests, 1.25M+ tokens, $28.74/day. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "2× H100 NVL 94 GB, CUDA 13.4. vLLM vs SGLang, Qwen3-8B BF16, TP=2. 1,443× TTFT speedup. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live dashboard</a>"),
            ("vllm-k8s-stack", "Production K8s LLM serving: vLLM, KV-cache-aware routing, HPA autoscaling, GPU node management. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("open-model-engine", "GPU inference benchmarking: vLLM, SGLang, TensorRT-LLM; CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
            ("inference-optimizer", "13-optimisation Inference Gateway: 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
        ],
    },
    {
        "slug": "hcompany_research-engineer-inference",
        "title": "Research Engineer, Model Inference &amp; Serving",
        "company": "H Company",
        "tagline": "Research Engineer specialising in end-to-end LLM inference stack ownership and multimodal serving. Benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL — 1,443× TTFT speedup via RadixAttention, 5,965 tok/s peak. Built lab-vllm-omni covering all 5 output modalities; inference-optimizer production gateway (3.87× throughput, 61.4% cost reduction). Excited by frontier multimodal agentic inference challenges. Happy to be in London office 3 days/week; open to relocation.",
        "competencies": [
            ("Inference Engines", "vLLM, SGLang, TensorRT-LLM, ONNX Runtime — benchmarking, profiling, production deployment"),
            ("Multimodal Serving", "vLLM-Omni, all 5 modalities (text, audio, image, video, structured output); memory pressure and scheduling characterisation"),
            ("GPU &amp; CUDA", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth analysis, KV cache ops, tensor parallelism"),
            ("Inference Techniques", "RadixAttention/prefix caching, continuous batching, speculative decoding, AWQ/GPTQ, flash attention, KV-cache-aware routing"),
            ("Infrastructure", "Kubernetes (HPA, GPU pools), Docker, Prometheus, Grafana, FastAPI, Python — production inference platforms"),
        ],
        "projects": [
            ("lab-vllm-omni", "vLLM-Omni phased inference lab: all 5 output modalities — text, audio, image, video, structured output. Characterised throughput, memory pressure, and scheduling behaviour across modalities. <a href='https://github.com/AyeniOluwatosinOlawale/lab-vllm-omni'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20, 2× H100 NVL 94 GB, Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup (39 ms vs 55,565 ms). Peak: 5,965 tok/s. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("inference-optimizer", "Production Inference Gateway: 3.87× throughput, 61.4% cost reduction, 64.3% cheaper multi-provider routing. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("llm-inference-platform", "Production LLM serving: vLLM + SGLang + LiteLLM gateway on RunPod/Vast.ai, KEDA autoscaling, Prometheus/Grafana/Loki. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("open-model-engine", "GPU-first inference benchmarking: CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
        ],
    },
    {
        "slug": "anthropic_staff-inference-engineer-london",
        "title": "Staff Software Engineer, Inference",
        "company": "Anthropic (London)",
        "tagline": "Staff-calibre AI Inference Engineer with proven expertise in distributed LLM serving, GPU infrastructure, and production ML systems at scale. Benchmarked vLLM and SGLang on H100 NVL — 5,965 tok/s peak throughput, 1,443× TTFT speedup via prefix caching, 100% SLO compliance at concurrency 128. Built production LLM inference platform on GKE (NVIDIA L4, 723 requests, 1.25M+ tokens) and Inference Gateways delivering 14× throughput and 3.87× latency improvement. Deep expertise in batching, KV cache optimisation, routing, and Kubernetes GPU infrastructure. Ready to relocate to London.",
        "competencies": [
            ("Distributed Inference", "Tensor parallelism (TP=2), pipeline parallelism, KV cache-aware routing, multi-node GPU orchestration, batching strategies (continuous, dynamic, chunked prefill)"),
            ("Inference Engines", "vLLM (PagedAttention, continuous batching), SGLang (RadixAttention, prefix caching), TensorRT-LLM, LiteLLM Proxy — production deployment and benchmarking"),
            ("ML Infrastructure", "Kubernetes (HPA/KEDA), GKE, Docker, Prometheus/Grafana, Argo CD/Rollouts, Terraform, Traefik, Redis, PostgreSQL, GitHub Actions"),
            ("GPU &amp; CUDA", "NVIDIA Nsight Systems/Compute, memory bandwidth profiling, DCGM Exporter, BFloat16/AWQ quantisation, NVIDIA L4/H100 NVL production experience"),
            ("LLM Systems", "Speculative decoding, multi-provider routing, A/B weighted round-robin, Redis response caching, KEDA autoscaling on GPU queue depth, output scrubbing"),
        ],
        "projects": [
            ("llm-inference-platform (GKE)", "Production on NVIDIA L4, vLLM + SGLang, LiteLLM gateway, KEDA autoscaling, 27-target Prometheus stack, Argo CD GitOps, Traefik TLS. LIVE: 723 req, 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "2× H100 NVL 94 GB, CUDA 13.4. vLLM v0.30 vs SGLang v0.5.20, Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup. Peak: 5,965 tok/s. SLO 100% at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("inference-optimizer", "Production Inference Gateway: 13 optimisations, multi-provider (Claude, GPT, Gemini), 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("vllm-k8s-stack", "Kubernetes LLM serving: vLLM, KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("open-model-engine", "GPU-first inference benchmarking: vLLM, SGLang, TensorRT-LLM, CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
        ],
    },
    {
        "slug": "anthropic_cluster-infrastructure-engineer",
        "title": "Staff Cluster Infrastructure Engineer",
        "company": "Anthropic (London)",
        "tagline": "Staff-calibre ML Infrastructure Engineer with hands-on experience designing and operating production GPU clusters, Kubernetes serving stacks, and observability infrastructure at scale. Built a full GKE GPU cluster (NVIDIA L4 24GB) with Terraform IaC, KEDA autoscaling on GPU queue depth, 27-target Prometheus + DCGM stack, Argo CD GitOps, NetworkPolicy default-deny, and Kyverno pod security — serving 723 live requests and 1.25M+ tokens over 5.3 days. CUDA-level hardware profiling on H100 NVL (Nsight Systems/Compute) achieving 1,443× TTFT speedup. Committed to building the reliable infrastructure that makes Claude possible.",
        "competencies": [
            ("Kubernetes &amp; Cluster Ops", "GKE, HPA/KEDA autoscaling (GPU queue depth), Argo CD GitOps, Argo Rollouts canary, NetworkPolicy default-deny, Kyverno pod security, Velero backup, namespace resource quotas"),
            ("Infrastructure as Code", "Terraform (GKE cluster, node pools, networking, IAM, GCS), Helm charts, GitHub Actions CI/CD, declarative GitOps pipelines"),
            ("GPU Infrastructure", "NVIDIA L4/H100 NVL production experience, DCGM Exporter, BFloat16/AWQ quantisation, CUDA-level memory profiling, Nsight Systems/Compute, NVLink topology awareness"),
            ("Observability", "27-target Prometheus stack, Grafana dashboards, AlertManager (6 rules), Loki + FluentBit DaemonSet, KEDA queue-depth metrics, DCGM GPU telemetry"),
            ("Networking &amp; Security", "Traefik TLS ingress, NetworkPolicy default-deny, cert-manager, Kyverno admission control, least-privilege RBAC, mTLS service mesh patterns"),
        ],
        "projects": [
            ("llm-inference-platform (GKE)", "Full production GPU cluster: Terraform IaC, NVIDIA L4, KEDA queue-depth autoscaling, Argo CD GitOps, Argo Rollouts canary, Traefik TLS, NetworkPolicy default-deny, Kyverno pod security, 27-target Prometheus + Loki. LIVE: 723 req, 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "CUDA-level profiling on 2× H100 NVL 94 GB (NVLink 4.0, CUDA 13.4). Nsight Systems/Compute kernel analysis. 1,443× TTFT speedup. 5,965 tok/s peak. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("vllm-k8s-stack", "Kubernetes LLM serving: KV-cache-aware routing, HPA/KEDA autoscaling, hostPath weight caching (5 min cold → 30 s cached), Prometheus/Grafana/AlertManager, Argo CD GitOps. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("inference-optimizer", "Production AI Gateway: 13 optimisations, multi-provider (Claude, GPT, Gemini), 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("open-model-engine", "GPU-first infrastructure benchmarking: vLLM, SGLang, TensorRT-LLM, CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
        ],
    },
    {
        "slug": "cohere_inference-infrastructure",
        "title": "Staff Software Engineer, Inference Infrastructure",
        "company": "Cohere",
        "tagline": "Staff-level infrastructure engineer specialising in LLM inference serving at production scale. Designed and operated a full GKE production stack (vLLM + SGLang + LiteLLM Proxy, KEDA autoscaling, 27-target Prometheus, Argo CD GitOps, Terraform IaC) serving 1.25M+ tokens. Benchmarked vLLM and SGLang on 2× NVIDIA H100 NVL 94 GB — 5,965 tok/s peak, 1,443× TTFT speedup via RadixAttention prefix caching, 100% SLO compliance at concurrency 128. Deep expertise in distributed systems, Kubernetes GPU ops, and multi-model routing at scale. Open to London hybrid.",
        "competencies": [
            ("Inference Infrastructure", "vLLM, SGLang, TensorRT-LLM, LiteLLM Proxy; production LLM serving at scale — routing, load balancing, fault tolerance, multi-tenant isolation"),
            ("Kubernetes &amp; GPU Ops", "GKE, Helm, Argo CD, Argo Rollouts, KEDA (queue-depth autoscaling), Traefik TLS ingress, Kyverno pod security, NetworkPolicy; NVIDIA L4 and H100 GPU node management"),
            ("Distributed Systems", "Multi-instance request routing, A/B weighted round-robin, Redis response caching, PostgreSQL spend tracking; designed for horizontal scale"),
            ("Observability &amp; Reliability", "27-target Prometheus stack, Grafana 13, AlertManager, Loki, FluentBit DaemonSet, NVIDIA DCGM Exporter — full GPU observability in production"),
            ("Languages &amp; Tooling", "Python, Golang (scripting and tooling), C++ (CUDA kernel profiling), Terraform IaC, Docker, FastAPI, GitHub Actions, SQL"),
        ],
        "projects": [
            ("llm-inference-platform (GKE)", "Production LLM serving: vLLM + SGLang + LiteLLM Proxy on GKE; KEDA autoscaling; 27-target Prometheus; Argo CD GitOps; Terraform IaC. 723 live requests, 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang, 2× H100 NVLink, Qwen3-8B BF16 TP=2. 5,965 tok/s peak; 1,443× TTFT speedup. Live: <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>inference-web-theta.vercel.app</a>"),
            ("vllm-k8s-stack", "Production Kubernetes LLM serving: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("inference-optimizer", "Production AI Inference Gateway: 3.87× faster, 61.4% cost reduction, 14× throughput, 64.3% cheaper via model routing. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("inference-harness", "Unified benchmarking harness for Anthropic, OpenAI, Gemini, vLLM, SGLang, TRT-LLM with GPU profiling. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
        ],
    },
    {
        "slug": "nebius_token-factory",
        "title": "Senior ML Engineer (Token Factory)",
        "company": "Nebius",
        "tagline": "Senior ML Engineer specialising in LLM inference serving, speculative decoding, and production model deployment. Benchmarked vLLM and SGLang on 2× NVIDIA H100 NVL 94 GB — 1,443× TTFT speedup via RadixAttention prefix caching, 5,965 tok/s peak. Delivered 28× cost reduction via continuous batching and KV cache optimisation. Experienced across the full model lifecycle: pre-training, LoRA/PEFT fine-tuning, AWQ/GPTQ quantisation, speculative decoding, and production serving. Open to London hybrid or UK remote.",
        "competencies": [
            ("LLM Inference &amp; Serving", "vLLM, SGLang, TensorRT-LLM, LiteLLM Proxy; speculative decoding, continuous batching, KV cache optimisation, PagedAttention, RadixAttention, prefix caching"),
            ("Model Efficiency", "AWQ/GPTQ/BnB quantisation, LoRA/PEFT fine-tuning, low-precision inference (BF16, INT8, INT4), model compression, throughput/latency Pareto analysis"),
            ("GPU &amp; CUDA Optimisation", "NVIDIA Nsight Systems/Compute, CUDA kernel profiling, memory bandwidth analysis, tensor parallelism (TP=2 on H100 NVLink), multi-GPU inference"),
            ("Training &amp; Fine-tuning", "Mistral 7B, Phi-4, Qwen3, Gemma 2 via LoRA/PEFT; complete training pipelines; trained LM from scratch (Qwen3-TinyStories)"),
            ("Infrastructure &amp; Serving", "Kubernetes (GKE), KEDA, Argo CD, Prometheus, Grafana, Docker, FastAPI, Python, Terraform, Redis"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang on 2× H100 NVLink, Qwen3-8B BF16 TP=2. 5,965 tok/s peak; 1,443× TTFT speedup via RadixAttention. Live: <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>inference-web-theta.vercel.app</a>"),
            ("open-model-engine", "GPU-first benchmarking: vLLM, SGLang, TensorRT-LLM, speculative decoding, quantisation (AWQ/GPTQ), throughput/latency Pareto. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
            ("Qwen3-TinyStories-Training", "Complete LM training pipeline from scratch: tokenizer training, architecture, training loop, generation eval. <a href='https://github.com/AyeniOluwatosinOlawale/Qwen3-TinyStories-Tokenizer-Model-Training'>GitHub</a>"),
            ("My_finetuned_Phi-4", "Phi-4 LoRA fine-tuning: data prep, LoRA config, training, eval, inference. <a href='https://github.com/AyeniOluwatosinOlawale/My_finetuned_Phi-4'>GitHub</a>"),
            ("llm-inference-platform (GKE)", "Production serving: vLLM + SGLang + LiteLLM Proxy on GKE; KEDA autoscaling; Prometheus/Grafana; Argo CD GitOps; 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
        ],
    },
    {
        "slug": "callosum_inference-system-engineer",
        "title": "Inference System &amp; Performance Engineer (MTS)",
        "company": "Callosum",
        "tagline": "Inference systems engineer specialising in deep SGLang/vLLM internals, CUDA kernel profiling, and production GPU serving at scale. I have profiled CUDA KV cache operations with Nsight on RTX 4090 and H100 NVL — identifying memory bandwidth bottlenecks and achieving 3.8× throughput improvement — and benchmarked vLLM and SGLang on 2× H100 NVL 94 GB, delivering 5,965 tok/s and 1,443× TTFT speedup via RadixAttention. Built production LLM serving stacks: multi-node Kubernetes, KV-cache-aware routing, full observability. Open to London. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Inference Engine Internals", "vLLM (PagedAttention, continuous batching, KV cache scheduler), SGLang (RadixAttention, prefix caching, speculative decoding); deep engine debugging and profiling at the C++/Python boundary"),
            ("CUDA &amp; GPU Profiling", "NVIDIA Nsight Systems + Compute; kernel memory access pattern analysis; KV cache CUDA kernel profiling; memory bandwidth bottleneck identification; 3.8× throughput improvement on RTX 4090 via kernel retuning"),
            ("Multi-Node Scheduling", "Kubernetes GPU node management; KEDA queue-depth autoscaling; KV-cache-aware routing; tensor parallelism (TP=2 on H100 NVLink); multi-instance request dispatching"),
            ("Benchmarking &amp; Profiling", "576+ measurement records across 9 context lengths and 8 concurrency levels; TTFT/TPOT/throughput/SLO compliance; regression detection; live dashboard at inference-web-theta.vercel.app"),
            ("Languages &amp; Tooling", "Python (primary), C++ (CUDA kernel profiling), Golang (scripting), Terraform IaC, Docker, Helm, Argo CD, GitHub Actions, FastAPI"),
        ],
        "projects": [
            ("llm-inference-platform (GKE)", "Production LLM serving on GKE: vLLM + SGLang + LiteLLM Proxy; KEDA autoscaling; 27-target Prometheus; Argo CD GitOps; Terraform IaC. 723 live requests, 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20, 2× H100 NVLink, Qwen3-8B BF16, TP=2. 5,965 tok/s peak; 1,443× TTFT speedup via RadixAttention. Live: <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>inference-web-theta.vercel.app</a>"),
            ("vllm-k8s-stack", "Production LLM serving on Kubernetes: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana, GPU node management. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("phase2-llm-inference-deep-dive", "CUDA KV cache kernel profiling on RTX 4090 with NVIDIA Nsight: memory bandwidth bottleneck identification, 3.8× throughput improvement. <a href='https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive'>GitHub</a>"),
            ("inference-harness", "Unified benchmarking harness for Anthropic, OpenAI, Gemini, vLLM, SGLang, TRT-LLM with GPU profiling and live dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
        ],
    },
    {
        "slug": "callosum_inference-perf-deployment",
        "title": "Inference Performance &amp; Deployment (MTS)",
        "company": "Callosum",
        "tagline": "Inference performance and deployment engineer specialising in benchmarking harnesses, regression suites, and production serving orchestration at GPU scale. Designed and ran a 576+ measurement benchmark suite for vLLM and SGLang on 2× NVIDIA H100 NVL 94 GB — measuring TTFT, TPOT, throughput, and SLO compliance across 9 context lengths and 8 concurrency levels. Built production GKE LLM serving platform (KEDA autoscaling, Argo CD GitOps, 27-target Prometheus). Open to London. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Benchmarking &amp; Regression", "576+ measurement benchmark suite; TTFT/TPOT/throughput/SLO compliance measurement; 9 context lengths × 8 concurrency levels; regression detection across engine versions; live dashboard"),
            ("Inference Performance", "vLLM (PagedAttention, continuous batching), SGLang (RadixAttention prefix caching), TensorRT-LLM; 1,443× TTFT speedup at 131K-token context; 5,965 tok/s peak throughput on H100 NVLink"),
            ("Deployment &amp; Orchestration", "GKE, Kubernetes, Helm, Argo CD, Argo Rollouts canary, Terraform IaC; KEDA autoscaling on GPU queue depth; multi-model A/B weighted round-robin via LiteLLM Proxy"),
            ("Observability &amp; Reliability", "27-target Prometheus stack, Grafana 13 (3 custom dashboards), AlertManager (6 rules), Loki, FluentBit DaemonSet, NVIDIA DCGM Exporter — full GPU observability in production"),
            ("Languages &amp; Tooling", "Python, Golang (scripting), Terraform IaC, Docker, FastAPI, GitHub Actions, SQL; inference-harness (unified CLI benchmarking framework across engines)"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20, 2× H100 NVLink, Qwen3-8B BF16, TP=2. 576+ measurements; 5,965 tok/s; 1,443× TTFT speedup. Live: <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>inference-web-theta.vercel.app</a>"),
            ("inference-harness", "Unified benchmarking framework spanning vLLM, SGLang, TRT-LLM, closed APIs with GPU profiling and cross-version regression detection. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
            ("llm-inference-platform (GKE)", "Production LLM serving on GKE: vLLM + SGLang + LiteLLM Proxy; KEDA autoscaling; Argo CD GitOps; Terraform IaC. 723 live requests, 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("vllm-k8s-stack", "Production LLM serving on Kubernetes: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("phase2-llm-inference-deep-dive", "CUDA KV cache kernel profiling on RTX 4090 with NVIDIA Nsight: 3.8× throughput improvement, 18× latency reduction. <a href='https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive'>GitHub</a>"),
        ],
    },
    {
        "slug": "deepmind_model-inference-engineer",
        "title": "Software Engineer, Model Inference",
        "company": "Google DeepMind",
        "tagline": "Software engineer specialising in model inference performance, distributed ML optimisation, and production GPU serving. Profiled LLM inference bottlenecks at the CUDA kernel level using NVIDIA Nsight, benchmarked vLLM and SGLang on 2× NVIDIA H100 NVL 94 GB (5,965 tok/s peak, 1,443× TTFT speedup via RadixAttention), and designed production LLM serving infrastructure on GKE at scale. Deep familiarity with transformer internals, attention mechanisms (MHA/GQA/MLA), and the relationship between model architecture and serving efficiency. Open to London. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Model Inference &amp; Profiling", "vLLM, SGLang, TensorRT-LLM; bottleneck identification via NVIDIA Nsight Systems + Compute; memory bandwidth analysis; KV cache scheduling; TTFT/TPOT/throughput measurement across concurrency 1–128"),
            ("Distributed ML Optimisation", "Tensor parallelism (TP=2 on H100 NVLink); multi-node request routing; KV-cache-aware scheduling; continuous batching redesign — 18× latency reduction; RadixAttention prefix caching — 1,443× TTFT speedup"),
            ("LLM Architecture Depth", "Transformer internals: MHA/GQA/MLA attention variants; Dense vs MoE; VRAM modelling; speculative decoding; AWQ/GPTQ quantisation; fine-tuning (Mistral 7B, Phi-4, Qwen3 via LoRA/PEFT)"),
            ("Production Infrastructure", "GKE, Kubernetes, Helm, Argo CD, Terraform IaC; KEDA autoscaling on GPU queue depth; Prometheus/Grafana/Loki/AlertManager observability; NVIDIA DCGM Exporter"),
            ("Languages &amp; Tooling", "Python (primary), Golang (scripting), C++ (CUDA kernel profiling), PyTorch, Docker, FastAPI, GitHub Actions, SQL"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang on 2× H100 NVLink, Qwen3-8B BF16 TP=2. 5,965 tok/s; 1,443× TTFT speedup; 576+ measurements. Live: <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>inference-web-theta.vercel.app</a>"),
            ("phase2-llm-inference-deep-dive", "CUDA KV cache kernel profiling on RTX 4090: memory bandwidth bottleneck identification, 3.8× throughput improvement. <a href='https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive'>GitHub</a>"),
            ("llm-inference-platform (GKE)", "Production LLM serving on GKE: vLLM + SGLang + LiteLLM Proxy; KEDA; Argo CD; Terraform IaC. 723 live requests, 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("Qwen3-TinyStories-Training", "Complete LM training pipeline from scratch: tokenizer, architecture, training loop, generation eval. <a href='https://github.com/AyeniOluwatosinOlawale/Qwen3-TinyStories-Tokenizer-Model-Training'>GitHub</a>"),
            ("My_finetuned_Phi-4", "Phi-4 LoRA fine-tuning: data prep, LoRA config, training, eval, inference. <a href='https://github.com/AyeniOluwatosinOlawale/My_finetuned_Phi-4'>GitHub</a>"),
        ],
    },
    {
        "slug": "inherent_mts-inference-infrastructure",
        "title": "MTS Infrastructure Engineer — Training &amp; Inference Systems",
        "company": "Inherent",
        "tagline": "Infrastructure engineer specialising in distributed training and inference systems for frontier AI — PyTorch, SGLang, vLLM, and distributed job orchestration at GPU scale. Designed and operated production LLM serving stacks on Kubernetes (GKE, NVIDIA L4 and H100 hardware), benchmarked inference engines at scale (5,965 tok/s, 1,443× TTFT speedup), and run end-to-end ML pipelines from training through fine-tuning to production deployment. Comfortable with the full stack from distributed orchestration to CUDA kernel profiling. Open to London King's Cross. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Training &amp; Inference Systems", "PyTorch, SGLang 0.5.20, vLLM 0.32.0; distributed training orchestration; tensor parallelism (TP=2 on H100 NVLink); end-to-end model lifecycle from training to production serving"),
            ("Distributed Job Orchestration", "GKE, Kubernetes, Helm, Argo CD, Argo Rollouts; KEDA event-driven autoscaling; multi-node GPU scheduling; KV-cache-aware routing; Terraform IaC"),
            ("Inference Optimisation", "CUDA KV cache kernel profiling (Nsight): 3.8× throughput improvement, 18× latency reduction; RadixAttention: 1,443× TTFT speedup at 131K-token context; AWQ/GPTQ quantisation; speculative decoding"),
            ("ML Lifecycle &amp; Fine-tuning", "Fine-tuning (Mistral 7B, Phi-4, Qwen3 via LoRA/PEFT); language model training from scratch (Qwen3-TinyStories); AWQ/GPTQ quantisation; model architecture labs (MHA/GQA/MLA, Dense vs MoE)"),
            ("Languages &amp; Tooling", "Python (primary), C++ (CUDA profiling), Golang (scripting), PyTorch, Terraform, Docker, FastAPI, GitHub Actions, SQL"),
        ],
        "projects": [
            ("llm-inference-platform (GKE)", "Production LLM serving on GKE: vLLM + SGLang + LiteLLM Proxy; KEDA autoscaling; Argo CD GitOps; Terraform IaC. 723 live requests, 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang on 2× H100 NVLink, Qwen3-8B BF16 TP=2. 5,965 tok/s; 1,443× TTFT speedup. Live: <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>inference-web-theta.vercel.app</a>"),
            ("Qwen3-TinyStories-Training", "Complete LM training pipeline from scratch: tokenizer training, architecture, training loop, generation eval. <a href='https://github.com/AyeniOluwatosinOlawale/Qwen3-TinyStories-Tokenizer-Model-Training'>GitHub</a>"),
            ("My_finetuned_Phi-4", "Phi-4 LoRA fine-tuning: data prep, LoRA config, training, eval, inference. <a href='https://github.com/AyeniOluwatosinOlawale/My_finetuned_Phi-4'>GitHub</a>"),
            ("vllm-k8s-stack", "Production LLM serving on Kubernetes: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
        ],
    },
    {
        "slug": "anthropic_inference-velocity",
        "title": "Staff+ Software Engineer, Inference Velocity",
        "company": "Anthropic",
        "tagline": "Staff-level inference velocity engineer specialising in throughput and latency optimisation for production LLM serving at scale. Drove measurable velocity improvements across the full inference stack: 1,443× TTFT speedup via RadixAttention prefix caching, 3.8× throughput improvement via CUDA kernel retuning, 18× latency reduction via continuous batching redesign, and 28× cost reduction via batching and KV cache optimisation. Benchmarked vLLM and SGLang on 2× H100 NVL 94 GB under production loads and operated a full GKE LLM serving platform (KEDA autoscaling, Argo CD GitOps, 27-target Prometheus). Remote-friendly. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Inference Velocity", "Throughput/latency optimisation across the full stack: kernel retuning (3.8×), continuous batching (18× latency reduction), prefix caching (1,443× TTFT speedup), cost reduction (28×); SLO compliance measurement and regression detection"),
            ("Inference Infrastructure", "vLLM 0.32.0, SGLang 0.5.20, TensorRT-LLM, LiteLLM Proxy; production LLM serving at scale — routing, load balancing, fault tolerance, multi-tenant isolation; GKE, KEDA autoscaling"),
            ("GPU &amp; CUDA Profiling", "NVIDIA Nsight Systems + Compute; CUDA KV cache kernel analysis; memory bandwidth bottleneck identification; tensor parallelism (TP=2 on H100 NVLink); DCGM Exporter for GPU telemetry"),
            ("Distributed Systems", "Multi-instance request routing, A/B weighted round-robin, Redis response caching, PostgreSQL spend tracking; Kubernetes, Helm, Argo CD, Argo Rollouts canary, Terraform IaC"),
            ("Languages &amp; Tooling", "Python (primary), Golang (scripting), C++ (CUDA profiling), Terraform, Docker, FastAPI, GitHub Actions, SQL"),
        ],
        "projects": [
            ("llm-inference-benchmark (H100)", "vLLM v0.30 vs SGLang v0.5.20, 2× H100 NVLink, Qwen3-8B BF16, TP=2. 5,965 tok/s; 1,443× TTFT speedup; 100% SLO compliance. Live: <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>inference-web-theta.vercel.app</a>"),
            ("inference-optimizer", "Production Inference Gateway: parallel execution (3.87×), prompt caching (61.4% cost reduction), model routing (64.3% cheaper), 14× throughput. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("phase2-llm-inference-deep-dive", "CUDA KV cache kernel profiling on RTX 4090: memory bandwidth bottleneck identification, 3.8× throughput improvement, 18× latency reduction. <a href='https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive'>GitHub</a>"),
            ("llm-inference-platform (GKE)", "Production LLM serving on GKE: vLLM + SGLang + LiteLLM Proxy; KEDA; 27-target Prometheus; Argo CD GitOps; Terraform IaC. 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("vllm-k8s-stack", "Production LLM serving on Kubernetes: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
        ],
    },
    {
        "slug": "assemblyai_senior-inference-engineer",
        "title": "Senior Software Engineer, Inference",
        "company": "AssemblyAI",
        "tagline": "Backend inference engineer specialising in real-time streaming inference, high-throughput production serving, and backend services at GPU scale. Designed and operated production LLM serving platforms serving 1.25M+ tokens in production, with sub-500 ms end-to-end latency under concurrent load, real-time streaming via vLLM/SGLang, and full observability (27-target Prometheus, DCGM Exporter, Grafana dashboards). Benchmarked vLLM and SGLang on 2× H100 NVL 94 GB (5,965 tok/s peak, 100% SLO compliance at concurrency 128). UK Remote. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Inference &amp; Streaming", "vLLM 0.32.0 (PagedAttention, continuous batching), SGLang 0.5.20 (RadixAttention, streaming), LiteLLM Proxy; real-time token streaming; sub-500 ms end-to-end latency; 100% SLO compliance at concurrency 128"),
            ("Backend Services", "Python, FastAPI, PostgreSQL, Redis; multi-tenant API gateway (routing, rate limiting, spend tracking); high-throughput request pipelines; structured output extraction; retries and observability"),
            ("Production Serving at Scale", "GKE, Kubernetes, KEDA autoscaling on GPU queue depth; Terraform IaC; Argo CD GitOps; production LLM serving: 723 live requests, 1.25M+ tokens"),
            ("Observability &amp; Reliability", "27-target Prometheus stack, Grafana 13 (3 custom dashboards), AlertManager (6 rules), Loki, FluentBit DaemonSet, NVIDIA DCGM Exporter — full GPU observability in production"),
            ("Languages &amp; Tooling", "Python (primary), Golang (scripting), SQL, Terraform, Docker, Helm, GitHub Actions, FastAPI, Redis, PostgreSQL/Supabase"),
        ],
        "projects": [
            ("llm-inference-platform (GKE)", "Production LLM serving on GKE: vLLM + SGLang + LiteLLM Proxy; KEDA autoscaling; 27-target Prometheus; Argo CD GitOps; Terraform IaC. 723 live requests, 1.25M+ tokens. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang on 2× H100 NVLink, Qwen3-8B BF16 TP=2. 5,965 tok/s peak; 100% SLO compliance at concurrency 128. Live: <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>inference-web-theta.vercel.app</a>"),
            ("inference-optimizer", "Production AI Inference Gateway: 3.87× faster, 61.4% cost reduction, 14× throughput across 4 providers. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("vllm-k8s-stack", "Production LLM serving on Kubernetes: KV-cache-aware routing, HPA autoscaling, Prometheus/Grafana. <a href='https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack'>GitHub</a>"),
            ("inference-harness", "Unified benchmarking framework spanning Anthropic, OpenAI, Gemini, vLLM, SGLang, TRT-LLM with GPU profiling. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
        ],
    },
    {
        "slug": "elevenlabs_research-engineer-inference",
        "title": "Research Engineer, Inference",
        "company": "ElevenLabs",
        "tagline": "Research Engineer specialising in ultra-low-latency generative AI inference. Benchmarked vLLM and SGLang on H100 NVL hardware — 5,965 tok/s peak throughput, 1,443× TTFT speedup via RadixAttention prefix caching at 131K-token context, 100% SLO compliance at concurrency 128. Built production LLM inference platform on GKE (vLLM + SGLang, KEDA autoscaling on GPU queue depth, LiteLLM Proxy, Prometheus/Grafana) handling 1.25M+ tokens at $28.74/day. Deep interest in latency-critical serving for real-time generative AI — the core engineering challenge at ElevenLabs scale.",
        "competencies": [
            ("Inference Engines", "vLLM, SGLang, TensorRT-LLM — ultra-low-latency serving, throughput/latency tuning, real-time streaming"),
            ("GPU Profiling &amp; Optimisation", "CUDA kernels, NVIDIA Nsight, DCGM Exporter, KV cache tuning, speculative decoding, quantisation (AWQ/GPTQ)"),
            ("Infrastructure &amp; Orchestration", "Kubernetes (GKE), KEDA autoscaling, Helm, Terraform, Argo CD GitOps, GPU node pools, HPA"),
            ("Observability", "Prometheus, Grafana, AlertManager, Loki, FluentBit, end-to-end latency and SLO tracking"),
            ("Languages &amp; Frameworks", "Python (expert), PyTorch, FastAPI, LiteLLM Proxy, Claude API, OpenAI-compatible APIs"),
        ],
        "projects": [
            ("production-grade-nebius-llm-benchmark", "2×3 scheduler/engine matrix on Nebius H100 SXM5: llm-d vs NVIDIA Dynamo 1.6.1 across vLLM / SGLang / TRT-LLM. Qwen3-27B BF16 tp=2. 88,183 requests, 34.27 req/s, TTFT p95 2.76s. <a href='https://github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "2× H100 NVL 94 GB, CUDA 13.4. vLLM vs SGLang, Qwen3-8B BF16, TP=2. 1,443× TTFT speedup; 100% SLO at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live dashboard</a> · <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-benchmark'>GitHub</a>"),
            ("llm-inference-platform (GKE)", "Production LLM serving: vLLM + SGLang, KEDA autoscaling, LiteLLM Proxy, 27-target Prometheus. 1.25M+ tokens, $28.74/day. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("inference-optimizer", "13-optimisation Inference Gateway: 3.87× faster, 14× throughput, 61.4% cost reduction. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("open-model-engine", "GPU-first benchmarking for vLLM, SGLang, TensorRT-LLM; CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
        ],
    },
    {
        "slug": "lumaai_inference-engineer",
        "title": "Software Engineer, Inference",
        "company": "Luma AI",
        "tagline": "Software Engineer specialising in GPU inference infrastructure for large-scale generative AI models. Benchmarked vLLM and SGLang on H100 NVL hardware — 5,965 tok/s peak throughput, 1,443× TTFT speedup via RadixAttention prefix caching, 100% SLO compliance at concurrency 128. Built production LLM inference platform on GKE (vLLM + SGLang, KEDA autoscaling, LiteLLM Proxy, Prometheus/Grafana) handling 1.25M+ tokens at $28.74/day. Experience spanning multi-modal generative model serving (text, audio, image, video), disaggregated inference, and GPU cluster management — directly applicable to Luma AI's Dream Machine inference infrastructure.",
        "competencies": [
            ("Inference Engines", "vLLM, SGLang, TensorRT-LLM — large-scale generative model serving, throughput/latency optimisation, multi-modal inference"),
            ("GPU Infrastructure", "CUDA profiling, NVIDIA Nsight, DCGM Exporter, tensor parallelism, speculative decoding, quantisation (AWQ/GPTQ/BF16)"),
            ("Orchestration &amp; Autoscaling", "Kubernetes (GKE), KEDA autoscaling, Helm, Terraform, Argo CD GitOps, GPU node pools, HPA"),
            ("Disaggregated Inference", "NVIDIA Dynamo 1.6.1, llm-d, NATS JetStream, NIXL KV transfer, prefill/decode separation, KV-cache-aware routing"),
            ("Observability", "Prometheus, Grafana, AlertManager, Loki, FluentBit, PodMonitor, end-to-end SLO tracking"),
        ],
        "projects": [
            ("production-grade-nebius-llm-benchmark", "2×3 matrix: llm-d vs NVIDIA Dynamo 1.6.1 across vLLM / SGLang / TRT-LLM on H100 SXM5. Qwen3-27B BF16 tp=2. 88,183 requests, 34.27 req/s, TTFT p95 2.76s, $1.09/GPU/hr. <a href='https://github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "2× H100 NVL 94 GB, CUDA 13.4. vLLM vs SGLang, Qwen3-8B BF16, TP=2. 1,443× TTFT speedup; 100% SLO at concurrency 128. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live dashboard</a> · <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-benchmark'>GitHub</a>"),
            ("llm-inference-platform (GKE)", "Production LLM serving: vLLM + SGLang, KEDA autoscaling, LiteLLM Proxy, 27-target Prometheus. 1.25M+ tokens, $28.74/day. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("lab-vllm-omni", "Phased inference lab for vLLM-Omni — all 5 output modalities: text, audio, image, video, structured output. <a href='https://github.com/AyeniOluwatosinOlawale/lab-vllm-omni'>GitHub</a>"),
            ("open-model-engine", "GPU-first benchmarking for vLLM, SGLang, TensorRT-LLM; CUDA profiling, quantisation, speculative decoding. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
        ],
    },
    {
        "slug": "callosum_ml-research-engineer",
        "title": "ML Research Engineer (MTS)",
        "company": "Callosum",
        "tagline": "ML Research Engineer specialising in inference engine internals, scheduler research, and memory management for large-scale LLM serving. I have conducted systematic research across vLLM and SGLang internals — PagedAttention vs RadixAttention scheduler behaviour, KV cache memory management under varying context lengths, and execution pipeline optimisation on H100 NVL and H100 SXM5 hardware. My production-grade 2×3 benchmark on Nebius H100 SXM5 (llm-d + NVIDIA Dynamo 1.6.1 disaggregated prefill/decode across vLLM/SGLang/TRT-LLM) produced 88,183 real requests at 34.27 req/s sustained with TTFT p95 2.76s. Open to London in-person. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Inference Engine Research", "Deep understanding of vLLM PagedAttention and SGLang RadixAttention schedulers; KV cache block management; continuous batching execution pipeline; speculative decoding; prefill/decode disaggregation via NVIDIA Dynamo 1.6.1 + NIXL KV transfer"),
            ("Memory Management", "VRAM pressure analysis under varying batch configurations; KV cache eviction policies; paged memory management under context length stress; memory bandwidth bottleneck identification via NVIDIA Nsight; 3.8× throughput improvement via kernel retuning"),
            ("Scheduler Design &amp; Analysis", "Comparative analysis of scheduling strategies across 2×3 engine matrix; NATS JetStream + etcd coordinator for disaggregated prefill/decode; KV-cache-aware routing in Kubernetes; KEDA autoscaling on queue depth"),
            ("Benchmarking &amp; Measurement", "576+ measurement records across 9 context lengths and 8 concurrency levels; TTFT/TPOT/throughput/SLO compliance; k6 mixed-workload load testing (4 concurrent scenarios); live dashboard at inference-web-theta.vercel.app"),
            ("Languages &amp; Tooling", "Python (primary), CUDA C++ (kernel profiling), PyTorch, Helm, Terraform, Argo CD, Prometheus/Grafana, DCGM Exporter, FastAPI"),
        ],
        "projects": [
            ("production-grade-nebius-llm-benchmark", "2×3 inference research benchmark on Nebius H100 SXM5 — llm-d vs NVIDIA Dynamo 1.6.1 across vLLM/SGLang/TRT-LLM; Qwen3-27B tp=2; 88,183 real requests at 34.27 req/s. <a href='https://github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang on 2× H100 NVLink — RadixAttention vs PagedAttention scheduler analysis; 1,443× TTFT speedup at 131K context; 576+ measurement records. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
            ("nebius-dynamo-sglang", "NVIDIA Dynamo 1.6.1 + SGLang disaggregated inference on H100 SXM5 — Qwen3-32B tp=2; NATS JetStream + etcd + NIXL KV transfer. <a href='https://github.com/AyeniOluwatosinOlawale/nebius-dynamo-sglang'>GitHub</a>"),
            ("phase2-llm-inference-deep-dive", "CUDA KV cache kernel profiling (NVIDIA Nsight): memory bandwidth bottleneck, 3.8× throughput improvement, speculative decoding experiments. <a href='https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive'>GitHub</a>"),
            ("phase3-model-architecture", "Transformer internals: MHA/GQA/MLA variants, Dense vs MoE, VRAM calculator, architecture trade-off analysis. <a href='https://github.com/AyeniOluwatosinOlawale/phase3-model-architecture'>GitHub</a>"),
        ],
    },
    {
        "slug": "callosum_benchmarking-mts",
        "title": "Research Engineer, Benchmarking (MTS)",
        "company": "Callosum",
        "tagline": "Research engineer specialising in AI inference benchmarking frameworks across heterogeneous hardware. I design and operate production-grade benchmarking systems: a 2×3 engine matrix benchmark (llm-d vs NVIDIA Dynamo 1.6.1 disaggregated across vLLM/SGLang/TRT-LLM) on Nebius H100 SXM5 generated 88,183 real requests at 34.27 req/s sustained; a separate H100 NVL benchmark across 576+ measurement records delivered 1,443× TTFT speedup measurement. I build unified harnesses covering closed APIs and open engines with GPU profiling, regression detection, and live web dashboards. Open to London in-person. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("Benchmarking Framework Design", "Systematic multi-dimensional benchmark methodology (engine × scheduler × hardware); k6 mixed-workload load testing (4 concurrent scenarios); TTFT/TPOT/throughput/SLO compliance measurement; regression detection"),
            ("Heterogeneous Hardware", "NVIDIA H100 SXM5 (80 GB HBM, Nebius cloud), H100 NVL 94 GB (NVLink 4.0), RTX 4090; tensor parallelism TP=2; hardware-specific performance characterisation; memory bandwidth analysis via NVIDIA Nsight"),
            ("Inference Engine Coverage", "vLLM (PagedAttention, continuous batching), SGLang (RadixAttention, prefix caching), TensorRT-LLM 25.01, NVIDIA Dynamo 1.6.1 disaggregated prefill/decode; LiteLLM Proxy multi-engine gateway"),
            ("Observability &amp; Dashboards", "27-target Prometheus stack, Grafana 13 (3 custom dashboards), DCGM Exporter for GPU metrics, AlertManager, live web benchmark dashboard"),
            ("Languages &amp; Tooling", "Python (primary), k6 (load testing), Prometheus/PromQL, Grafana, Helm, Terraform, Docker, GitHub Actions, FastAPI, CUDA profiling (Nsight)"),
        ],
        "projects": [
            ("production-grade-nebius-llm-benchmark", "2×3 benchmark on Nebius H100 SXM5 — llm-d vs NVIDIA Dynamo 1.6.1 across vLLM/SGLang/TRT-LLM; Qwen3-27B tp=2; k6 4-scenario load test; 88,183 requests at 34.27 req/s. <a href='https://github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "576+ measurement records across H100 NVL; vLLM vs SGLang RadixAttention/PagedAttention comparison; 1,443× TTFT speedup at 131K context; live dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-benchmark'>GitHub</a>"),
            ("inference-harness", "Unified benchmarking harness: closed APIs + open engines (vLLM, SGLang, TRT-LLM) with GPU profiling, automated regression detection, live web dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
            ("inference-optimizer", "13-optimisation benchmark: 3.87× speedup, 61.4% cost reduction, 14× throughput; multi-provider. <a href='https://github.com/AyeniOluwatosinOlawale/inference-optimizer'>GitHub</a>"),
            ("nebius-dynamo-sglang", "Standalone NVIDIA Dynamo + SGLang disaggregated benchmark on H100 SXM5 — Qwen3-32B tp=2; NATS JetStream + etcd + NIXL KV transfer. <a href='https://github.com/AyeniOluwatosinOlawale/nebius-dynamo-sglang'>GitHub</a>"),
        ],
    },
    {
        "slug": "callosum_accelerator-systems",
        "title": "Accelerator Systems Software (MTS)",
        "company": "Callosum",
        "tagline": "Accelerator systems software engineer operating at the intersection of hardware characteristics and inference engine design. I have profiled CUDA KV cache operations on RTX 4090 and NVIDIA H100 hardware using Nsight Systems and Compute, identified memory bandwidth as the primary bottleneck, and achieved 3.8× throughput improvement and 18× latency reduction via kernel retuning and continuous batching redesign. I have characterised inference performance across heterogeneous accelerators — RTX 4090 (24 GB), H100 NVLink (94 GB per GPU), and H100 SXM5 (80 GB HBM). Open to London in-person. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("CUDA &amp; GPU Profiling", "NVIDIA Nsight Systems + Compute; kernel memory access pattern analysis; KV cache CUDA kernel profiling; memory bandwidth bottleneck identification; 3.8× throughput improvement on RTX 4090 via kernel retuning"),
            ("Hardware-Software Co-Design", "Accelerator-aware serving configuration: HBM capacity planning, NVLink bandwidth utilisation, tensor parallelism mapping (TP=2), VRAM pressure analysis under varying batch sizes; hardware-specific quantisation (AWQ on NVIDIA L4)"),
            ("Inference Engine Integration", "vLLM PagedAttention, SGLang RadixAttention, TensorRT-LLM 25.01, NVIDIA Dynamo 1.6.1 disaggregated prefill/decode (NIXL KV transfer); engine-hardware tuning across RTX 4090, H100 NVL, H100 SXM5"),
            ("Systems Software", "Multi-node Kubernetes (NVIDIA device plugin, GKE GPU node pools), KEDA queue-depth autoscaling, Terraform IaC, Helm, Argo CD GitOps, DCGM Exporter, NATS JetStream"),
            ("Languages &amp; Tooling", "Python (primary), CUDA C++ (profiling), Prometheus/PromQL, Grafana, Docker, FastAPI, k6 load testing, GitHub Actions"),
        ],
        "projects": [
            ("nebius-dynamo-sglang", "NVIDIA Dynamo 1.6.1 disaggregated inference on Nebius H100 SXM5 — Qwen3-32B tp=2; NATS JetStream + etcd + NIXL KV transfer for hardware-accelerated prefill/decode disaggregation. <a href='https://github.com/AyeniOluwatosinOlawale/nebius-dynamo-sglang'>GitHub</a>"),
            ("phase2-llm-inference-deep-dive", "CUDA KV cache kernel profiling (NVIDIA Nsight): memory bandwidth bottleneck identification, 3.8× throughput improvement, speculative decoding, quantisation on RTX 4090. <a href='https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive'>GitHub</a>"),
            ("production-grade-nebius-llm-benchmark", "2×3 benchmark across H100 SXM5: llm-d vs NVIDIA Dynamo across vLLM/SGLang/TRT-LLM; 88,183 requests, 34.27 req/s; $1.09/GPU/hr. <a href='https://github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark'>GitHub</a>"),
            ("llm-inference-platform (GKE)", "Production LLM serving on NVIDIA L4 (GKE): vLLM + SGLang + AWQ quantisation; KEDA autoscaling; DCGM Exporter; Terraform IaC. <a href='https://github.com/AyeniOluwatosinOlawale/llm-inference-platform'>GitHub</a>"),
            ("open-model-engine", "GPU-first inference benchmarking: vLLM, SGLang, TRT-LLM; CUDA profiling, quantisation, speculative decoding on RTX 4090. <a href='https://github.com/AyeniOluwatosinOlawale/open-model-engine'>GitHub</a>"),
        ],
    },
    {
        "slug": "isomorphic-labs_research-engineer-llm-performance",
        "title": "Research Engineer (LLM Performance)",
        "company": "Isomorphic Labs",
        "tagline": "Research engineer specialising in LLM post-training optimisation, distributed inference performance profiling, and low-precision methods for frontier models. Fine-tuned Mistral 7B on domain-specific scientific data (+22% diagnostic accuracy); benchmarked vLLM, SGLang, and TRT-LLM on 2× H100 SXM5 (88,183 real requests, 34.27 req/s, TTFT p95 2.76s); CUDA KV cache kernel profiling (3.8× throughput). Open to London in-person. MSc AI with Distinction, University of Strathclyde 2023.",
        "competencies": [
            ("LLM Post-Training", "PEFT/LoRA fine-tuning pipelines (Mistral 7B, Phi-4, Qwen3, Gemma 2); SFT on domain-specific corpora; structured evaluation harnesses; +22% diagnostic accuracy Mistral 7B radiology fine-tune; AWQ/GPTQ quantisation"),
            ("Distributed Inference Performance", "vLLM 0.33.0 + SGLang 0.5.23 + TRT-LLM 25.01 on 2× H100 SXM5 (tp=2, BF16); TTFT p95 2.76s at 500 VU; RadixAttention 1,443× TTFT speedup at 131K context; bottleneck classification across engine matrix"),
            ("CUDA &amp; Low-Precision Methods", "NVIDIA Nsight Systems + Compute kernel profiling; memory bandwidth bottleneck identification; KV cache kernel retuning (3.8× throughput); speculative decoding; AWQ/BF16/FP8 precision analysis"),
            ("Post-Training Infrastructure", "Multi-node GPU orchestration (GKE, Kubernetes, KEDA); NATS JetStream + etcd + NIXL KV transfer; LiteLLM gateway; structured output + evaluation pipeline automation"),
            ("Languages &amp; Frameworks", "Python (primary), PyTorch, CUDA C++ (kernel profiling), FastAPI, Docker, Kubernetes, Terraform, GitHub Actions"),
        ],
        "projects": [
            ("production-grade-nebius-llm-benchmark", "2×3 benchmark on Nebius H100 SXM5: llm-d vs NVIDIA Dynamo across vLLM/SGLang/TRT-LLM; Qwen3-27B tp=2; 88,183 requests at 34.27 req/s. <a href='https://github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark'>GitHub</a>"),
            ("Mistral 7B Radiology Fine-tune", "PEFT/LoRA fine-tuning on radiology corpus: +22% diagnostic accuracy. Full pipeline: data curation, LoRA training, structured evaluation, inference deployment. <a href='https://github.com/AyeniOluwatosinOlawale/Offline-AI-Assisted-Health-Diagnosis'>GitHub</a>"),
            ("phase2-llm-inference-deep-dive", "CUDA KV cache kernel profiling on RTX 4090 with NVIDIA Nsight: memory bandwidth bottleneck, 3.8× throughput improvement, speculative decoding experiments. <a href='https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive'>GitHub</a>"),
            ("inference-harness", "Unified benchmarking harness: Anthropic, OpenAI, Gemini, vLLM, SGLang, TRT-LLM with GPU profiling, TTFT/TPOT/SLO tracking, live dashboard. <a href='https://github.com/AyeniOluwatosinOlawale/inference-harness'>GitHub</a>"),
            ("llm-inference-benchmark (H100)", "vLLM vs SGLang on 2× H100 NVL, Qwen3-8B BF16 TP=2; 5,965 tok/s peak; 1,443× TTFT speedup at 131K context. <a href='https://inference-web-theta.vercel.app/benchmarks/llm'>Live results</a>"),
        ],
    },
]

COVER_LETTERS = [
    {
        "slug": "callosum_inference-system-engineer",
        "company": "Callosum",
        "recipient": "Callosum, London, UK",
        "body": """
<p>I am writing to apply for the Inference System &amp; Performance Engineer (Member of Technical Staff) role at Callosum. Building production inference engines at the C++/Python boundary — deep vLLM/SGLang internals, CUDA kernel profiling, KV cache scheduling, and multi-node dispatch — is exactly the class of work I have been doing independently.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>CUDA KV cache kernel profiling — memory bandwidth bottleneck:</strong> Using NVIDIA Nsight Systems and Compute, I profiled CUDA KV cache operations on RTX 4090 hardware, identified memory bandwidth as the primary bottleneck in the access pattern, and retuned kernel execution for a 3.8× throughput improvement and 18× latency reduction via continuous batching redesign. Documented in <a href="https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive">phase2-llm-inference-deep-dive</a>.</li>
  <li><strong>SGLang RadixAttention and vLLM PagedAttention — deep engine characterisation:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2 — 576+ measurement records across 9 context lengths and 8 concurrency levels. RadixAttention prefix caching: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 100% SLO compliance at concurrency 128. Peak: vLLM 5,965 tok/s. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Multi-node Kubernetes LLM serving — production KV-cache-aware routing:</strong> I built <em>vllm-k8s-stack</em> — production LLM serving on Kubernetes with KV-cache-aware request routing, HPA autoscaling on GPU node pools, and Prometheus/Grafana observability. I also designed <em>llm-inference-platform</em> on GKE (NVIDIA L4 24 GB): vLLM + SGLang + LiteLLM Proxy gateway, KEDA autoscaling on GPU queue depth, Argo CD GitOps, Terraform IaC — 723 live requests, 1.25M+ tokens in production.</li>
</ul>

<p>Callosum is building frontier inference infrastructure — the layer that makes large models actually serve users at scale. The MTS role at the intersection of inference engine internals, CUDA profiling, and production deployment is precisely the technical depth I want to operate at. I am happy to relocate to London.</p>
""",
    },
    {
        "slug": "callosum_inference-perf-deployment",
        "company": "Callosum",
        "recipient": "Callosum, London, UK",
        "body": """
<p>I am writing to apply for the Inference Performance &amp; Deployment (MTS) role at Callosum. I note this role closes 22 November.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>576+ measurement inference benchmark suite — live results dashboard:</strong> I designed and published a comprehensive benchmark of vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2 — measuring TTFT, TPOT, throughput, and SLO compliance across 9 context lengths and 8 concurrency levels. RadixAttention prefix caching: 1,443× TTFT speedup at 131K-token context; peak vLLM 5,965 tok/s; 100% SLO compliance at concurrency 128. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Unified benchmarking harness across inference engines:</strong> I built <em>inference-harness</em> — a unified framework spanning closed APIs (Anthropic, OpenAI, Gemini) and open engines (vLLM, SGLang, TensorRT-LLM) with GPU profiling via NVIDIA Nsight and automated evaluation reporting. Cross-version regression detection across engine releases and configuration changes. <a href="https://github.com/AyeniOluwatosinOlawale/inference-harness">GitHub</a>.</li>
  <li><strong>Production deployment and orchestration on GKE:</strong> <em>llm-inference-platform</em> on GKE (NVIDIA L4 24 GB): vLLM 0.32.0 + SGLang 0.5.20 serving Qwen3 8B AWQ + Llama 3.1 8B AWQ, LiteLLM Proxy 1.40.0 gateway, KEDA autoscaling on GPU queue depth, Argo CD GitOps (3-min sync), Argo Rollouts canary, Terraform IaC. 723 live requests, 1.25M+ tokens, $152.82 infra over 5.3 days.</li>
</ul>

<p>I am happy to relocate to London.</p>
""",
    },
    {
        "slug": "callosum_ml-research-engineer",
        "company": "Callosum",
        "recipient": "Callosum, London, UK",
        "body": """
<p>I am writing to apply for the ML Research Engineer (Member of Technical Staff) role at Callosum. The role requires deep understanding of inference engine internals, scheduler design, and memory management under real production loads — this is precisely the work I conduct independently through systematic benchmarking on H100 hardware.</p>

<p>Three specific research contributions directly relevant to this role:</p>
<ul>
  <li><strong>Production-grade 2×3 inference research benchmark on Nebius H100 SXM5:</strong> I designed and executed a systematic comparison of llm-d (aggregated, Gateway API + KV-cache-aware routing) vs NVIDIA Dynamo 1.6.1 (disaggregated prefill/decode via NATS JetStream + etcd + NIXL KV transfer) across vLLM 0.33.0 / SGLang 0.5.23 / TRT-LLM 25.01, running Qwen3-27B BF16 tp=2 on 2× H100 SXM5. LIVE results (500 VU stress): 88,183 real requests, 34.27 req/s sustained, TTFT p95 2.76s, 0.09% failure rate.</li>
  <li><strong>SGLang RadixAttention vs vLLM PagedAttention — memory management analysis:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2 across 576+ measurement records. RadixAttention prefix caching delivers 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>CUDA KV cache kernel execution analysis:</strong> Using NVIDIA Nsight Systems and Compute, I profiled CUDA KV cache kernel memory access patterns on RTX 4090, identified memory bandwidth as the primary bottleneck, and retuned the execution pipeline — achieving 3.8× throughput improvement and 18× latency reduction via continuous batching redesign.</li>
</ul>

<p>Callosum is building the routing and scheduling layer that makes AI workloads run efficiently across heterogeneous chip architectures. The ML Research Engineer role operating on vLLM/SGLang internals, scheduler design, and memory management is exactly the intersection of research and systems I want to work on. I am happy to relocate to London.</p>
""",
    },
    {
        "slug": "callosum_benchmarking-mts",
        "company": "Callosum",
        "recipient": "Callosum, London, UK",
        "body": """
<p>I am writing to apply for the Research Engineer, Benchmarking (Member of Technical Staff) role at Callosum. Designing and operating systematic benchmarking frameworks across heterogeneous AI hardware is the work I am most focused on right now, and my recent production-grade 2×3 benchmark on Nebius H100 SXM5 is a direct demonstration of that.</p>

<p>Three specific achievements that map to what this role requires:</p>
<ul>
  <li><strong>Production-grade 2×3 benchmark across heterogeneous AI hardware:</strong> I designed a complete benchmarking infrastructure comparing llm-d vs NVIDIA Dynamo 1.6.1 across vLLM 0.33.0 / SGLang 0.5.23 / TRT-LLM 25.01, running Qwen3-27B BF16 tp=2 on 2× H100 SXM5 (80 GB HBM each). The benchmarking system included 4 concurrent k6 load scenarios, Prometheus metric collection, and automated regression detection. LIVE results (500 VU stress): 88,183 requests, 34.27 req/s sustained, TTFT p95 2.76s, $1.09/GPU/hr on Nebius preemptible.</li>
  <li><strong>Systematic H100 NVL inference benchmark — 576+ measurement records:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2 across 9 context lengths and 8 concurrency levels. RadixAttention delivers 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-context. Live dashboard: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Unified benchmarking harness across hardware and engine types:</strong> I built <em>inference-harness</em> — a unified benchmarking system covering closed model APIs (Anthropic, OpenAI, Gemini) and open engines (vLLM, SGLang, TRT-LLM) with GPU profiling, automated regression detection, and a live web dashboard. <a href="https://github.com/AyeniOluwatosinOlawale/inference-harness">GitHub</a>.</li>
</ul>

<p>Callosum routes AI workloads across heterogeneous chip architectures — building rigorous benchmarking frameworks to characterise performance across those architectures is a core research challenge, and one I have been solving independently. I am happy to relocate to London.</p>
""",
    },
    {
        "slug": "callosum_accelerator-systems",
        "company": "Callosum",
        "recipient": "Callosum, London, UK",
        "body": """
<p>I am writing to apply for the Accelerator Systems Software (Member of Technical Staff) role at Callosum. The role sits at the intersection of hardware characteristics and inference engine design — understanding how memory bandwidth, HBM capacity, NVLink topology, and tensor parallelism interact to determine serving efficiency is work I have been conducting directly on RTX 4090, H100 NVL, and H100 SXM5 hardware.</p>

<p>Three specific contributions that demonstrate hardware-software co-design experience:</p>
<ul>
  <li><strong>CUDA kernel profiling — memory bandwidth bottleneck on RTX 4090:</strong> Using NVIDIA Nsight Systems and Compute, I profiled CUDA KV cache kernel memory access patterns, identified memory bandwidth as the primary bottleneck, and retuned the execution pipeline for 3.8× throughput improvement and 18× latency reduction via continuous batching redesign. This was hardware-specific work: the same change does not transfer between RTX 4090 and H100 due to different memory subsystem characteristics. <a href="https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive">GitHub</a>.</li>
  <li><strong>NVIDIA Dynamo 1.6.1 disaggregated prefill/decode on H100 SXM5:</strong> I deployed and characterised NVIDIA Dynamo's disaggregated inference stack on Nebius H100 SXM5 (80 GB HBM each, tp=2), implementing NIXL KV transfer for hardware-accelerated KV cache movement between prefill and decode workers. <a href="https://github.com/AyeniOluwatosinOlawale/nebius-dynamo-sglang">GitHub</a>.</li>
  <li><strong>AWQ quantisation tuning for NVIDIA L4 (24 GB VRAM):</strong> For my production GKE deployment, I selected and configured AWQ quantisation for Qwen3-8B and Llama 3.1 8B to fit the NVIDIA L4 24 GB VRAM budget while maintaining serving throughput targets. DCGM Exporter monitored live GPU utilisation (19.3 GB/24 GB VRAM, 49°C, 33 W) in production.</li>
</ul>

<p>Callosum is building the routing and scheduling layer that sits between AI workloads and heterogeneous accelerators — the accelerator systems software role is exactly the hardware-software boundary I want to operate at. I am happy to relocate to London.</p>
""",
    },
    {
        "slug": "deepmind_model-inference-engineer",
        "company": "Google DeepMind",
        "recipient": "Google DeepMind, London, UK",
        "body": """
<p>I am writing to apply for the Software Engineer, Model Inference role at Google DeepMind.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>CUDA-level inference bottleneck profiling:</strong> Using NVIDIA Nsight Systems and Compute, I profiled CUDA KV cache operations on RTX 4090 hardware, identified memory bandwidth as the primary bottleneck, and retuned kernel access patterns for a 3.8× throughput improvement — with 18× latency reduction via continuous batching redesign. Documented in <a href="https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive">phase2-llm-inference-deep-dive</a>.</li>
  <li><strong>Distributed ML inference optimisation — H100 NVLink at TP=2:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2 — 576+ measurements across 9 context lengths and 8 concurrency levels. Peak: vLLM 5,965 tok/s. RadixAttention prefix caching: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 100% SLO compliance at concurrency 128. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>LLM architecture depth — from internals to production:</strong> Model architecture labs covering MHA/GQA/MLA attention variants, Dense vs MoE, VRAM modelling, AWQ/GPTQ quantisation, speculative decoding. End-to-end fine-tuning pipelines: Mistral 7B LoRA/PEFT on radiology corpus (+22% diagnostic accuracy); Phi-4 on Cosmopedia; Qwen3 LoRA/PEFT. Language model trained from scratch (Qwen3-TinyStories). MSc AI with Distinction, University of Strathclyde 2023.</li>
</ul>

<p>I am happy to relocate to London.</p>
""",
    },
    {
        "slug": "inherent_mts-inference-infrastructure",
        "company": "Inherent",
        "recipient": "Inherent, London, UK",
        "body": """
<p>I am writing to apply for the Member of Technical Staff, Infrastructure Engineer (Training &amp; Inference Systems) role at Inherent.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>Production LLM serving stack on GKE — end-to-end infrastructure ownership:</strong> <em>llm-inference-platform</em> on GKE (NVIDIA L4 24 GB, us-central1): vLLM 0.32.0 + SGLang 0.5.20 serving Qwen3 8B AWQ + Llama 3.1 8B AWQ, LiteLLM Proxy 1.40.0 gateway (least-busy routing, A/B weighted round-robin, Redis cache, PostgreSQL spend tracking), KEDA autoscaling on GPU queue depth, Argo CD GitOps, Argo Rollouts canary, Terraform IaC. LIVE: 723 requests, 1.25M+ tokens, $152.82 over 5.3 days.</li>
  <li><strong>Inference optimisation — H100 NVLink at scale:</strong> vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. RadixAttention: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 5,965 tok/s peak; 100% SLO compliance at concurrency 1–128. CUDA KV cache kernel profiling (Nsight): 3.8× throughput improvement, 18× latency reduction — identified memory bandwidth as bottleneck. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Full ML lifecycle from training to production:</strong> Fine-tuning pipelines (Mistral 7B LoRA/PEFT on radiology corpus: +22% diagnostic accuracy; Phi-4 on Cosmopedia; Qwen3 LoRA/PEFT). Language model trained from scratch (Qwen3-TinyStories: tokeniser training, architecture, training loop, generation eval). The full pipeline from research to production serving.</li>
</ul>

<p>I am happy to be in King's Cross.</p>
""",
    },
    {
        "slug": "anthropic_inference-velocity",
        "company": "Anthropic",
        "recipient": "Anthropic",
        "body": """
<p>I am writing to apply for the Staff+ Software Engineer, Inference Velocity role at Anthropic. I use Claude in production daily and care deeply about the safety-reliability connection.</p>

<p>Three specific achievements that map directly to inference velocity:</p>
<ul>
  <li><strong>1,443× TTFT speedup and 5,965 tok/s peak — H100 inference at scale:</strong> vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2 — TTFT, TPOT, throughput, and SLO compliance across concurrency 1–128. RadixAttention prefix caching: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 100% SLO compliance throughout. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>3.87× throughput, 61.4% cost reduction — inference gateway velocity:</strong> <em>inference-optimizer</em>, a production AI Inference Gateway implementing 13 optimisation strategies across Claude, GPT-4o, and Gemini: parallel execution (3.87× faster), prompt caching (61.4% cost reduction), dynamic concurrency management (14× throughput), model routing (64.3% cheaper). Every improvement measured against a baseline. <a href="https://github.com/AyeniOluwatosinOlawale/inference-optimizer">GitHub</a>.</li>
  <li><strong>Production serving platform — full stack ownership:</strong> <em>llm-inference-platform</em> on GKE (NVIDIA L4 24 GB): vLLM 0.32.0 + SGLang 0.5.20, LiteLLM Proxy gateway (least-busy routing, A/B weighted round-robin, Redis cache, PostgreSQL spend tracking), KEDA autoscaling on GPU queue depth (not CPU — GPU pods at 5–15% CPU when saturated), Argo CD GitOps, Terraform IaC. LIVE: 723 requests, 1.25M+ tokens, $152.82 over 5.3 days. CUDA kernel profiling (Nsight): 3.8× throughput improvement, 18× latency reduction.</li>
</ul>

<p>I am a focused, independent engineer who ships: from a research question to a live benchmark with published results in days. I look forward to hearing from you.</p>
""",
    },
    {
        "slug": "assemblyai_senior-inference-engineer",
        "company": "AssemblyAI",
        "recipient": "AssemblyAI",
        "body": """
<p>I am writing to apply for the Senior Software Engineer, Inference role at AssemblyAI.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>Production LLM inference platform — real-time streaming at scale:</strong> <em>llm-inference-platform</em> on GKE (NVIDIA L4 24 GB, us-central1): vLLM 0.32.0 (PagedAttention, continuous batching, streaming) + SGLang 0.5.20 (RadixAttention, real-time token streaming) serving Qwen3 8B AWQ + Llama 3.1 8B AWQ, LiteLLM Proxy 1.40.0 gateway (least-busy routing, A/B weighted round-robin, Redis response cache, PostgreSQL spend tracking), KEDA autoscaling on GPU queue depth. LIVE: 723 requests, 1.25M+ tokens, $152.82 infra over 5.3 days.</li>
  <li><strong>Sub-500 ms end-to-end latency under concurrent load — high-throughput NLP pipeline:</strong> High-throughput real-time NLP pipeline for EduTechConnect delivering sub-500 ms end-to-end latency under concurrent load: structured output extraction, automatic retries, full observability, Supabase (PostgreSQL) for high-concurrency data persistence. Latency holding under bursty concurrent load is a constraint I engineered around directly.</li>
  <li><strong>H100 SLO compliance and throughput — production measurement rigour:</strong> vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2 — TTFT, TPOT, throughput, SLO compliance at concurrency 1–128. Peak: 5,965 tok/s; 100% SLO compliance at concurrency 128. RadixAttention: 1,443× TTFT speedup at 131K-token context. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
</ul>

<p>I am UK Remote and available to start immediately.</p>
""",
    },
    {
        "slug": "gresearch_nlp-performance-engineer",
        "company": "G-Research",
        "recipient": "G-Research, London, UK",
        "body": """
<p>I am writing to apply for the NLP Performance Engineer role at G-Research. With hands-on production experience in vLLM, SGLang, TensorRT-LLM, and CUDA kernel profiling, I am directly aligned with the technical depth this role demands.</p>

<p>Three achievements most relevant to your requirements:</p>
<ul>
  <li><strong>H100 NVL benchmark — vLLM vs SGLang:</strong> I benchmarked vLLM v0.30 against SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4) running Qwen3-8B in BF16 with tensor parallelism 2. Peak throughput: 5,965 tok/s; 100% SLO compliance from concurrency 1 to 128; 1,443× TTFT speedup via RadixAttention prefix caching (39 ms vs 55,565 ms at 131K-token context). Live at <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>CUDA-level KV cache optimisation:</strong> Using NVIDIA Nsight Systems and Compute, I identified a memory bandwidth bottleneck in KV cache ops on RTX 4090 hardware and tuned the kernel access pattern, delivering a 3.8× throughput improvement without hardware change. I followed this with an 18× inference latency reduction through continuous batching redesign.</li>
  <li><strong>Production inference gateway at scale:</strong> I built <em>inference-optimizer</em> — implementing parallel execution (3.87× faster), prompt caching (61.4% cost reduction), model routing (64.3% cheaper), and concurrency management (14× throughput) across Claude, GPT-4o, and Gemini.</li>
</ul>

<p>G-Research's reputation for hiring engineers who combine rigorous quantitative thinking with systems depth is exactly the environment I want to work in. The intersection of NLP at scale and GPU performance engineering is where I have focused my independent work for the past two years.</p>

<p>I am happy to walk through the benchmarks in detail, provide compiled materials, or discuss my approach to GPU profiling and serving stack design. I look forward to speaking.</p>
""",
    },
    {
        "slug": "wayve_inference-optimisation",
        "company": "Wayve",
        "recipient": "Wayve, London, UK",
        "body": """
<p>I am applying for the Staff ML Performance Engineer (Inference Optimisation) role at Wayve. I bring production-grade experience in GPU inference optimisation — CUDA profiling, KV cache tuning, serving framework benchmarking on H100 hardware — and I am genuinely excited about the inference challenges involved in deploying large end-to-end neural driving models at scale.</p>

<p>Three specific achievements relevant to what Wayve is building:</p>
<ul>
  <li><strong>H100 inference benchmarks:</strong> I benchmarked vLLM v0.30 against SGLang v0.5.20 on 2× H100 NVL 94 GB GPUs (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. TTFT, TPOT, and throughput measured across concurrency 1–128. Peak: 5,965 tok/s; RadixAttention: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 100% SLO compliance. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app</a>.</li>
  <li><strong>CUDA kernel profiling — KV cache bottleneck:</strong> Using NVIDIA Nsight Systems and Compute, I profiled KV cache CUDA operations on RTX 4090 hardware, identified the memory bandwidth bottleneck, and retuned the kernel access pattern to deliver 3.8× throughput improvement. This required reading warp occupancy reports and memory transaction traces directly — not just running benchmarking scripts.</li>
  <li><strong>Production Kubernetes serving stack:</strong> I built <em>vllm-k8s-stack</em> — production LLM serving with vLLM, KV-cache-aware request routing, HPA autoscaling on GPU node pools, and Prometheus/Grafana observability. This is the infrastructure pattern I would bring to Wayve's inference deployment challenges.</li>
</ul>

<p>Wayve's approach of training one end-to-end neural model rather than modular sensor pipelines is what first caught my attention. The inference throughput and latency requirements for real-time autonomous driving decisions sit exactly at the boundary of model architecture and serving infrastructure that I have been building toward. I am open to relocating to London.</p>
""",
    },
    {
        "slug": "perplexity_ai-inference-engineer",
        "company": "Perplexity AI",
        "recipient": "Perplexity AI",
        "body": """
<p>I am applying for the Member of Technical Staff (AI Inference Engineer) role at Perplexity AI. Perplexity's product is only as good as the inference latency behind it — every query is a race between model quality and response time, and I have spent the last two years making that race faster.</p>

<p>Three achievements that speak directly to Perplexity's inference requirements:</p>
<ul>
  <li><strong>H100 NVL — latency at the microsecond level:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. Peak throughput: 5,965 tok/s. Critical finding: RadixAttention prefix caching reduced TTFT from 55,565 ms to 39 ms — a 1,443× speedup — at 131K-token context with 100% SLO compliance at concurrency 128. Full benchmark: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Production inference gateway — 13 optimisations:</strong> I built <em>inference-optimizer</em>, a production-grade AI Inference Gateway across Claude, GPT-4o, and Gemini: parallel execution (3.87× faster), prompt caching (61.4% cost reduction), model routing (64.3% cheaper), dynamic concurrency (14× throughput). The same architecture patterns apply directly to high-throughput query serving at Perplexity's scale.</li>
  <li><strong>GPU profiling and CUDA kernel work:</strong> Using NVIDIA Nsight Systems and Compute, I diagnosed a memory bandwidth bottleneck in KV cache CUDA ops and retuned the kernel, delivering 3.8× throughput improvement. Also achieved 18× latency reduction through continuous batching pipeline redesign.</li>
</ul>

<p>Perplexity's engineering challenge is unique: sub-second answers over a live web index using frontier models, at millions of queries per day. That is the class of inference problem I find most interesting — where the gap between a fast system and a slow one is the product itself. I look forward to hearing from you.</p>
""",
    },
    {
        "slug": "anthropic_staff-inference-engineer",
        "company": "Anthropic",
        "recipient": "Anthropic",
        "body": """
<p>I am applying for the Staff Software Engineer, Inference role at Anthropic. I have spent two years building the kind of inference infrastructure this role is designed to scale — GPU serving stacks, batching pipelines, KV cache optimisation, multi-provider routing, and Kubernetes-based deployment — and I have done it while using Claude as my primary LLM provider.</p>

<p>Three achievements most relevant to the scope of this role:</p>
<ul>
  <li><strong>Distributed inference at H100 scale:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. Measured TTFT, TPOT, throughput, and SLO compliance across concurrency 1–128. Peak: 5,965 tok/s. RadixAttention: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context. Every result is published live at <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Production inference gateway — batching, caching, routing:</strong> I built <em>inference-optimizer</em> — parallel execution (3.87× faster), prompt caching (61.4% cost reduction), model routing (64.3% cheaper), dynamic concurrency (14× throughput) across Claude, GPT-4o, and Gemini. These architecture decisions map directly to the batching, routing, and caching challenges in serving Claude at scale.</li>
  <li><strong>Kubernetes GPU serving infrastructure:</strong> I built <em>vllm-k8s-stack</em> — production LLM serving on Kubernetes with KV-cache-aware routing, HPA autoscaling on GPU node pools, and Prometheus/Grafana observability. Also profiled CUDA KV cache kernels with NVIDIA Nsight, identifying and fixing a memory bandwidth bottleneck that delivered 3.8× throughput improvement.</li>
</ul>

<p>Anthropic's mission to build safe and beneficial AI is one I take seriously — I use Claude in production and I have written about inference engineering publicly. The Staff role here is a chance to work on the infrastructure that underpins that mission at scale. I am open to relocating to London and available to interview at your convenience.</p>
""",
    },
    {
        "slug": "leonardo_ai-platform-engineer",
        "company": "Leonardo UK",
        "recipient": "Leonardo UK, Edinburgh",
        "body": """
<p>I am applying for the AI Platform Engineer role at Leonardo UK. The platform layer you are describing — model serving, inference runtimes, AI gateways, and Kubernetes-based GPU infrastructure — is precisely what I have been building independently, and the Edinburgh hybrid arrangement is ideal from my base in Glasgow.</p>

<p>Three achievements that map directly to what this role requires:</p>
<ul>
  <li><strong>Production Kubernetes LLM serving platform:</strong> I built <em>vllm-k8s-stack</em> — production LLM inference on Kubernetes using a vLLM serving engine, KV-cache-aware request routing, HPA autoscaling on GPU node pools, and a Prometheus/Grafana observability stack. This is the same platform layer above managed GPU infrastructure that Leonardo is looking to own and operate — designed for multi-tenant concurrent workloads with resource controls and availability monitoring. <a href="https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack">github.com/AyeniOluwatosinOlawale/vllm-k8s-stack</a></li>
  <li><strong>Production AI Gateway — authentication, routing, rate limiting:</strong> I built <em>inference-optimizer</em>, a production AI Inference Gateway spanning Claude, GPT-4o, Gemini, and self-hosted vLLM. It handles authentication, model routing (64.3% cost reduction), rate limiting, parallel execution (3.87× faster), and prompt caching (61.4% cost reduction) — with real-time usage monitoring and audit logging. This is the practical equivalent of LiteLLM or Bifrost deployed as an enterprise AI gateway, which Leonardo explicitly lists as a key area of experience. Live at <a href="https://inference-web-theta.vercel.app">inference-web-theta.vercel.app</a>.</li>
  <li><strong>H100 inference platform operations:</strong> I benchmarked and operated vLLM and SGLang on 2× NVIDIA H100 NVL 94 GB hardware — measuring throughput (5,965 tok/s peak), TTFT, TPOT, and SLO compliance across concurrency 1–128. 100% SLO compliance. I also profiled GPU utilisation with NVIDIA Nsight Systems to identify and resolve performance bottlenecks — the same GPU performance and utilisation management this role requires.</li>
</ul>

<p>Leonardo's focus on making AI capabilities easy to consume for engineering teams while maintaining security, performance, and availability controls resonates with how I have approached building internal AI platform infrastructure. Operating in a secure enterprise environment with restricted internet access is a constraint I have designed around directly — API credential management, offline-capable service design, and air-gap-friendly deployment patterns are part of my operational practice.</p>

<p>I am happy to discuss the architecture of any of these systems in detail, walk through the Kubernetes serving configuration, or demonstrate the gateway observability setup. I look forward to hearing from you.</p>
""",
    },
    {
        "slug": "doubleword_inference-research",
        "company": "Doubleword",
        "recipient": "Doubleword, London, UK",
        "body": """
<p>I am writing to apply for the Member of Technical Staff: Inference Research role at Doubleword. Your focus on multi-LoRA serving, GPU architecture, and speculative decoding is exactly the class of problem I have been building toward — and I have the benchmarks to prove it.</p>

<p>Three specific achievements relevant to this role:</p>
<ul>
  <li><strong>H100 NVL inference research — RadixAttention and prefix caching:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. The critical finding was the impact of RadixAttention prefix caching in memory-constrained long-context settings: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context, with 100% SLO compliance at concurrency 128 and peak throughput of 5,965 tok/s. Results: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app</a>.</li>
  <li><strong>CUDA kernel profiling and speculative decoding:</strong> Using NVIDIA Nsight Systems and Compute, I profiled KV cache CUDA ops on RTX 4090 hardware — identified memory bandwidth as the bottleneck and retuned kernel access patterns for 3.8× throughput improvement. I also ran speculative decoding experiments across vLLM and SGLang to characterise speedup vs draft model overhead tradeoffs, documented in <em>open-model-engine</em>.</li>
  <li><strong>Multi-modal LLM inference — vLLM-Omni:</strong> I built <em>lab-vllm-omni</em>, a phased inference lab covering all 5 output modalities (text, audio, image, video, structured output) — characterising throughput, memory pressure, and scheduling behaviour across modalities. Directly relevant to serving diverse inference workloads efficiently.</li>
</ul>

<p>Doubleword's approach — small team, deep technical work, research-to-production focus — is exactly what I want. I am based in Glasgow and happy to relocate to London; Farringdon 2–3 days/week is workable.</p>
""",
    },
    {
        "slug": "msr-cambridge_ml-research-engineer",
        "company": "Microsoft Research Cambridge",
        "recipient": "Research Engineering, Microsoft Research Cambridge, Cambridge, UK",
        "body": """
<p>I am writing to apply for the Senior Machine Learning Research Engineer position at Microsoft Research Cambridge. MSR's work at the intersection of foundational research and large-scale systems is exactly the environment I am seeking — a place where rigorous benchmarking, novel training approaches, and production deployment are all part of the same conversation.</p>

<p>Three achievements most relevant to this role:</p>
<ul>
  <li><strong>Full ML training pipeline at GPU scale:</strong> I have fine-tuned Mistral 7B with LoRA/PEFT on a radiology corpus — complete pipeline: dataset curation, tokenisation, training, evaluation, and production API deployment (+22% diagnostic accuracy, −35% hallucination rate). I subsequently fine-tuned Phi-4 on the Cosmopedia dataset and trained a Qwen3-based language model from scratch — tokeniser, architecture configuration, training loop, and generation evaluation. These are end-to-end pipelines, not isolated scripts.</li>
  <li><strong>H100 NVL benchmarking — inference at scale:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (CUDA 13.4, TP=2) — 576+ measurement records across 9 context lengths and 8 concurrency levels. Key finding: RadixAttention prefix caching delivers a 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context, with 100% SLO compliance at concurrency 128. Peak throughput: 5,965 tok/s. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Automated evaluation harness — closed and open engines:</strong> I built <em>inference-harness</em>, a unified benchmark framework spanning closed APIs (Claude, GPT, Gemini) and open serving engines (vLLM, SGLang, TensorRT-LLM) with GPU profiling via NVIDIA Nsight and automated evaluation reporting. Rigorous evaluation methodology — not just latency but SLO compliance, throughput/cost Pareto, and regression detection across versions.</li>
</ul>

<p>What draws me to MSR Cambridge specifically is the combination of research depth and engineering rigour. The work published on model training, evaluation methodology, and inference systems is reference material for decisions I make week to week. I hold an MSc in AI with Distinction from the University of Strathclyde (2023) and am open to relocating to Cambridge.</p>
""",
    },
    {
        "slug": "doubleword_inference-systems",
        "company": "Doubleword",
        "recipient": "Doubleword, London, UK",
        "body": """
<p>I am writing to apply for the Member of Technical Staff: Inference Systems role at Doubleword. Building a distributed batch inference platform that handles high load with low latency is exactly the kind of systems problem I find most interesting — and I have built the closest equivalent I could as an independent engineer.</p>

<p>Three achievements directly relevant to what this role requires:</p>
<ul>
  <li><strong>Kubernetes LLM serving platform:</strong> I built <em>vllm-k8s-stack</em> — production LLM serving on Kubernetes with a vLLM backend, KV-cache-aware request routing, HPA autoscaling on GPU node pools, and a Prometheus/Grafana observability stack. The system was designed around the constraint that KV cache state cannot be migrated mid-request — so routing decisions must account for prefix reuse. This is the core challenge in a batch inference platform. <a href="https://github.com/AyeniOluwatosinOlawale/vllm-k8s-stack">GitHub</a></li>
  <li><strong>Database optimisation under concurrent load:</strong> I run Supabase (PostgreSQL) as the primary data layer for multi-tenant production applications — designed schemas for concurrent session workloads, tuned query plans for hot paths, and instrumented with real-time observability. Sub-500 ms end-to-end latency under bursty concurrent load is a constraint I have engineered around directly.</li>
  <li><strong>H100 SLO compliance at scale:</strong> Benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL 94 GB measuring throughput, TTFT, TPOT, and SLO compliance across concurrency 1–128. Peak: 5,965 tok/s; 100% SLO compliance at concurrency 128. Understanding where a serving system breaks its SLO guarantees is as important as peak throughput. <a href="https://inference-web-theta.vercel.app/benchmarks/llm">Live results</a>.</li>
</ul>

<p>I write primarily in Python but am actively building Rust tooling for inference systems — I understand why Rust is the right choice for a low-latency inference platform. I am open to relocating to London; Farringdon 2–3 days/week is workable.</p>
""",
    },
    {
        "slug": "doubleword_senior-infra-engineer",
        "company": "Doubleword",
        "recipient": "Doubleword, London, UK",
        "body": """
<p>I am writing to apply for the Senior Infrastructure Engineer (LLM Inference Systems) role at Doubleword. Designing and operating the infrastructure layer that keeps a GPU inference cluster running at throughput — batch job scheduling, request routing, SLO compliance under load — is exactly the systems problem I have been building toward independently.</p>

<p>Three achievements directly relevant to what this role requires:</p>
<ul>
  <li><strong>Production LLM Inference Platform on Kubernetes:</strong> I built <em>llm-inference-platform</em> — vLLM + SGLang + LiteLLM gateway deployed on RunPod and Vast.ai GPU cloud, with KEDA event-driven autoscaling, Prometheus/Grafana/Loki/AlertManager observability, and Velero backup. The platform handles multi-tenant request routing and GPU pool management — a complete production inference infrastructure stack. <a href="https://github.com/AyeniOluwatosinOlawale/llm-inference-platform">GitHub</a></li>
  <li><strong>H100 GPU cluster operations and SLO compliance:</strong> I benchmarked and operated vLLM v0.30 and SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), measuring throughput, TTFT, TPOT, and SLO compliance across concurrency 1–128. Peak: 5,965 tok/s; 100% SLO compliance at concurrency 128. RadixAttention prefix caching: 1,443× TTFT speedup at 131K-token context. This is the level of rigor I apply to serving infrastructure decisions. <a href="https://inference-web-theta.vercel.app/benchmarks/llm">Live results</a>.</li>
  <li><strong>KV-cache-aware routing and GPU profiling:</strong> I designed KV-cache-aware request routing for vllm-k8s-stack — routing decisions account for prefix reuse so cache state is not wasted across GPU nodes. I also profiled CUDA KV cache ops with NVIDIA Nsight Systems and Compute, identified a memory bandwidth bottleneck, and retuned kernel access patterns for a 3.8× throughput improvement. Infrastructure-level thinking, not just configuration.</li>
</ul>

<p>I am based in Glasgow and open to London 2–3 days/week. I write primarily in Python with active Rust tooling work; I understand why low-latency infrastructure demands Rust for the hot path.</p>
""",
    },
    {
        "slug": "nebius_ml-engineer-llm-inference",
        "company": "Nebius",
        "recipient": "Nebius",
        "body": """
<p>I am writing to apply for the ML Engineer, LLM Training &amp; Inference Optimization role at Nebius. Nebius's applied AI platform and Token Factory's focus on efficient open model deployment is exactly where I want to contribute.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>H100 NVL inference:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. RadixAttention prefix caching: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 5,965 tok/s peak; 100% SLO compliance at concurrency 1–128. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a></li>
  <li><strong>Production cost and throughput:</strong> Via vLLM/SGLang continuous batching and KV cache optimisation on RTX 4090, I achieved 28× LLM cost reduction and 3.8× throughput improvement. CUDA KV cache kernel profiling with Nsight identified memory bandwidth as bottleneck; 18× latency reduction via continuous batching redesign.</li>
  <li><strong>Full LLM lifecycle:</strong> Fine-tuning pipelines (Mistral 7B, Phi-4, Qwen3 via LoRA/PEFT), trained LM from scratch (Qwen3-TinyStories), AWQ/GPTQ quantisation, model architecture labs (MHA/GQA/MLA, Dense vs MoE, VRAM modelling).</li>
</ul>

<p>I look forward to hearing from you.</p>
""",
    },
    {
        "slug": "fractile_ml-runtime-engineer",
        "company": "Fractile",
        "recipient": "Fractile",
        "body": """
<p>I am writing to apply for the ML Runtime Engineer role at Fractile. I have deep hands-on experience integrating vLLM and SGLang inference engines, implementing and profiling KV cache strategies, and characterising paged attention behaviour at GPU level — which makes Fractile's mission of co-designing a hardware-native ML runtime with custom AI accelerators a natural next step for me.</p>

<p>Three specific achievements relevant to this role:</p>
<ul>
  <li><strong>vLLM and SGLang runtime characterisation:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. Characterised paged attention and KV cache scheduling under memory pressure at 131K-token context: RadixAttention prefix caching delivered a 1,443× TTFT speedup (39 ms vs 55,565 ms), with 100% SLO compliance at concurrency 1–128. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a></li>
  <li><strong>CUDA KV cache kernel profiling:</strong> Using NVIDIA Nsight Systems and Compute, I profiled CUDA KV cache operations on RTX 4090 hardware, identified memory bandwidth as the primary bottleneck, and retuned kernel access patterns for a 3.8× throughput improvement — and 18× latency reduction via continuous batching redesign. Documented in <a href="https://github.com/AyeniOluwatosinOlawale/phase2-llm-inference-deep-dive">phase2-llm-inference-deep-dive</a>.</li>
  <li><strong>Speculative decoding and quantisation:</strong> Ran speculative decoding experiments across vLLM and SGLang; implemented AWQ/GPTQ pipelines; built model architecture labs (transformer internals, GQA/MQA/MLA, VRAM modelling).</li>
</ul>

<p>Fractile is building something genuinely novel: a hardware accelerator designed from the ground up for LLM inference, with a software runtime that can fully exploit its architecture. The ML Runtime Engineer role — integrating with vLLM and SGLang, building proof-of-concept KV cache management, and working on the paged attention layer — maps directly onto where I have spent the last two years. I'm happy to relocate to London or Bristol.</p>
""",
    },
    {
        "slug": "hcompany_research-engineer-inference",
        "company": "H Company",
        "recipient": "H Company",
        "body": """
<p>I am writing to apply for the Research Engineer, Model Inference &amp; Serving role at H Company. The challenge of owning the end-to-end inference stack for multimodal agentic models — optimising latency, throughput, and cost simultaneously — is exactly the problem class I have been building toward.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>End-to-end inference stack ownership:</strong> I benchmarked and tuned vLLM v0.30 vs SGLang v0.5.20 on 2× H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2 — measuring TTFT, TPOT, and throughput across concurrency 1–128. RadixAttention prefix caching: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 5,965 tok/s peak throughput; 100% SLO compliance. Complete inference stack ownership from hardware selection through kernel profiling to live production dashboard. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a></li>
  <li><strong>Multimodal inference characterisation:</strong> I built <em>lab-vllm-omni</em>, a phased inference lab for vLLM-Omni covering all 5 output modalities — text, audio, image, video, structured output. Characterised throughput, memory pressure, and scheduling behaviour across modalities, directly informing the serving challenges for multimodal agentic systems.</li>
  <li><strong>Production cost and latency reduction at scale:</strong> Via vLLM/SGLang optimisation on RTX 4090, I achieved 28× LLM cost reduction and 3.8× throughput improvement. I also built the <em>inference-optimizer</em> production gateway delivering 3.87× throughput, 61.4% cost reduction, and 64.3% cheaper routing across four providers — the multi-provider routing pattern that underpins agentic inference at scale.</li>
</ul>

<p>H Company's focus on building frontier multimodal agentic models — and the inference serving challenges that come with them — is where I want to contribute. I'm happy to be in the London office 3 days/week and am open to relocation.</p>
""",
    },
    {
        "slug": "fuseenergy_ai-inference-engineer",
        "company": "Fuse Energy",
        "recipient": "Fuse Energy, London, UK",
        "body": """
<p>I am applying for the AI Inference Engineer role at Fuse Energy. The founding ownership scope — defining and building how Fuse serves AI inference workloads at scale, reporting directly to the CTO — is exactly the kind of full-stack serving challenge I have been building toward independently.</p>

<p>Three specific achievements that map directly to what you need:</p>
<ul>
  <li><strong>Production LLM inference platform on GKE — end-to-end ownership:</strong> I designed and ran a complete LLM serving platform on Google Kubernetes Engine (NVIDIA L4 24 GB): vLLM 0.32.0 + SGLang 0.5.20 serving Qwen3 8B AWQ and Llama 3.1 8B AWQ, with a LiteLLM Proxy gateway (least-busy routing, A/B weighted round-robin, Redis response cache, PostgreSQL spend tracking). KEDA autoscaling on queue depth — not CPU, because GPU pods sat at 5–15% CPU when saturated. Over 5.3 live days: 723 requests, 1.25M+ tokens, $28.74/day infra cost. This is the full founding-engineer scope: serving design, autoscaling policy, cost optimisation, and observability from scratch.</li>
  <li><strong>KV cache optimisation, batching, speculative decoding — across hardware:</strong> On RTX 4090 I achieved 28× cost reduction and 18× latency improvement via continuous batching and KV cache tuning. CUDA-level profiling with NVIDIA Nsight identified the memory bandwidth bottleneck; retuning kernel access patterns gave 3.8× throughput improvement. On 2× H100 NVL hardware I measured 1,443× TTFT speedup via RadixAttention prefix caching at 131K-token context, with 100% SLO compliance at concurrency 128 and peak 5,965 tok/s — published live at <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Autoscaling and capacity planning at serving layer:</strong> Built <em>vllm-k8s-stack</em> — KV-cache-aware routing, HPA autoscaling on GPU node pools, per-node hostPath weight caching (cold load 5 min → cached 30 sec), Prometheus/Grafana/AlertManager observability, and Argo CD GitOps. Scaled serving from zero with a defined SLO budget and measured cost per request at each concurrency level.</li>
</ul>

<p>I am drawn to Fuse Energy's ambition to build a dedicated AI serving team from the ground up in the energy sector. Energy applications are uniquely demanding — reliability and latency guarantees matter when AI drives real-time operational decisions — and the cost sensitivity of inference at scale makes KV cache efficiency and smart routing not nice-to-haves but competitive necessities. Building that layer end-to-end is where I operate best.</p>

<p>I work well in founding-team environments: comfortable making architecture decisions with limited information, iterating fast, and owning both design and production reliability. I look forward to hearing from you.</p>
""",
    },
    {
        "slug": "anthropic_staff-inference-engineer-london",
        "company": "Anthropic (London)",
        "recipient": "Anthropic, London, UK",
        "body": """
<p>I am applying for the Staff Software Engineer, Inference role at Anthropic London. I have spent two years building the class of systems this role will scale — production LLM inference platforms, GPU serving stacks, batching pipelines, KV cache optimisation, multi-provider routing, and Kubernetes-based deployment. I have done this work independently, from design through deployment to live production traffic, using Claude as my primary API provider.</p>

<p>Three achievements that map directly to the scope of this role:</p>
<ul>
  <li><strong>Production LLM inference platform on GKE:</strong> I built <em>llm-inference-platform</em> — a full production serving stack on Google Kubernetes Engine (NVIDIA L4 24 GB) running vLLM 0.32.0 (PagedAttention, continuous batching) and SGLang 0.5.20 (RadixAttention, scales-to-zero) behind LiteLLM Proxy 1.40.0. Gateway implements least-busy routing, A/B weighted round-robin, Redis response caching, and PostgreSQL spend tracking. KEDA autoscaling on GPU queue depth — not CPU (GPU pods at 5–15% CPU when saturated). Argo CD GitOps, Argo Rollouts canary, Traefik TLS, Terraform IaC. LIVE: 723 requests, 1.25M+ tokens, $152.82 over 5.3 days.</li>
  <li><strong>H100 inference benchmarking — published results:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2, across concurrency 1–128. Peak: 5,965 tok/s. RadixAttention: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context. 100% SLO compliance. Results live at <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Inference Gateway — routing, caching, batching at scale:</strong> I built <em>inference-optimizer</em> — a production AI Inference Gateway implementing 13 optimisation strategies across Claude, GPT-4o, and Gemini: parallel execution (3.87× faster), prompt caching (61.4% cost reduction), model routing (64.3% cheaper), and dynamic concurrency management (14× throughput).</li>
</ul>

<p>The London team working on Claude's inference infrastructure is exactly where I want to apply this experience. I use Claude in production daily and I take the safety-reliability connection seriously. I am planning to relocate to London and available to interview at your convenience.</p>
""",
    },
    {
        "slug": "inworldai_ml-engineer-serving",
        "company": "Inworld AI",
        "recipient": "Inworld AI",
        "body": """
<p>I am writing to apply for the Staff / Principal Machine Learning Engineer (Serving/Inference) role at Inworld AI. The clearest signal that this role is right for me: I have already built and benchmarked the exact technology stack it demands — vLLM, SGLang, TensorRT-LLM, and CUDA-optimised inference pipelines on H100 and RTX 4090 hardware — and I am ready to take those learnings into Inworld's production realtime serving environment at scale.</p>

<p>Three achievements that map directly to this role:</p>
<ul>
  <li><strong>H100 benchmarking at production scale:</strong> On dual NVIDIA H100 NVL 94GB (NVLink 4.0, CUDA 13.4) I benchmarked vLLM v0.30 vs SGLang v0.5.20 serving Qwen3-8B BF16 with TP=2. SGLang's RadixAttention prefix caching delivered a <strong>1,443× TTFT speedup</strong> at 131K-token context. I built the live results dashboard at <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a> — this is the level of rigour I bring to serving infrastructure decisions.</li>
  <li><strong>Multimodal inference on vLLM-Omni:</strong> My <em>lab-vllm-omni</em> project built a phased inference lab across all five output modalities — text, audio, image, video, and structured output. Inworld serves speech models and LLMs together in a realtime consumer-facing loop; I have worked through the exact latency and scheduling tradeoffs that makes hard.</li>
  <li><strong>Production serving from cloud to Kubernetes:</strong> My <em>llm-inference-platform</em> deploys vLLM + SGLang + LiteLLM gateway on RunPod and Vast.ai with KEDA autoscaling, Prometheus/Grafana/Loki/AlertManager observability, and Velero backup — a complete production inference stack, not a demo.</li>
</ul>

<p>Inworld AI sits at the intersection of realtime AI and consumer-grade low latency — building first-party speech models and serving multimodal LLMs as modular APIs for high-volume workloads. That combination of speech, LLM, and production reliability is exactly the class of problem I have been building toward. The latency constraints on a voice-first AI product are unforgiving, and I am drawn to working where the gap between a good model and a good user experience is almost entirely a serving engineering problem.</p>

<p>I enjoy working in small, technically deep teams where shipping reliable systems matters more than process. I look forward to the possibility of discussing how I can contribute to Inworld's inference infrastructure.</p>
""",
    },
    {
        "slug": "anthropic_cluster-infrastructure-engineer",
        "company": "Anthropic (London)",
        "recipient": "Anthropic, London, UK",
        "body": """
<p>I am applying for the Staff Cluster Infrastructure Engineer role at Anthropic London. Building and operating the GPU compute infrastructure that trains Claude — at the reliability and scale that frontier AI demands — is the most consequential infrastructure problem I know of, and it is exactly where I want to apply my experience.</p>

<p>Three specific achievements that map directly to this role:</p>
<ul>
  <li><strong>Production GPU cluster infrastructure — end-to-end ownership:</strong> I designed, provisioned, and operated a full production GPU cluster on Google Kubernetes Engine (NVIDIA L4 24GB) using Terraform IaC: node pools, networking, IAM, GCS storage, cluster security policies. Kyverno pod security admission, NetworkPolicy default-deny across namespaces, cert-manager TLS, KEDA autoscaling on GPU queue depth (not CPU — GPU pods sat at 5–15% CPU when saturated). Argo CD GitOps with Argo Rollouts canary deployments. LIVE over 5.3 days: 723 requests, 1.25M+ tokens, $152.82 infrastructure cost — this is full cluster lifecycle ownership, not a demo.</li>
  <li><strong>GPU observability and reliability at the hardware level:</strong> I built a 27-target Prometheus stack with DCGM Exporter for GPU telemetry, AlertManager with 6 alert rules (memory pressure, pod restart loops, SLO breach), Grafana dashboards for cluster health, and Loki + FluentBit DaemonSet for structured log aggregation. At the CUDA level, I used NVIDIA Nsight Systems/Compute to profile kernel execution on H100 NVL hardware: identified a memory bandwidth bottleneck in KV cache access patterns, achieving 3.8× throughput improvement and a 1,443× TTFT speedup via RadixAttention prefix caching at 131K-token context.</li>
  <li><strong>Infrastructure reliability under production load:</strong> Via continuous batching pipeline redesign and kernel-level optimisation on RTX 4090, I achieved 28× LLM cost reduction and 18× latency improvement. I built <em>vllm-k8s-stack</em> — KV-cache-aware routing, HPA/KEDA autoscaling, hostPath weight caching (5 min cold load → 30 s cached), Prometheus/Grafana/AlertManager, and Argo CD GitOps — a cluster serving stack built for reliability, not just throughput.</li>
</ul>

<p>The infrastructure challenges at Anthropic's scale — managing thousands of GPUs, maintaining cluster reliability during long training runs, ensuring network fabric health for all-reduce collectives, and keeping compute utilisation high — are the exact class of problem I have been building toward from first principles. I use Claude in production daily and I take the safety-reliability connection seriously: reliable infrastructure is what makes responsible AI possible.</p>

<p>I am planning to relocate to London and available to interview at your convenience.</p>
""",
    },
    {
        "slug": "cohere_inference-infrastructure",
        "company": "Cohere",
        "recipient": "Cohere, London, UK",
        "body": """
<p>I am applying for the Staff Software Engineer, Inference Infrastructure role at Cohere. I build and operate production LLM serving platforms at scale — Kubernetes, GPU fleets, multi-model routing, and full observability — and Cohere's focus on enterprise-grade open model deployment at the infrastructure layer is exactly the problem space I want to work on next.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>Production LLM serving platform on GKE:</strong> I designed and operated <em>llm-inference-platform</em> — a full production stack on GKE (NVIDIA L4 24 GB, us-central1) running vLLM 0.32.0 and SGLang 0.5.20 serving Qwen3 8B AWQ and Llama 3.1 8B AWQ. LiteLLM Proxy 1.40.0 gateway with least-busy routing, A/B weighted round-robin, Redis response cache, and PostgreSQL spend tracking. KEDA autoscaling on GPU queue depth (not CPU — GPU pods at 5–15% CPU when saturated). Argo CD GitOps (3-min sync) + Argo Rollouts canary. Full Terraform IaC. Served 723 live requests, 1.25M+ tokens, $152.82 infra over 5.3 days.</li>
  <li><strong>GPU infrastructure at scale — H100 benchmarking:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), serving Qwen3-8B BF16 at TP=2. Measured TTFT, TPOT, and throughput across concurrency 1–128. Peak: vLLM 5,965 tok/s. RadixAttention prefix caching delivered a 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context — 100% SLO compliance throughout. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Full observability and reliability stack:</strong> 27-target Prometheus stack + Grafana 13 (3 custom dashboards: engine comparison, GPU utilisation, gateway) + AlertManager (6 rules) + Loki + FluentBit DaemonSet + NVIDIA DCGM Exporter via custom PodMonitor. NetworkPolicy default-deny + Kyverno pod security. Per-node hostPath weight cache (cold: ~5 min → cached: ~30 s).</li>
</ul>

<p>Cohere occupies a rare position: building the enterprise LLM infrastructure layer that makes open models viable at production scale — serving commercial workloads with the reliability, latency, and cost guarantees that hyperscalers charge a premium for. The inference infrastructure team's challenge of running efficient, multi-tenant, low-latency serving across Cohere's model family is the class of problem I have been building towards independently. I am particularly drawn to working where inference efficiency is a core business priority, not an afterthought.</p>

<p>I am a focused, independent engineer who ships end to end: from Terraform and Kubernetes YAML to CUDA profiling to live dashboards. I look forward to discussing this role.</p>
""",
    },
    {
        "slug": "nebius_token-factory",
        "company": "Nebius",
        "recipient": "Nebius, London / Remote-UK",
        "body": """
<p>I am applying for the Senior ML Engineer (Token Factory) role at Nebius. I specialise in LLM inference serving, speculative decoding, and production model deployment — and Nebius's Token Factory platform, focused on high-performance open model serving with an emphasis on throughput, latency, and cost efficiency, is exactly where I want to contribute next.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>Speculative decoding and inference optimisation at H100 scale:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. Measured the full latency/throughput profile across concurrency 1–128. RadixAttention prefix caching delivered a 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; peak throughput: vLLM 5,965 tok/s, SGLang 5,646 tok/s; 100% SLO compliance throughout. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app/benchmarks/llm</a>.</li>
  <li><strong>Production cost reduction and quantisation:</strong> Via vLLM/SGLang continuous batching and KV cache optimisation on RTX 4090, I achieved 28× LLM cost reduction and 3.8× throughput improvement. I ran AWQ/GPTQ quantisation experiments for Qwen3 8B and Llama 3.1 8B, deployed AWQ models in production on GKE, and profiled CUDA KV cache kernels with Nsight to identify memory bandwidth as the bottleneck — yielding 18× latency reduction via continuous batching redesign.</li>
  <li><strong>Full model lifecycle — training to production:</strong> I have run end-to-end fine-tuning pipelines (Mistral 7B radiology fine-tune: +22% diagnostic accuracy; Phi-4 LoRA on Cosmopedia; Qwen3 via LoRA/PEFT), trained a character-level language model from scratch (Qwen3-TinyStories: tokenizer training, architecture, training loop, generation eval), and built model architecture labs covering MHA/GQA/MLA attention variants, Dense vs MoE, and VRAM modelling.</li>
</ul>

<p>Nebius's Token Factory is one of the few platforms where inference efficiency and model quality are treated as joint optimisation targets rather than separate concerns. The focus on speculative decoding, low-precision training, and high-performance open model deployment is precisely the problem space I have been investing in independently. The distributed remote-Europe team structure and the open-source commitments make it even more compelling.</p>

<p>I am a focused, independent engineer who ships: from a research question to a live benchmark with published results in days. I look forward to hearing from you.</p>
""",
    },
    {
        "slug": "elevenlabs_research-engineer-inference",
        "company": "ElevenLabs",
        "recipient": "ElevenLabs, London, UK",
        "body": """
<p>I am applying for the Research Engineer, Inference role at ElevenLabs. Building ultra-low-latency generative AI serving infrastructure where every millisecond directly impacts real-time voice synthesis is exactly the engineering challenge I have been working on.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>H100 NVL benchmark — 1,443× TTFT speedup:</strong> I benchmarked vLLM v0.30 vs SGLang v0.5.20 on 2× NVIDIA H100 NVL 94 GB (NVLink 4.0, CUDA 13.4), Qwen3-8B BF16, TP=2. RadixAttention prefix caching: 1,443× TTFT speedup (39 ms vs 55,565 ms) at 131K-token context; 100% SLO compliance at concurrency 128; peak: 5,965 tok/s. Live: <a href="https://inference-web-theta.vercel.app/benchmarks/llm">inference-web-theta.vercel.app</a>.</li>
  <li><strong>Nebius H100 SXM5 disaggregated inference benchmark:</strong> NVIDIA Dynamo 1.6.1 (NATS JetStream + NIXL KV transfer) vs llm-d across vLLM, SGLang, TensorRT-LLM — Qwen3-27B BF16 tp=2. 88,183 requests, 34.27 req/s, TTFT p95 2.76s, $1.09/GPU/hr. <a href="https://github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark">GitHub</a>.</li>
  <li><strong>Production GKE LLM serving platform:</strong> vLLM 0.32.0 + SGLang 0.5.20, NVIDIA L4, KEDA autoscaling on GPU queue depth, LiteLLM Proxy gateway (least-busy routing, A/B round-robin, Redis cache, PostgreSQL spend tracking), 27-target Prometheus + Grafana + AlertManager. LIVE: 723 requests, 1.25M+ tokens, $28.74/day.</li>
</ul>

<p>I am particularly excited about applying inference research — speculative decoding, serving-stack optimisation, latency profiling — to audio generation models at ElevenLabs' scale.</p>
""",
    },
    {
        "slug": "lumaai_inference-engineer",
        "company": "Luma AI",
        "recipient": "Luma AI, London, UK",
        "body": """
<p>I am applying for the Software Engineer, Inference role at Luma AI. Scaling GPU inference infrastructure for large-scale video and 3D generative models — where compute demands are substantially higher than text, and latency tolerance is tighter — is precisely the engineering frontier I am most excited to work on.</p>

<p>Three specific achievements directly relevant to this role:</p>
<ul>
  <li><strong>Production GKE LLM inference platform:</strong> vLLM 0.32.0 + SGLang 0.5.20 on NVIDIA L4, KEDA autoscaling on GPU queue depth, LiteLLM Proxy gateway (least-busy routing, A/B round-robin, Redis cache, PostgreSQL spend tracking), 27-target Prometheus + Grafana + AlertManager. LIVE: 723 requests, 1.25M+ tokens, $28.74/day.</li>
  <li><strong>Nebius H100 SXM5 disaggregated inference benchmark:</strong> NVIDIA Dynamo 1.6.1 (NATS JetStream + etcd + NIXL KV transfer) vs llm-d across vLLM, SGLang, TensorRT-LLM — Qwen3-27B BF16 tp=2. 88,183 requests, 34.27 req/s, TTFT p95 2.76s, $1.09/GPU/hr. <a href="https://github.com/AyeniOluwatosinOlawale/production-grade-nebius-llm-benchmark">GitHub</a>.</li>
  <li><strong>Multi-modal inference lab — all 5 vLLM-Omni modalities:</strong> <em>lab-vllm-omni</em> covers text, audio, image, video, and structured output — building practical intuition for the unique serving characteristics of each modality. For generative video and 3D models, memory bandwidth, batch strategy, and tensor parallelism trade-offs look quite different from text serving. <a href="https://github.com/AyeniOluwatosinOlawale/lab-vllm-omni">GitHub</a>.</li>
</ul>

<p>Luma AI's Dream Machine inference infrastructure — serving high-throughput video and 3D generation at production scale — is exactly the class of problem I want to work on. I look forward to the conversation.</p>
""",
    },
    {
        "slug": "isomorphic-labs_research-engineer-llm-performance",
        "company": "Isomorphic Labs",
        "recipient": "Isomorphic Labs, London, UK",
        "body": """
<p>I am applying for the Research Engineer (LLM Performance) position at Isomorphic Labs. My strongest fit signal is a direct overlap between this role's core focus — LLM post-training optimisation at scale and distributed inference performance profiling — and work I have been doing independently on production systems, including fine-tuning Mistral 7B on domain-specific scientific data and running 2×3 inference benchmarks across vLLM, SGLang, and TensorRT-LLM on Nebius H100 SXM5 hardware.</p>

<p>Specific achievements that map to your requirements:</p>
<ul>
  <li><strong>LLM Fine-tuning with Rigorous Evaluation:</strong> Fine-tuned Mistral 7B on radiology corpus using PEFT/LoRA — full pipeline from data curation to structured evaluation against clinician baselines. Result: +22% diagnostic accuracy. Also fine-tuned Phi-4 and Qwen3 on domain-specific datasets with custom evaluation harnesses tracking generation quality, latency, and accuracy at each checkpoint.</li>
  <li><strong>Distributed Inference Performance Profiling:</strong> Benchmarked vLLM 0.33.0, SGLang 0.5.23, and TRT-LLM 25.01 on 2× H100 SXM5 (tp=2, BF16) — 88,183 real requests at 34.27 req/s sustained, TTFT p95 2.76s under 500-VU stress. Separately measured 1,443× TTFT speedup via RadixAttention prefix caching at 131K-token context on H100 NVL hardware.</li>
  <li><strong>CUDA Kernel Profiling and Low-Precision Methods:</strong> Profiled KV cache CUDA kernels on RTX 4090 using NVIDIA Nsight Systems and Nsight Compute — identified memory bandwidth bottlenecks and achieved 3.8× throughput improvement. Applied AWQ quantisation for production serving, reducing cost 28× while maintaining output quality.</li>
  <li><strong>Post-Training Infrastructure at Scale:</strong> Operated production serving stacks on GKE (NVIDIA L4 24 GB) serving 1.25M+ tokens across Qwen3 8B AWQ and Llama 3.1 8B AWQ behind a LiteLLM gateway; KEDA autoscaling on GPU queue depth; full Prometheus/DCGM observability.</li>
</ul>

<p>Isomorphic Labs sits at a compelling intersection: the performance challenges of running frontier LLMs at scale, applied to problems in molecular biology and drug discovery where precision and reliability are non-negotiable. That is exactly the kind of environment where rigorous LLM performance engineering — not just chasing benchmark numbers but understanding why they move — matters most. The overlap between my radiology fine-tuning work and Isomorphic's application of LLMs to scientific domains gives me confidence I can contribute quickly.</p>

<p>I am a systematic engineer who enjoys reasoning about why performance degrades before reaching for optimisations. I look forward to hearing from you.</p>
""",
    },
]

# ── HTML BUILDERS ────────────────────────────────────────────────────────────

def build_cv_html(role):
    comps = "".join(
        f'<div class="cvitem"><div class="cvitem-label">{k}</div><div class="cvitem-val">{v}</div></div>'
        for k, v in role["competencies"]
    )
    projects = "".join(
        f'<div class="entry"><div class="entry-left" style="font-size:8pt;font-weight:700">{n}</div>'
        f'<div class="entry-right" style="font-size:8.5pt">{d}</div></div>'
        for n, d in role["projects"]
    )
    edu = "".join(
        f'<div class="entry"><div class="entry-left">{y}</div>'
        f'<div class="entry-right"><span class="entry-title">{deg}</span> — <span class="entry-org">{inst}</span>, <span class="entry-loc">{loc}</span></div></div>'
        for y, deg, inst, loc in COMMON["education"]
    )
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>{CSS_CV}</style></head><body>
<h1>{COMMON["name"]}</h1>
<div class="subtitle">{role["title"]} — {role["company"]}</div>
<div class="contact">{COMMON["contact"]}</div>
<hr class="title-rule">

<h2>Profile</h2>
<div class="tagline">{role["tagline"]}</div>

<h2>Core Competencies</h2>
{comps}

<h2>Professional Experience</h2>
{EXPERIENCE_FULL}

<h2>Key Projects</h2>
{projects}

<h2>Education</h2>
{edu}

<h2>Open Source</h2>
<div class="cvitem"><div class="cvitem-label">GitHub</div><div class="cvitem-val">{COMMON["repos"]}</div></div>
</body></html>"""


def build_cl_html(cl):
    from datetime import date
    today = date.today().strftime("%-d %B %Y")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>{CSS_CL}</style></head><body>
<div class="sender">
  <strong>Oluwatosin Ayeni</strong>
  Glasgow, Scotland, UK<br>
  07727305230 &nbsp;·&nbsp; ayenioluwatosinolawale@gmail.com<br>
  <a href="https://github.com/AyeniOluwatosinOlawale">github.com/AyeniOluwatosinOlawale</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/oluwatosinolawaleayeni/">linkedin.com/in/oluwatosinolawaleayeni</a>
</div>
<div class="date">{today}</div>
<div class="recipient"><strong>{cl["recipient"]}</strong></div>
<p>Dear Hiring Team,</p>
{cl["body"]}
<div class="closing">
  <p>Yours sincerely,</p>
  <p><strong>Oluwatosin Ayeni</strong></p>
  <div class="sig-links">
    <a href="https://github.com/AyeniOluwatosinOlawale">github.com/AyeniOluwatosinOlawale</a><br>
    <a href="https://www.linkedin.com/in/oluwatosinolawaleayeni/">linkedin.com/in/oluwatosinolawaleayeni</a>
  </div>
</div>
</body></html>"""


# ── GENERATE ALL ─────────────────────────────────────────────────────────────

print(f"Generating PDFs into {OUTPUT}/\n")

for role in ROLES:
    slug = role["slug"]
    html = build_cv_html(role)
    out = f"{OUTPUT}/cv_{slug}.pdf"
    print(f"  CV:  {out}")
    HTML(string=html).write_pdf(out, stylesheets=[CSS(string="")])

for cl in COVER_LETTERS:
    slug = cl["slug"]
    html = build_cl_html(cl)
    out = f"{OUTPUT}/cover_{slug}.pdf"
    print(f"  CL:  {out}")
    HTML(string=html).write_pdf(out, stylesheets=[CSS(string="")])

print(f"\nDone. Files saved to {OUTPUT}/")
print("\n".join(sorted(os.listdir(OUTPUT))))
