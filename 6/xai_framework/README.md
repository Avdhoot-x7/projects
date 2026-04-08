# XAI Evaluation Framework

A modular, extensible, production-ready framework for evaluating Explainable AI (XAI) properties using an LLM-as-a-judge approach.

## Features

- **Model-Agnostic**: Works with any model (API-based, local, custom endpoints)
- **Judge-Agnostic**: Pluggable judge implementations (Gemini, OpenAI, Anthropic)
- **Config-Driven**: All settings externalized to YAML configuration
- **Tier-Based Scoring**: Weighted scoring across Basic, Adversarial, and Edge tiers
- **Comprehensive Reporting**: Quantitative metrics, qualitative diagnostics, visualizations
- **Reproducible**: Version tracking, stable result schema, deterministic settings

## Architecture

```
xai_framework/
├── conf/              # Configuration files
├── src/
│   ├── core/          # Interfaces and pipeline
│   ├── models/        # Model adapters
│   ├── judges/        # Judge implementations
│   ├── evaluation/    # Loader and scorer
│   └── visualization/# Charts and reports
├── data/
│   └── output/        # Results and logs
└── main.py           # Entry point
```

## Quick Start

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Set API key**:
```bash
export GEMINI_API_KEY="your-api-key"
```

3. **Run evaluation**:
```bash
python main.py --config conf/config.yaml
```

4. **Validate dataset only**:
```bash
python main.py --config conf/config.yaml --validate-only
```

## Configuration

Edit `conf/config.yaml` to customize:

- Model type and provider
- Judge settings
- Tier weights
- Output paths
- Runtime options

## Output

The framework generates:
- `xai_results_*.json` - Full evaluation results
- `property_*.json` - Per-property results
- `*.png` - Visualization charts
- `xai_report.html` - HTML report with all metrics

## XAI Properties Evaluated

1. Correctness (Faithfulness)
2. Completeness
3. Consistency/Stability
4. Continuity
5. Contrastivity
6. Covariate Complexity
7. Compactness
8. Compositionality
9. Confidence
10. Context
11. Coherence
12. Controllability
13. Causality
14. Agency
15. Compliance/Safety

## License

MIT
