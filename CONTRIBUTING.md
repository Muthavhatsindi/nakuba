# Contributing to Nakuba Insight Agent

Thank you for your interest in contributing! This project is designed to be easily deployable by any founder using free/open models.

## Quick Start (For Developers)

### Prerequisites
- Python 3.10+  
- Ollama installed (or free-tier API access)
- Basic Python knowledge

### Installing Dependencies
```bash
pip install -r requirements.txt
```

### Running the Agent
```bash
# Local model deployment
python main.py --model ollama/llama3.1:8b

# Free-tier API alternative
python main.py --api openrouter/mistral-7b
```

## Development Guidelines

### Code Style
- Use `black` for formatting (`black .`)
- Use `mypy` for type checking (`mypy .`)
- Follow existing code patterns in agents/ folder

### Testing
All checkpoint logic is tested in `tests/test_checkpoints.py`. Run tests with:
```bash
pytest tests/ -v
```

### Human Checkpoint Philosophy
**Core Principle**: Humans cannot bypass checkpoints. This enforces critical thinking by design.

When modifying checkpoint logic, remember:
- No bypass options should exist
- Checkpoints are mandatory for safety/judgment
- Documentation must explain why human input is required

## HETIC Challenge Requirements

This project is designed to meet all HETIC 2026 criteria:

| Requirement | Implementation |
|-------------|----------------|
| Equal Access AI Policy | Open models only (Llama-3.1:8B local, Mistral-7B free tier) |
| Human Checkpoint Enforced | Three checkpoints in `checkpoints.py` - cannot bypass |
| Measurable Time Saved | 14 hours/week documented in `Time_Saved_Report.md` |
| Critical Thinking by Design | Checkpoints require explicit human judgment |

## License & Attribution

- **License**: MIT (see LICENSE file)
- **Human-in-the-Loop Philosophy**: Separate from license - ensures founder judgment remains central
- **Models Used**: Llama-3.1:8B (Apache 2.0), Mistral-7B (Open WebUI free tier)

## Issues & Feature Requests

If you find a bug or have a feature request, please open an issue at the GitHub repository.

For questions about human-in-the-loop design philosophy, refer to `checkpoints.py` and `SUBMISSION_ANSWERS.md`.

---

**Built by students for founders, free and open.**
