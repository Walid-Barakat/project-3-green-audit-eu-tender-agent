# Assumptions and Measurement Gaps

This register supports the honesty test required by the Project 3 Green Audit Lab. It distinguishes observed project characteristics from estimates and unknown provider data.

| ID | Item | Classification | Current basis | Required evidence |
|---|---|---|---|---|
| A-01 | One R is one completed tender assessment package | Defined method | Business outcome selected for the lab | Client approval and consistent terminal event |
| A-02 | 8-12 LLM calls per R | Estimate | Nine-stage design and variable ReAct loop | Stage-level API call ledger |
| A-03 | 4,500 average input tokens per call | Estimate | Typical system, evidence, and schema structure | Provider token telemetry |
| A-04 | 900 average output tokens per call | Estimate | Typical structured stage outputs | Provider token telemetry |
| A-05 | LLM inference is the dominant hotspot | Directional assessment | Multiple model stages and external API inference | Provider energy data or controlled measurement |
| A-06 | Claude Sonnet is the primary tier | Project configuration evidence | Node naming and execution history | Exact production model ID and version |
| A-07 | Sonnet 4.5 prices illustrate cost | Explicit assumption | Official price page | Actual model ID, price date, region, and cache terms |
| A-08 | Pinecone is used for RAG | Project architecture evidence | Project requirements and implementation evidence | Record-level retrieval logs and source provenance |
| A-09 | 3-6 vector searches per R | Estimate | Analytical-stage structure | Vector query telemetry |
| A-10 | Unchanged evidence may be reprocessed | Unverified risk | Repeated development reruns and missing cache proof | Content-hash and cache logs |
| A-11 | Cloud execution region | Unknown | Timezone and tunnel do not establish region | Provider deployment configuration |
| A-12 | Grid carbon intensity | Unknown | Region and timestamp unavailable | Region, timestamp, and disclosed methodology |
| A-13 | API energy per call | Unknown | Provider does not expose per-request energy | Provider energy or infrastructure disclosure |
| A-14 | API embodied emissions per R | Unknown | Hardware lifecycle and allocation unavailable | Lifecycle, reservation, utilisation, and resource share |
| A-15 | Local-device energy per R | Unknown | No power measurement supplied | External meter or system-level energy measurement |
| A-16 | Smaller model preserves quality | Hypothesis | Model right-sizing principle | Labelled tender evaluation and human review |
| A-17 | Checkpointing lowers duplicate calls | Engineering expectation | Avoids restarting completed stages | Before-after duplicate-stage measurements |
| A-18 | Prompt reduction can save 10-20% | Pilot target | Unmeasured prompt redundancy | Prompt inventory and controlled comparison |
| A-19 | Cache-hit rate is material | Hypothesis | Stable tender documents and repeated testing | Repeat-rate and simulated cache analysis |
| A-20 | Stage 9 completion proves all publication branches | Not yet proven by an export alone | Fan-out requires receipt rejoin | Successful run receipts from every required branch |

## Evidence labels

- **Confirmed:** Directly supported by inspected project evidence.
- **Demonstrated:** Supported by a successful runtime execution and output.
- **Estimate:** Numeric planning value that has not been measured.
- **Hypothesis:** Expected effect that requires controlled validation.
- **Unknown:** Data unavailable from the project or external provider.

## Prohibited claims until evidence improves

Do not claim that the system:

- has a certified carbon footprint;
- emits a precise number of grams CO2eq per assessment;
- is carbon neutral;
- runs LLM inference in Germany because the scheduler uses Europe/Berlin;
- reduces carbon by the same percentage as its API cost;
- caches responses merely because it stores reports or vectors;
- completed every publication branch solely because the workflow export contains the nodes.

