# NexusXAI Evaluation Framework

A modular, extensible, production-ready XAI (Explainable AI) evaluation framework for benchmarking LLM explanations across 15 properties.

## Features

- **Model-Agnostic**: Support any LLM via abstract interface
- **Judge-Agnostic**: Pluggable LLM-as-a-judge system
- **Backend-Independent**: API-first design, no hardcoded dependencies
- **Configuration-Driven**: YAML-based configuration
- **Reproducible**: Version tracking, deterministic execution
- **Extensible**: Easy to add new models, judges, and properties

## Quick Start

```bash
# Install dependencies
pip install -e .

# Run evaluation
nexus-xai --config config/default_config.yaml

# Generate report
nexus-xai report --run-id <run_id>
```

## Architecture

```
nexus_xai/
├── config/          # Configuration files
├── src/nexus_xai/  # Core
│   ├── framework interfaces/ # Abstract base classes
│   ├── models/     # Model adapters
│   ├── judges/    # Judge implementations
│   ├── pipeline/  # Evaluation pipeline
│   ├── storage/   # Data persistence
│   └── reporting # Visualization & reports
└── tests/         # Test suite
```

## Configuration

See `config/default_config.yaml` for all available options.

## License

MIT
