# Green Audit Evidence Capture Workflow

## Purpose

`EU_Tender_Agent_Green_Metrics_Instrumentation.json` is an inactive n8n template for recording efficiency indicators from the main Stage 1-9 workflow. It normalises one metrics payload, checks that the completed functional-unit count is valid, calculates per-R proxies, and returns a structured evidence record.

The template does not calculate carbon emissions and does not claim durable persistence. Connect the normalised record to an approved database, spreadsheet, or monitoring system after security review.

## Node flow

```mermaid
flowchart TD
    A[Webhook metrics intake] --> C[Normalise metrics]
    B[Manual test] --> B1[Generate safe sample]
    B1 --> C
    C --> D{Completed R is valid?}
    D -->|Yes| E[Build audit record]
    E --> F[Return accepted record]
    D -->|No| G[Return validation error]
```

## Expected payload

```json
{
  "run_id": "run-2026-08-25-001",
  "tender_id": "example-tender-id",
  "stage": "stage_8_decision",
  "model": "exact-provider-model-id",
  "input_tokens": 4200,
  "cached_input_tokens": 0,
  "output_tokens": 850,
  "llm_calls": 1,
  "tool_calls": 0,
  "retry_count": 0,
  "cache_hits": 0,
  "cache_misses": 1,
  "completed_assessments": 1,
  "cost_usd": 0.025,
  "duration_ms": 8200,
  "region": "unknown",
  "prompt_version": "decision-v1",
  "evidence_hash": "sha256-placeholder",
  "measured_at": "2026-08-25T12:00:00Z"
}
```

## Calculated fields

- `total_tokens`
- `effective_input_tokens`
- `cache_hit_rate`
- `tokens_per_R`
- `llm_calls_per_R`
- `tool_calls_per_R`
- `retries_per_R`
- `cost_per_R`
- `duration_ms_per_R`
- `evidence_status`
- `record_key`

## Integration points

Invoke the workflow after:

1. Stage 2 triage model call.
2. Every Stage 3 ReAct model and tool cycle.
3. Each analytical LLM stage.
4. Embedding and vector-retrieval operations.
5. Schema-repair and retry events.
6. PDF, Drive, Notion, and Slack publication receipts.
7. Final validation of one completed functional unit.

## Safe activation procedure

1. Import the JSON into n8n.
2. Keep the workflow inactive.
3. Inspect all expressions and node versions.
4. Run the manual sample.
5. Confirm that the response contains counts and identifiers but no credentials or document text.
6. Add an approved storage node after `Code - Build Audit Record`.
7. Configure retention and access controls.
8. Test the webhook in the test environment.
9. Update the main workflow to call the metrics webhook asynchronously.
10. Activate only after verifying that metrics failures cannot block the tender assessment.

## Important boundaries

- A successful metrics response is not proof of carbon reduction.
- Price is not converted into energy or CO2eq.
- `region: unknown` must remain unknown until supported by provider evidence.
- Store model identifiers and counts, not prompts, credentials, or tender bodies.
- A terminal `completed_assessments: 1` record should be emitted only after the assessment and mandatory publication receipts are validated.

