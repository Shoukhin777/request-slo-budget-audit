# Request SLO Budget Audit

Created and owned by Shoukhin.

Calculate request-based service-level error budgets and burn rates from disjoint request observation windows using exact rational arithmetic.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "target_basis_points": 9990,
  "windows": [
    {
      "start": 0,
      "end": 60,
      "total": 1000,
      "failed": 1
    },
    {
      "start": 60,
      "end": 120,
      "total": 1000,
      "failed": 0
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the modeled gate passed or files match, 1 means findings or insufficient evidence, and 2 means invalid input.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | A target success rate expressed in basis points and disjoint half-open windows containing total and failed request counts. |
| Output | Total requests and failures, exact success rate, fractional allowed and remaining error budget, burn rate and objective status. |
| Limitations | Request-weighted model; does not infer missing windows, latency objectives, retries, sampling bias, time-based availability or measurement correctness. Zero requests provide no evidence. A 100% objective has undefined burn rate but zero allowed failures. |

Use synthetic or authorized inputs. Read the source and examples before integrating. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Slo #Sre #ErrorBudget #Observability #Reliability #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
