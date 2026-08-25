# Project 3 Green Audit: EU Tender Autonomous Agent

This repository contains only the mandatory Green Software and Sustainable AI lab materials for the EU Tender Autonomous Agent developed for i@work.

The assessment uses the Green Software Foundation principles and Software Carbon Intensity structure. It distinguishes confirmed project architecture from estimated token, call, cost, energy, carbon-intensity, and embodied-emissions values.

## Submission file map

| Path | Purpose |
|---|---|
| `docs/EU_Tender_Agent_Green_Software_Assessment.md` | Complete lab solution: compute brief, compute map, SCI structure, hotspot analysis, lever recommendations, accountability test, and 250-350 word client memo |
| `docs/EU_Tender_Agent_Green_Improvement_Plan.md` | Implementation roadmap for model routing, caching, checkpointing, prompt efficiency, telemetry, validation, and carbon-aware batch execution |
| `pdf/EU_Tender_Agent_Green_Software_Assessment.pdf` | Submission-ready PDF of the assessment |
| `pdf/EU_Tender_Agent_Green_Improvement_Plan.pdf` | Submission-ready PDF of the improvement plan |
| `workflows/n8n/EU_Tender_Agent_Green_Metrics_Instrumentation.json` | Importable inactive n8n template for capturing green-software efficiency metrics |
| `workflows/Green_Audit_Evidence_Capture_Workflow.md` | Workflow purpose, payload, integration points, and safe activation instructions |
| `workflows/green_metrics_payload.schema.json` | JSON Schema for the metrics payload |
| `evidence/Assumptions_and_Measurement_Gaps.md` | Accountability register separating evidence, estimates, unknowns, and required instrumentation |
| `references/Authoritative_Sources.md` | Primary and authoritative references used by the assessment |
| `scripts/render_markdown_to_pdf.py` | Reproducible PDF renderer for the two Markdown reports |

## Recommended submission

Submit the URL of this dedicated GitHub repository in the course portal. Do not mix the lab with the main Project 3 repository or unrelated personal files.

Suggested repository name:

`project-3-green-audit-eu-tender-agent`

## Evidence status

The following are confirmed project characteristics:

- n8n is the workflow control plane.
- FastAPI and LangGraph form the external agent boundary.
- Stage 3 applies ReAct-style tool acquisition.
- Pinecone supports retrieval-augmented generation.
- External evidence sources include tender documents, CORDIS, and live web or news research.
- Results are prepared for report and publication services.
- The development runtime was locally hosted and exposed during testing through a tunnel.

The following remain estimates or gaps until telemetry or provider disclosures are available:

- LLM calls and tokens per completed assessment.
- Energy consumed per LLM request.
- Model-provider and vector-provider execution regions.
- Grid carbon intensity at execution time.
- Hardware lifecycle and embodied-emissions allocation.
- Cache-hit rate and duplicated-compute rate.

## n8n workflow safety

The included workflow is an inactive instrumentation template. It does not modify the main Stage 1-9 workflow and does not claim durable storage. Import it, inspect the nodes, connect its output to an approved data store, test it with the manual sample, and activate it only after confirming that no sensitive tender text or credentials are included in the metrics payload.

## Key references

- [Software Carbon Intensity Specification](https://sci.greensoftware.foundation/)
- [Green Software Foundation learning materials](https://learn.greensoftware.foundation/introduction/)
- [Green Software Patterns for AI/ML engineers](https://patterns.greensoftware.foundation/personas/ai-ml-engineer)
- [Anthropic pricing](https://docs.anthropic.com/en/docs/about-claude/pricing)
- [Electricity Maps API](https://app.electricitymaps.com/api/docs/reference)
- [WattTime marginal emissions signal](https://watttime.org/data-science/data-signals/marginal-co2/)

