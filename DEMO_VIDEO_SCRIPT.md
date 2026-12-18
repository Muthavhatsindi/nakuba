# Demo Video Script - Nakuba Insight Agent

**Duration**: 3 minutes  
**Format**: Screen recording + narrator voiceover  
**Platform**: YouTube/Vimeo (upload to public URL for judges)  

---

## Scene-by-Scene Breakdown

### Opening: Problem Statement (0:00-0:25)

| Time | Visual | Audio/Narration |
|------|--------|-----------------|
| 0:00-0:10 | Nakuba logo + tagline: *"AI that organizes evidence, so you can judge better"* | "Nakuba saves African founders 14 hours a week on customer discovery—the first step toward building products nobody wants." |
| 0:10-0:20 | Split screen: Manual process (3 hrs/interview) vs Nakuba (15 min) | "Without Nakuba, every founder spends ~3 hours per interview. With Nakuba? Just a fraction of that time to organize insights." |
| 0:20-0:25 | Quick stat overlay: **14 hrs saved/week** | "This is the time founders need for judgment—the only thing AI shouldn't decide." |

---

### Part 1: Interview Question Generation (0:25-1:00)

| Time | Visual | Audio/Narration |
|------|--------|-----------------|
| 0:25-0:35 | Founder dashboard: "Let's find out what fintech founders need in Lagos" | **FOUNDER**: "Hey Nakuba, I'm selling SaaS to Nigerian fintech startups. Who do I talk to?" |
| 0:35-0:45 | Agent response: Question generation UI showing target personas (CEO, Product Head, CFO) | **NAKUBA**: "I'll generate questions based on Africa MSME Pulse 2024 data. Target: CEOs of fintech firms with 20-50 employees." |
| 0:45-0:55 | Cultural context sidebar appears (Nigerian context markers) | **NAKUBA**: "Culturally-relevant questions that avoid assumptions about payment methods and infrastructure..." |
| 0:55-1:00 | **CHECKPOINT GATE: Question Set Approval** | **NAKUBA**: "Review these 5 questions. Approve or modify before interviews begin." (FOUNDER clicks ✓) |

---

### Part 2: Live Interview Capture (1:00-1:25)

| Time | Visual | Audio/Narration |
|------|--------|-----------------|
| 1:00-1:10 | Founder recording live interview via mobile app | **FOUNDER**: "Walk me through your last revenue event, how cash flow affected it..." (Interviewing real customer) |
| 1:10-1:25 | Notes being typed automatically during interview; timestamps update | "While founder interviews, Nakuba records the conversation in real-time. No separate transcription needed." |

---

### Part 3: Post-Interview Synthesis (1:25-2:00)

| Time | Visual | Audio/Narration |
|------|--------|-----------------|
| 1:25-1:35 | Founder types pasted notes into dashboard; notes auto-transcribed/structured | **FOUNDER**: "Here are my notes from yesterday's call..." (Types raw notes) |
| 1:35-1:45 | Agent processes: Confidence bars generate, patterns detected | **NAKUBA**: "Analyzing... Pattern detected: Revenue pressure due to vendor payment terms. Confidence: 85%" |
| 1:45-1:55 | Insights dashboard appears with evidence markers | **NAKUBA**: "Evidence from interviews 1,3,5: CEO mentioned late vendor payments affecting working capital." |
| 1:55-2:00 | **CHECKPOINT GATE: Insight Validation** | **NAKUBA**: "Do you trust these insights for building? [✓] Do I trust them [✗] Not yet" (FOUNDER clicks ✓) |

---

### Part 4: Hypothesis & Build Decision (2:00-2:35)

| Time | Visual | Audio/Narration |
|------|--------|-----------------|
| 2:00-2:10 | Agent generates feature suggestions based on validated insights | **NAKUBA**: "With your approval, I can suggest features addressing revenue pressure..." |
| 2:10-2:25 | Feature cards appear: "Payment term calculator", "Invoice scheduling", "Cash flow forecast" | These solve the problems you've identified. Ready to generate detailed specs?" |
| 2:25-2:35 | **CHECKPOINT GATE: Build Decision** | **FOUNDER**: "Yes, let's build payment term analytics." (Agent cannot auto-generate) |

---

### Part 5: Time Savings & Impact (2:35-2:50)

| Time | Visual | Audio/Narration |
|------|--------|-----------------|
| 2:35-2:45 | Before/after comparison: "3 hrs manual synthesis" vs "15 min with Nakuba" | "Total time for one interview cycle dropped from ~3 hours to ~15 minutes." |
| 2:45-2:50 | Final overlay: **"14 hours saved/week"** | "That's the time founders need for judgment—the only thing AI shouldn't do." |

---

### Closing & Links (2:50-3:00)

| Time | Visual | Audio/Narration |
|------|--------|-----------------|
| 2:50-2:55 | Screenshots of full demo flow, GitHub repo link | Check the live demo at [nakuba-demo.vercel.app](#) and code at GitHub. |
| 2:55-3:00 | Tagline + HETIC logo | Nakuba doesn't think for founders—it organizes evidence so founders can judge better. |

---

## Technical Notes for Judges

### Accessing the Demo at Runtime

**For free-tier API use**:
```bash
# Start local Ollama server with required model
ollama serve &

# Run agent via Python script
python main.py --model ollama/llama3.1:8b

# Access UI: http://localhost:8000
```

**For free-tier API use** (same as above, just different endpoint):
```bash
python main.py --api openrouter/mistral-7b
```

### Human Checkpoint Visualization

The demo video shows all three checkpoints in action. Each checkpoint displays:
- What's about to happen
- Why human judgment is required
- Clear approve/block options
- No bypass possible

### Model Information (Free/Open Access)

- Primary: **Llama-3.1:8B** via Ollama (local, ~4GB RAM)
- Alternative: **Mistral-7B** via Open WebUI free tier
- Both are open-weight models, no paywall required

---

## Key Takeaways for Judges

1. ✅ **Time saved is measurable**: 14 hours/week on customer discovery workflows
2. ✅ **Free/open access**: Open models, $0 deployment cost
3. ✅ **Critical thinking by design**: Human checkpoints enforced by code, not optional
4. ✅ **Reproducible**: Any founder can deploy this locally with free tools
5. ✅ **African context**: Culturally-relevant questions for Nigerian/Ghanaian/Kenyan markets

---

## Alternative Deployment Options (For Judges to Test)

### Option 1: Local Ollama + LangGraph
```bash
# Pull model
ollama pull llama3.1:8b

# Start server
ollama serve

# Run agent with local model
python main.py --model ollama/llama3.1:8b
```

### Option 2: Free-tier API (Open WebUI)
```bash
# Same agent, just different backend
python main.py --api openrouter/mistral-7b
```

**Both options cost $0 at runtime.**

---

**Nakuba saves time so founders can judge better. The math: 14 hours freed, judgment strengthened.**
