# EU Tender Agent Green Improvement Plan

**Project:** EU Tender Autonomous Agent  
**Organisation:** i@work  
**Prepared by:** Dr.-Ing. Walid Barakat  
**Plan type:** Green software implementation roadmap  
**Date:** 25 August 2026

## 1. Purpose

This plan converts the Green Software Assessment into an implementable engineering programme. It focuses on reducing unnecessary computation per completed tender assessment while preserving evidence quality, autonomy, auditability, and the human bid/no-bid authority.

The plan does not assume that financial cost equals carbon emissions. Calls, tokens, retries, cache hits, latency, and cost are operational proxies until provider energy, region, grid-intensity, and hardware-lifecycle data become available.

## 2. Target outcome

The target functional unit is:

> One successfully completed and quality-validated EU energy tender assessment package, including evidence retrieval, analysis, bid/no-bid recommendation, report generation, and verified publication results.

All efficiency indicators are normalised per completed functional unit rather than per attempted workflow run.

## 3. Improvement principles

1. **Measure before claiming:** Establish stage-level telemetry before publishing reduction percentages.
2. **Avoid work before optimising work:** Prevent duplicate downloads, embeddings, LLM calls, and complete reruns.
3. **Use the minimum sufficient intelligence:** Apply deterministic logic or a smaller model when it meets the quality threshold.
4. **Preserve evidence quality:** Token reduction must not remove decisive tender conditions or source provenance.
5. **Separate environmental indicators from certified accounting:** Engineering proxies support optimisation but do not create a verified SCI value.
6. **Keep the human at the helm:** The system prepares and explains the recommendation; the domain authority approves the decision.

## 4. Priority matrix

| Priority | Improvement | Expected benefit | Effort | Dependency | Primary indicator |
|---:|---|---|---|---|---|
| P0 | Stage-level measurement | Creates defensible baseline | 1-2 days | Provider usage metadata | Tokens and calls per completed R |
| P0 | Stage checkpointing and idempotency | Prevents complete reruns | 2-4 days | Durable run-state store | Duplicate-stage rate |
| P1 | Content-addressed evidence and embedding cache | Avoids repeated document work | 2-3 days | Hash and version strategy | Cache-hit rate |
| P1 | Deterministic pre-filter and model routing | Reduces high-tier model use | 2-3 days | Labelled evaluation set | Large-model escalation rate |
| P1 | Prompt and RAG-context reduction | Reduces input tokens | 1-2 days | Prompt inventory | Input tokens per R |
| P2 | ReAct and repair budgets | Limits unsuccessful compute | 1 day | Failure taxonomy | Tool calls and retries per R |
| P2 | Evaluation right-sizing | Reduces repeated test calls | 1 day | Quality thresholds | Calls per evaluation decision |
| P3 | Carbon-aware batch scheduling | Reduces grid intensity I | 2-5 days | Region control and grid API | Estimated gCO2eq after data access |

## 5. Workstream A: Measurement baseline

### Objective

Capture enough data to compare workflow versions without recording confidential tender text or credentials.

### Required metrics

For every stage execution, record:

- `run_id`
- `tender_id`
- stage number and role
- provider and exact model ID
- input, cached-input, output, and reasoning tokens when available
- LLM call count
- tool-call count by tool
- retry and repair count
- cache hits and misses
- retrieved chunks and unique source count
- duration
- estimated cost
- completion status
- region when disclosed
- prompt version, model version, and content hash
- whether the functional unit completed successfully

### Implementation steps

1. Add a metrics sub-workflow that accepts one compact JSON record per stage.
2. Invoke the sub-workflow after every LLM, embedding, retrieval, and publication stage.
3. Create one terminal record only after the report and required publication receipts are validated.
4. Calculate metrics per completed R, not per attempted run.
5. Exclude prompt bodies, credentials, personal data, and tender documents from the metrics record.
6. Retain a provider-price table with effective dates instead of hard-coding one permanent price.

### Acceptance criteria

- At least 95% of successful stage executions have a metrics record.
- Every terminal success has exactly one completed-R record.
- Failed and retried stages remain visible rather than being overwritten.
- The metrics dataset contains no credentials or document text.

## 6. Workstream B: Checkpointing and idempotency

### Objective

Prevent a downstream publication or notification failure from repeating completed research and analysis.

### State design

Create a stable stage key:

`tender_id + source_revision + stage + prompt_version + model_version + evidence_hash`

Store:

- stage status
- input hash
- output hash
- validation result
- completion timestamp
- retry count
- downstream receipt IDs

### Implementation steps

1. Persist each validated stage output before triggering the next stage.
2. Before execution, check whether a valid result exists for the same stage key.
3. Reuse the result only if input, evidence, prompt, model, and validation versions match.
4. Give publication nodes deterministic idempotency keys.
5. Separate analytical completion from publication completion.
6. Rejoin all required publication branches before declaring Stage 9 complete.
7. Resume from the earliest failed or invalidated stage.

### Acceptance criteria

- A Slack or Drive failure does not repeat LLM analysis.
- Replaying the same successful input creates no duplicate business record.
- Stage 9 success proves that every mandatory publication branch produced a receipt.
- Changing source evidence or prompt version invalidates the relevant checkpoint.

## 7. Workstream C: Content-addressed caching

### Cache layers

| Layer | Cache key | Expiry or invalidation |
|---|---|---|
| Tender metadata | Tender ID plus modification date | Source modification |
| Downloaded document | Canonical URL plus content hash | Hash change |
| Extracted text | Document hash plus extractor version | Content or extractor change |
| Embedding | Chunk hash plus embedding-model version | Content or model change |
| CORDIS result | Normalised query plus result version | Moderate time-to-live |
| Live news result | Query, region, and date window | Short time-to-live |
| Stage output | Full stage key | Any dependency change |

### Safety controls

- Namespace caches by tenant or company.
- Do not reuse confidential results across clients.
- Record why a cache entry was accepted.
- Retain source timestamps and provenance.
- Never serve an expired news result as current evidence.

### Acceptance criteria

- Unchanged documents are not downloaded, extracted, or embedded twice.
- Cache hits and misses are visible by layer.
- A changed tender document invalidates dependent analytical outputs.
- A cache hit never bypasses required quality validation.

## 8. Workstream D: Model routing and deterministic logic

### Routing policy

| Task | Default method | Escalation condition |
|---|---|---|
| Date, status, threshold, and mandatory-field checks | Deterministic Python | Invalid or contradictory source data |
| Duplicate detection | Stable identifier and content hash | Ambiguous identifier collision |
| Relevance triage | Small model after deterministic filter | Low confidence or conflicting indicators |
| Structured extraction | Small model with schema | Validation failure after one repair |
| Evidence reconciliation | Capable reasoning model | Default for genuine conflict |
| Technical and financial narrative | Medium or capable model | High complexity or low confidence |
| Final bid/no-bid synthesis | Capable model | Human review always remains required |
| Publication and notification | Deterministic integrations | No LLM escalation |

### Quality gate

Build a representative labelled set containing:

- clearly relevant tenders
- clearly irrelevant tenders
- borderline cross-sector tenders
- incomplete records
- conflicting evidence
- multilingual or poorly structured notices

Measure precision, recall, false-negative rate, extraction accuracy, citation completeness, decision agreement, and human override rate.

### Initial target ranges

These are pilot targets, not achieved results:

- Route at least 60% of triage and extraction calls away from the strongest model.
- Maintain relevance recall at or above the approved baseline.
- Introduce zero statistically significant deterioration in mandatory-field extraction.
- Escalate all low-confidence and conflicting-evidence cases.

### Acceptance criteria

- Model selection and reason are recorded for every call.
- No tender is rejected solely because a small model is uncertain.
- Quality results are compared on the same labelled dataset.
- Human reviewers approve the routing thresholds.

## 9. Workstream E: Prompt and RAG efficiency

### Prompt actions

1. Inventory every system prompt and its token count.
2. Remove repeated project background already represented in structured state.
3. Replace prose rules with compact, testable instructions.
4. Store schemas once and version them.
5. Pass only the fields needed by the current stage.
6. Limit conversation history to relevant state transitions.

### Retrieval actions

1. Deduplicate retrieved chunks by document and semantic similarity.
2. Apply a maximum context budget per stage.
3. Use metadata filtering before vector similarity.
4. Return source IDs, section names, timestamps, and scores.
5. Prefer a smaller set of decisive passages over a large unfiltered context.
6. Track how many retrieved chunks are cited in the final reasoning.

### Pilot target

An initial target is a 10-20% reduction in average input tokens per completed R without reducing evidence coverage. The actual target should be reset after the baseline is measured.

### Acceptance criteria

- Average input tokens decline on the same evaluation set.
- Required tender conditions remain present in the grounded evidence.
- Citation completeness does not deteriorate.
- Unsupported claims do not increase.

## 10. Workstream F: ReAct, retry, and repair budgets

### Controls

- Maximum ReAct tool cycles per tender.
- Maximum repeated call to the same tool and argument set.
- One bounded schema-repair attempt before deterministic fallback or human review.
- Exponential backoff only for transient failures.
- No retry for invalid credentials or insufficient provider credit.
- Circuit breaker for unavailable external services.
- Saved observations so a retry does not repeat successful tool calls.

### Acceptance criteria

- Every retry has a classified reason.
- Non-transient failures stop immediately and alert the operator.
- ReAct termination is explicit and recorded.
- Successful observations survive a later-stage retry.

## 11. Workstream G: Carbon-aware batch execution

### Suitable workloads

- Scheduled document embedding
- Evaluation suites
- Portfolio-level analysis
- Report regeneration
- Non-urgent market and news refreshes

### Unsuitable or constrained workloads

- Real-time user requests with strict latency
- Processing restricted by GDPR or contractual residency
- Provider APIs that do not expose or guarantee a region
- Deadline-critical tender actions

### Implementation steps

1. Confirm the actual compute region for every controllable component.
2. Select average or marginal carbon-intensity methodology and document the choice.
3. Retrieve region and forecast signals from an authoritative data provider.
4. Define an execution window and maximum permitted delay.
5. Compare carbon intensity at actual and counterfactual execution times.
6. Retain an operational override for urgent runs.

### Acceptance criteria

- Carbon-aware claims use an identified region, timestamp, and method.
- Scheduling never violates tender deadlines, data residency, or service reliability.
- Offsets and market instruments are not counted as reductions in SCI.

## 12. One-week verification pilot

### Day 1: Baseline

- Activate metrics collection in a test environment.
- Run the representative tender set through the current configuration.
- Record tokens, calls, tools, retries, duration, cost, and outcome.

### Day 2: Checkpoint and cache

- Add content hashes and stage keys.
- Repeat an unchanged run and confirm that eligible work is reused.
- Trigger a publication-only failure and confirm analysis is not repeated.

### Day 3: Model routing

- Add deterministic pre-filters and small-model triage.
- Record escalation decisions.
- Compare relevance outcomes with the baseline.

### Day 4: Prompt and retrieval reduction

- Apply compact prompts and chunk limits.
- Repeat the same cases.
- Compare tokens and evidence coverage.

### Day 5: Failure tests

- Simulate transient API failure, invalid schema, low provider credit, retrieval failure, and publication failure.
- Confirm correct retry, stop, resume, and alert behaviour.

### Days 6-7: Review

- Compare quality and efficiency metrics.
- Review all decision disagreements with the human domain authority.
- Approve, revise, or roll back routing and context thresholds.

## 13. Pilot scorecard

| Indicator | Baseline | Pilot target | Decision rule |
|---|---|---|---|
| Input tokens per completed R | To be measured | 10-20% lower | Accept only if quality gates pass |
| Output tokens per completed R | To be measured | No unnecessary expansion | Review report completeness |
| LLM calls per completed R | To be measured | Lower through routing and reuse | Count all repairs and retries |
| Largest-model calls per R | To be measured | At least 60% fewer for bounded tasks | No increase in false negatives |
| Cache-hit rate | 0 or unknown | Measured and increasing on repeat work | Validate every accepted hit |
| Duplicate-stage rate | Unknown | Near zero for unchanged successful stages | Investigate every duplicate |
| Retry rate | Unknown | Lower and classified | Do not suppress legitimate recovery |
| Cost per completed R | To be measured | Directionally lower | Do not translate directly to carbon |
| Relevance recall | To be measured | At or above approved baseline | Block release if it falls |
| Citation completeness | To be measured | No deterioration | Human evidence review |

## 14. Responsibilities

| Role | Responsibility |
|---|---|
| Human domain authority | Approves functional unit, quality thresholds, routing policy, and bid/no-bid outcome |
| n8n control plane | Captures triggers, branches, retries, receipts, and stage metrics |
| External agent boundary | Exposes model, tool, state, retrieval, and termination telemetry |
| Data and retrieval function | Maintains document identity, embeddings, provenance, and cache rules |
| Engineering owner | Implements checkpoints, idempotency, prompt versions, and secure metrics storage |
| Sustainability reviewer | Reviews SCI boundary, assumptions, grid data, and public claims |

## 15. Risks and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| Small model misses a relevant tender | Lost opportunity | Conservative thresholds, escalation, labelled recall test |
| Cache serves stale evidence | Incorrect recommendation | Source revision, short expiry for live data, provenance validation |
| Prompt compression removes material conditions | Weak or unsafe decision | Evidence-coverage tests and human review |
| Metrics contain confidential content | Privacy or contractual breach | Record counts and identifiers, not prompt or document bodies |
| Carbon-aware routing violates residency | Compliance risk | Residency is a hard constraint before optimisation |
| Cost proxy is reported as carbon | Greenwashing risk | Label proxy metrics and disclose missing provider data |
| Checkpoint reuse crosses versions | Inconsistent result | Include prompt, model, schema, and evidence versions in the key |

## 16. Completion criteria

The improvement programme is complete when:

1. Every completed assessment has a terminal metrics record.
2. LLM and tool calls can be traced to a tender, stage, and functional unit.
3. Failed publication does not repeat valid analytical work.
4. Unchanged documents are not re-embedded.
5. Model-routing quality is demonstrated on a representative labelled set.
6. Input-token reduction is measured and evidence quality is maintained.
7. Retry and ReAct limits are implemented and tested.
8. Carbon claims disclose boundaries, regions, methods, assumptions, and missing data.
9. No offset, certificate, or commercial price is presented as a direct SCI reduction.
10. The human domain authority approves the production thresholds.

## 17. Recommended implementation order

```mermaid
flowchart TD
    A[Measure baseline] --> B[Checkpoint stages]
    B --> C[Cache unchanged evidence]
    C --> D[Route models and rules]
    D --> E[Reduce prompts and retrieval]
    E --> F[Bound retries and ReAct]
    F --> G[Evaluate quality and efficiency]
    G --> H[Consider carbon-aware scheduling]
```

Measurement comes first because later reduction claims require a baseline. Checkpointing and caching follow because avoiding duplicate work is safer than changing reasoning quality. Model routing and prompt reduction then improve the remaining workload. Carbon-aware scheduling is last because it depends on verified regional control and grid data.

## References

1. [Software Carbon Intensity Specification](https://sci.greensoftware.foundation/)
2. [Green Software Foundation introduction](https://learn.greensoftware.foundation/introduction/)
3. [Green Software Foundation carbon awareness](https://learn.greensoftware.foundation/carbon-awareness/)
4. [Green Software Patterns for AI/ML engineers](https://patterns.greensoftware.foundation/personas/ai-ml-engineer)
5. [Anthropic pricing](https://docs.anthropic.com/en/docs/about-claude/pricing)
6. [Electricity Maps methodology](https://www.electricitymaps.com/data/methodology)
7. [WattTime marginal emissions](https://watttime.org/data-science/data-signals/marginal-co2/)
8. [IEA: Energy and AI](https://www.iea.org/reports/energy-and-ai)

