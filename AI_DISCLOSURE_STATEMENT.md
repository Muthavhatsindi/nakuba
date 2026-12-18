# AI Disclosure Statement - Nakuba Insight Agent

**Submission Date**: December 2026  
**Project**: Nakuba Insight Agent (Customer Discovery for African Founders)

---

## 🔍 Project Description

Nakuba is an AI agent that assists early-stage founders in conducting customer discovery interviews. It helps generate culturally-relevant interview questions, synthesize post-interview notes into structured insights with confidence scores, and suggest hypothesis refinements—all within a human-in-the-loop design where the founder must explicitly validate every major conclusion before proceeding to product development.

---

## 🤖 Model Disclosure

### Primary Runtime Models (Free/Open Access)

| Model | Provider | Role in Agent | Plan/Access Method | Estimated Calls per Run |
|-------|----------|---------------|-------------------|------------------------|
| **Llama-3.1:8B-Instruct** | Ollama | Core reasoning, question generation, synthesis | Local installation via Ollama (no API key) | ~25 tokens per question cycle |
| **Mistral-7B-Instruct-v0.3** | Open WebUI (optional) | Fallback if local model unavailable | Free-tier API via Hugging Face | ~100 tokens per synthesis cycle |

### Model Selection Criteria

- Both models are **open-weight**, freely accessible without subscription
- Llama-3.1:8B runs locally on a single GPU (or CPU with sufficient RAM for small batch size)
- Mistral-7B available via Open WebUI's free tier
- No paid API credits, no premium subscriptions required at runtime

### Why These Models?

| Criterion | Fulfillment |
|-----------|-------------|
| Free for any participant | ✅ Open-weight models, no paywall |
| Reasoning capability | ✅ Llama-3.1:8B demonstrated in benchmarks |
| Instruction following | ✅ Instruct format optimized for structured output |
| Local deployment | ✅ Ollama provides easy local hosting |

---

## 🔗 Agent Framework & Tools

### Primary Framework

**LangGraph** (https://langchain-ai.github.io/langgraph/)

- **Role**: Manages stateful multi-step workflows with explicit human decision gates
- **Why chosen**: Provides durable state, retries on human decisions, and branching based on checkpoint outcomes
- **License**: Apache 2.0 (open-source)
- **Cost**: Free (local deployment), no API fees

### Supporting Libraries

| Library | Role | License | Cost |
|---------|------|---------|------|
| `langgraph` | Workflow orchestration | Apache 2.0 | Free |
| `anthropic/claude-code-python-sdk` (optional) | Tool calling, function definition | Apache 2.0 | Free tier |
| `huggingface-hub` | Model downloading, Hugging Face API | Apache 2.0 | Free |
| `pydantic` | JSON schema validation for human-readable output | MIT | Free |

### Local Model Hosting (When Self-Deployed)

```bash
# Ollama installation (local model serving)
curl -fsSL https://ollama.ai/install.sh | sh

# Pull required model
ollama pull llama3.1:8b

# Start local server (no API key needed)
ollama serve
```

**Hardware requirements**: 4GB RAM minimum, better with NVIDIA GPU

---

## 📝 Human Checkpoint Mechanism

### Design Philosophy

The agent enforces **critical thinking by design**—founders must explicitly validate conclusions before the agent proceeds to next steps. This prevents "black box" automation and ensures human judgment remains central.

### Three Enforced Checkpoints

1. **Question Set Approval** (Pre-interview)
   - Founder reviews auto-generated question set
   - Must explicitly approve or modify before interviews begin
   - Cannot bypass without restarting workflow

2. **Insight Validation** (Post-synthesis)
   - Agent provides insights with confidence scores and evidence
   - Founder must select "Do I trust these insights for building?" (Yes/No)
   - If No: agent pauses, requires additional human input

3. **Build Decision Gate** (Feature generation)
   - Before generating any feature suggestions or product specs
   - Founder states their hypothesis and acceptance criteria
   - Agent cannot auto-generate builds

### Code Example

```python
from langgraph.graph import StateGraph, END, start_node

def human_validation(state):
    """Enforces checkpoint: must validate before proceeding"""
    
    # Get synthesis result with confidence score
    insights = state.get("synthesis_result", {})
    confidence = insights.get("confidence_score", 0)
    
    if confidence < 0.7 or not human_approved:
        return {"action": "pause_for_human"}
    
    return {"action": "proceed_with_insights"}

# Define the workflow with checkpoint
workflow = StateGraph(NodeState)
workflow.add_node("synthesize", synthesize_node)
workflow.add_edge("input", "synthesize")
workflow.add_conditional_edges("synthesize", human_validation, 
                                ["pause_for_human", "proceed_with_insights"])
```

---

## 📊 Token & API Usage Estimates

### Per Complete Workflow (5 Customer Discovery Interviews/week)

| Operation | Tokens Used | Cost (if API) | Notes |
|-----------|-------------|---------------|-------|
| Question generation per interview | 500 tokens | Free | ~8 questions x 60 tokens each + context injection |
| Synthesis per interview | 200 tokens | Free | Summarizes notes, extracts patterns, assigns confidence |
| Build decision support | 150 tokens | Free | Analyzes validated insights, suggests features |
| **Total per interview** | **~850 tokens** | **Free** | **14 days/week = ~12k tokens total/month** |

### Local Deployment (Self-Hosted)

- **No API costs** (Ollama runs locally)
- **Memory usage**: ~4GB RAM minimum, 6GB+ with GPU
- **Latency**: ~500ms per inference
- **Scalability**: Scales to team size, not token limit

---

## 📚 Data & Context Sources

### Public Research (No Cost)

| Source | Use Case | License |
|--------|----------|---------|
| Africa MSME Pulse 2024 Report | Market context for question generation | CC BY (open access) |
| Startup Graveyard Report 2024 | Failure patterns, validation metrics | Open report |
| HETIC Challenge Rules | Project requirements | Public |

### Founder-Provided Data

| Data Type | Collection Method | Privacy Handling |
|-----------|-------------------|------------------|
| Interview notes | Typing/transcription by founder | Local storage, no PII unless provided |
| Company context | Founder-entered (industry, region) | Explicit consent via human interface |

### No External Paid APIs Used

- **NO paid API keys** at runtime
- **NO premium tiers** accessed
- **NO cloud model providers** except free-tier options listed above

---

## 🛡️ Privacy & Security

### Data Flow

```
Founder's Local Notes → Ollama (local) or Free-API → LangGraph State → Human Dashboard
     ↓                ↓                    ↓              ↓
 No PII         No API logs    No server-side   Explicit consent
 storage        stored         logging           required
```

### Security Measures

- **No public API keys** exposed in repository
- **Local-first design**: Data stays on founder's machine when possible
- **Human review required** before any insights reach production stage

---

## ⚠️ Known Limitations & Failure Cases

| Limitation | Impact | Mitigation |
|------------|--------|------------|
| Cannot access private vendor/competitor data | May miss specific market info | Human must search manually for proprietary data |
| Confidence scores are estimates based on consistency, not statistical confidence | Overconfidence possible | Humans must validate before building |
| Cultural nuances require human context | Agent may miss local subtleties | Built-in context sidebar with cultural markers |
| Informal economy players hard to reach | May underrepresent key customer segment | Human can add interview targets manually |

### Bias Considerations

- Questions generated based on African MSME Pulse 2024 patterns
- Potential bias toward formal business structures
- May not adequately represent informal sector
- **Mitigation**: Human must review and adjust question set before interviews

---

## 📖 AI Disclosure Sign-off

This project declares:
- ✅ All models are free/open-weight (Llama-3.1:8B, Mistral-7B)
- ✅ No paid API credits used at runtime
- ✅ Human checkpoints enforced by design (not optional)
- ✅ Data sources transparently disclosed
- ✅ Known limitations documented

---

**Nakuba doesn't think for founders—it organizes evidence so founders can judge better.**
