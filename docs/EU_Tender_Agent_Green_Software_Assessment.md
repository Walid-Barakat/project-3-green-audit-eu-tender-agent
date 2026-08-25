# EU Tender Agent Green Software Assessment

**Project:** EU Tender Autonomous Agent  
**Organisation:** i@work  
**Prepared by:** Dr.-Ing. Walid Barakat  
**Assessment type:** Project 3 Green Audit Lab  
**Status:** Submission-ready engineering assessment  
**Date:** 25 August 2026

## Executive conclusion

The current environmental footprint is a **moderate engineering concern**. The system creates valuable tender intelligence, but one completed assessment can require several LLM calls, tool invocations, retrieval operations, and publication steps. The most important avoidable demand is likely to come from repeated LLM inference, long evidence contexts, uncontrolled ReAct or repair cycles, and complete reruns after a downstream failure.

The project does not expose enough provider data to calculate a verified carbon footprint in grams of CO2 equivalent. This assessment therefore uses calls, tokens, retries, cache status, latency, and cost as operational-efficiency indicators. These indicators support directional comparison but are not presented as measured carbon emissions.

## 1. System compute brief

### 1.1 What the system does

The EU Tender Autonomous Agent identifies EU energy-related opportunities and converts a selected tender into a structured bid/no-bid assessment. The architecture is hybrid:

- n8n controls scheduling, webhook intake, API requests, branching, loops, validation, retries, notifications, and persistence.
- FastAPI exposes the external agent service.
- LangGraph manages state and transitions across the analytical process.
- The ReAct acquisition stage selects tools and interprets observations.
- MCP tools expose tender documents, CORDIS cross-references, and live web or news research.
- Pinecone provides retrieval-augmented grounding.
- Publication nodes prepare a PDF, update business records, store the report, and send a notification.

### 1.2 Operations for one completed tender assessment

1. The workflow starts from the schedule or webhook.
2. The EU opportunity source is queried for open or forthcoming energy records.
3. Results are parsed, normalised, validated, and checked for duplicates.
4. A triage stage assigns relevance and confidence.
5. A ReAct stage identifies missing evidence and selects document, CORDIS, or live-research tools.
6. Retrieved documents are extracted, segmented, embedded when necessary, and queried through Pinecone.
7. Analytical stages evaluate technical fit, financial viability, risk, compliance, and strategic relevance.
8. The decision stage produces a bid/no-bid recommendation.
9. The reporting stage prepares a structured report and PDF.
10. Publication operations update external records, store the report, and send a completion notification.
11. Validation branches confirm required outputs or route failures for repair and alerting.

### 1.3 Estimated LLM call volume

Runtime evidence does not currently provide a complete per-stage call ledger. The following values are explicit estimates derived from the nine-stage architecture.

| LLM activity | Estimated calls per completed assessment | Evidence status |
|---|---:|---|
| Relevance triage | 1 | Architectural estimate |
| ReAct acquisition | 2-5 | Architectural estimate; depends on missing evidence and stop conditions |
| Technical, financial, risk, compliance, and decision analysis | 4-6 | Architectural estimate |
| Final synthesis or report preparation | 1 | Architectural estimate |
| **Estimated total** | **8-12** | Must be replaced by API telemetry |

Failed calls, schema repairs, and complete reruns can increase this total.

### 1.4 Estimated token profile

| Call category | Estimated input tokens | Estimated output tokens | Basis |
|---|---:|---:|---|
| Relevance triage | 1,500-3,000 | 200-500 | System instructions, tender record, structured schema |
| ReAct acquisition turn | 3,000-7,000 | 400-900 | Tender context, tool observations, reasoning state |
| Analytical scoring stage | 3,000-6,000 | 500-1,200 | Evidence chunks, criteria, scoring schema |
| Final decision and report | 5,000-10,000 | 1,500-3,000 | Consolidated evidence and stage outputs |
| **Working average per call** | **About 4,500** | **About 900** | Planning estimate only |

At 8-12 calls, the working estimate is 36,000-54,000 input tokens and 7,200-10,800 output tokens per completed assessment. These values exclude failed calls and duplicate executions.

### 1.5 Model tier

Project configuration and execution history identify Claude Sonnet as the principal analysis tier. The exact production model identifier is not established in the green-audit evidence. A smaller-model route is not treated as implemented functionality.

Model pricing changes over time. Any cost calculation must record the provider, exact model ID, price date, input rate, output rate, cache rate, and any regional premium. Current rates are available from the [official Anthropic pricing page](https://docs.anthropic.com/en/docs/about-claude/pricing).

### 1.6 Embedding and retrieval

Pinecone RAG supplies policy, tender, and supporting-document context.

- Embedding frequency: once per new or changed document in an efficient implementation.
- Current repeated-embedding rate: not measured.
- Estimated vector searches: 3-6 per completed assessment.
- Estimated retrieved chunks: 3-8 per search.
- Record-level retrieval provenance: should be strengthened through chunk IDs, source URLs, timestamps, and content hashes.

### 1.7 Batch processing, training, and fine-tuning

The scheduled workflow performs batch search and triage across multiple opportunity records. The project does not train or fine-tune a foundation model. Embedding generation and RAG indexing are inference and data-processing activities, not model training.

### 1.8 Hosting and region

| Component | Hosting evidence | Region evidence |
|---|---|---|
| n8n | Self-hosted development environment | Physical location not independently verified by the lab package |
| FastAPI and LangGraph | Local service, tested at `127.0.0.1:8000` | Local device location is not a cloud-region claim |
| External access | Tunnel used during testing | Tunnel edge location is not evidence of model execution region |
| LLM API | Third-party provider | Unknown |
| Pinecone | Managed vector service | Configuration region not confirmed in this package |
| Scheduler | Europe/Berlin timezone | A timezone is not an infrastructure region |

No grid carbon-intensity value is assigned until the actual execution region and timestamp are available.

### 1.9 Caching and reuse

No verified application-level semantic or exact-match response cache is demonstrated. Pinecone, Notion, and report storage provide persistence, but persistence does not prove that unchanged work is skipped. A valid cache must use input identity, content version, prompt version, model version, and expiry rules to prevent inappropriate reuse.

## 2. Phase 1: System compute map

| Component | Triggered by | Estimated frequency per completed assessment | What it does |
|---|---|---:|---|
| EU tender search API | Schedule or webhook | One per batch, amortised across tenders | Retrieves opportunity records |
| LLM relevance triage | Validated tender record | 1 | Produces relevance and confidence |
| ReAct LLM calls | Missing-evidence analysis | 2-5 | Selects tools and interprets observations |
| MCP and external tools | ReAct action | 3-8 | Retrieves documents, CORDIS data, and live research |
| Analytical LLM calls | Completed evidence package | 4-6 | Performs technical, financial, risk, compliance, and decision analysis |
| Report LLM call | Valid assessment | About 1 | Produces the consolidated narrative and structured report |
| Embedding | New or modified document | Once per document version | Creates vector representations |
| Pinecone retrieval | Analytical request | 3-6 | Retrieves relevant evidence chunks |
| Storage read and write | State and publication events | Several | Reads state and stores outputs |
| PDF generation | Valid report | 1 | Produces the human-readable report |
| Business record update | Publication branch | One find and one create or update | Persists the assessment record |
| Drive upload | Publication branch | 1 | Stores the final PDF |
| Slack notification | Publication branch | 1 | Sends completion or error status |
| Local orchestration | Entire run | Continuous during execution | Runs validation, routing, and state transitions |

## 3. Phase 2: Functional unit and SCI structure

### 3.1 Functional unit R

> One R for this system is one successfully completed and quality-validated EU energy tender assessment package, including evidence retrieval, technical and financial analysis, risk and compliance assessment, bid/no-bid recommendation, report generation, and verified publication results.

This functional unit reflects business value. An individual model call or tool request is an internal activity, not the final useful outcome.

### 3.2 Operational emissions O

For distributed components:

`O = sum(E_i x I_i)`

where `E_i` is the energy consumed by component `i` and `I_i` is the location-specific grid carbon intensity at the time of execution.

Per-call energy and regional data are unavailable for the dominant API-based LLM component. The lab therefore uses tokens, calls, retries, latency, and cost only as compute proxies.

### 3.3 Illustrative cost proxy

The following example assumes Claude Sonnet 4.5 only to demonstrate the method. It is not a claim about the final deployed model.

- Illustrative input price: USD 3 per million tokens.
- Illustrative output price: USD 15 per million tokens.
- Estimated input volume: 36,000-54,000 tokens per R.
- Estimated output volume: 7,200-10,800 tokens per R.

The resulting illustrative LLM cost is approximately USD 0.216-0.324 per completed assessment. A wider planning range of USD 0.20-0.45 is more honest because prompt length, report length, repair calls, and retries vary.

This cost range cannot be converted directly into grams of CO2 equivalent. Price reflects commercial policy as well as infrastructure demand.

### 3.4 Grid carbon intensity

Provider execution regions are unknown. When region and timestamp data become available, the project can use [Electricity Maps](https://app.electricitymaps.com/api/docs/reference) for flow-traced grid signals or [WattTime](https://watttime.org/data-science/data-signals/marginal-co2/) for marginal-emissions signals. The chosen signal and method must be disclosed.

### 3.5 Embodied emissions M

Embodied emissions for API-based inference cannot be allocated reliably because the provider does not disclose the manufacturing footprint, expected hardware life, reservation time, utilisation, or resource share associated with one request.

The local Mac also has embodied emissions, but an allocation would require a product lifecycle value, expected service life, execution time, and resource share. These data are not currently available in the lab evidence.

### 3.6 What this assessment can and cannot say

The assessment is sufficient for comparing workflow versions, identifying hotspots, and determining whether an intervention reduces calls, tokens, retries, or infrastructure demand per completed assessment.

It cannot provide a certified carbon footprint or precise gCO2eq per assessment. A verified figure requires component-level energy, execution-region carbon intensity, hardware lifecycle data, and a consistent system boundary. The normative approach is set out in the [SCI Specification](https://sci.greensoftware.foundation/).

## 4. Phase 3: Hotspot analysis

### Hotspot 1: ReAct acquisition

- **Why it matters:** The number of reasoning and tool cycles is variable.
- **Repeated work:** The same document or external evidence may be requested again during retries or complete reruns.
- **Context concern:** Tool observations and prior state can accumulate in the prompt.
- **Model concern:** A capable model is justified for ambiguous acquisition decisions, but routine extraction does not always require the same tier.
- **Treatment:** Tool-call budget, compact state, evidence cache, termination conditions, and deterministic extraction where possible.

### Hotspot 2: Analytical and report LLM calls

- **Why it matters:** Several stages process overlapping evidence.
- **Repeated work:** Tender descriptions, eligibility criteria, and retrieved documents may be passed repeatedly.
- **Context concern:** Too many overlapping chunks recreate a long-context workload.
- **Model concern:** Bounded classification, validation, and arithmetic can use a smaller model or deterministic code.
- **Treatment:** Adaptive routing, targeted context, evidence deduplication, structured intermediate records, and stronger escalation criteria.

### Hotspot 3: Reruns after downstream failure

- **Why it matters:** Publication, validation, credential, or schema errors can occur after expensive analysis has completed.
- **Repeated work:** Without durable checkpoints, the workflow can repeat completed LLM and retrieval stages.
- **Context concern:** Complete prompts are regenerated even though only the failed publication action requires repair.
- **Model concern:** No model should be called when a deterministic publication retry is sufficient.
- **Treatment:** Idempotent publication nodes, persisted stage receipts, input hashes, and resume-from-failure logic.

## 5. Phase 4: Lever recommendations

| Lever | What would change | Pillar(s) | Direction of impact | Expected result | Trade-off |
|---|---|---|---|---|---|
| Adaptive model routing | Deterministic rules first, small model for triage and extraction, stronger model for ambiguity and synthesis | Carbon efficiency; Energy efficiency; Hardware efficiency | Reduces E and indirectly M | Fewer expensive model tokens per R | Quality evaluation and escalation logic required |
| Content-addressed caching | Cache downloads, text, embeddings, stable tool results, and eligible stage outputs | Energy efficiency; Hardware efficiency | Reduces E and indirectly M | Avoids repeated processing of unchanged evidence | Invalidation and stale-data risk |
| Stage checkpointing | Persist validated outputs and restart at the failed stage | Carbon efficiency; Energy efficiency | Reduces E | Prevents Stage 9 failures from repeating Stages 2-8 | State and idempotency design effort |
| Prompt and RAG reduction | Remove repeated instructions, cap chunks, deduplicate evidence, and pass stage-specific state | Energy efficiency | Reduces E | Lower input tokens and latency | Excessive compression could omit decisive evidence |
| ReAct and retry budgets | Limit tool cycles, repair attempts, and retries | Carbon efficiency; Energy efficiency | Reduces E | Controls unsuccessful compute | Strict budgets may stop recoverable cases |
| Token and call telemetry | Record tokens, calls, tools, retries, cache results, latency, cost, model, and stage outcome | Measurement | Enables verified reductions | Auditable baseline and before-after comparison | Small implementation and storage overhead |
| Carbon-aware batch scheduling | Shift flexible embedding and evaluation workloads to lower-carbon periods or regions | Carbon efficiency | Reduces I | Lower operational emissions for the same E | Requires region control, grid data, and flexible timing |
| Minimum sufficient evaluation | Use representative samples and defined stopping rules | Energy efficiency; Measurement | Reduces E | Avoids unnecessary evaluation calls | Small samples may miss rare failures |

The Green Software Foundation's [AI/ML engineering patterns](https://patterns.greensoftware.foundation/personas/ai-ml-engineer) support right-sized models, efficient orchestration, and reduced redundant calls.

## 6. Phase 5: Client sustainability memo

**To:** Operations and Engineering Lead, i@work  
**Subject:** Sustainability assessment of the EU Tender Autonomous Agent

The system's current footprint is a moderate concern because one completed tender assessment may require an estimated 8-12 LLM calls, and scheduled runs can multiply this workload across several qualifying tenders. The largest avoidable burden is not storage or PDF generation. It is repeated inference caused by overlapping evidence contexts, multi-step ReAct reasoning, repair attempts, and full workflow reruns after downstream failures.

Three actions should be prioritised. First, introduce model routing. Deterministic Python should handle dates, eligibility rules, duplicate detection, schema validation, and numerical calculations. A smaller model should handle relevance triage and structured extraction. Claude Sonnet should be reserved for ambiguous evidence, cross-document reasoning, and final recommendation synthesis. The resulting reduction must be measured rather than assumed.

Second, add content-addressed caching and stage checkpointing. Tender documents, extracted text, embeddings, stable tool results, and validated analytical outputs should be reused when their source content and configuration have not changed. A publication failure should resume at the failed publication stage rather than repeat the full assessment.

Third, instrument input and output tokens, model calls, tool calls, retries, cache hits, latency, and cost per completed assessment. These data will create an auditable baseline and confirm whether the first two actions improve efficiency without reducing report quality.

The system does not expose provider energy use, inference-region carbon intensity, hardware utilisation, or embodied hardware emissions. Consequently, this memo cannot provide a precise gCO2eq value. It is an engineering sustainability assessment, not certified carbon accounting or a formal SCI report. Procurement or compliance claims require provider-level data and specialist verification.

## 7. Reinforce: Accountability test

| Assumption or claim | Evidence status | Evidence needed to close the gap |
|---|---|---|
| 8-12 LLM calls per completed assessment | Estimate from stage design | Call ledger by run, tender, and stage |
| 4,500 average input tokens | Estimate | Provider usage metadata |
| 900 average output tokens | Estimate | Provider usage metadata |
| Claude Sonnet price | Exact model ID not confirmed in this package | Model ID, rate, price date, cache and regional terms |
| LLM inference dominates compute | Directional architecture assessment | Provider energy data or controlled infrastructure measurement |
| Unchanged documents are sometimes reprocessed | Plausible but not quantified | Content hash and embedding-request logs |
| Caching is material | Expected | Repeat-rate and simulated cache-hit analysis |
| Cloud execution region | Unknown | Provider and deployment configuration evidence |
| Grid carbon intensity | Unknown | Region, timestamp, and disclosed intensity method |
| Embodied emissions | Unknown | Lifecycle, utilisation, and resource-allocation data |
| Local runtime energy | Not measured | External power meter or system-level measurement |
| Smaller model preserves quality | Not tested | Labelled evaluation and human review |
| Checkpointing reduces duplicated calls | Expected | Before-after calls per successful R |

## 8. Prompt compression estimate

The project does not yet supply measured prompt-token counts. An initial audit should test whether repeated instructions, stage background, schemas, and duplicated evidence contribute 800-1,500 input tokens per analytical call.

If a 4,500-token average input can be reduced by 500 tokens, the reduction is:

`500 / 4,500 = 11.1%`

Across ten calls, this saves about 5,000 input tokens per completed assessment. This is a planning estimate until measured with the actual prompts.

## 9. Final assessment

The highest-priority changes are:

1. Instrument the baseline.
2. Stop duplicate work through checkpoints and content identity.
3. Route bounded tasks to deterministic code or a smaller model.
4. Reduce prompts and retrieved context without weakening evidence quality.
5. Add carbon-aware scheduling only where region, latency, and data-residency conditions permit it.

The most defensible near-term claim is not that the agent is carbon neutral. It is that the project can measure and reduce calls, tokens, retries, and duplicated processing per completed tender assessment.

## References

1. [Green Software Foundation: Learn Green Software](https://learn.greensoftware.foundation/introduction/)
2. [Software Carbon Intensity Specification 1.1.0](https://sci.greensoftware.foundation/)
3. [Green Software Patterns: AI/ML Engineer](https://patterns.greensoftware.foundation/personas/ai-ml-engineer)
4. [Anthropic: Claude pricing](https://docs.anthropic.com/en/docs/about-claude/pricing)
5. [Electricity Maps API reference](https://app.electricitymaps.com/api/docs/reference)
6. [WattTime: Marginal CO2 signal](https://watttime.org/data-science/data-signals/marginal-co2/)
7. [IEA: Energy and AI](https://www.iea.org/reports/energy-and-ai)
8. [Luccioni et al.: Estimating the Carbon Footprint of BLOOM](https://jmlr.org/papers/v24/23-0069.html)

