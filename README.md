# Website Crew Flow

Flow-driven website generation project built with [CrewAI](https://docs.crewai.com).

## What This Project Does

This project generates a website in three stages:

1. `GeneratorCrew` creates initial markdown website content.
2. `CorrectorCrew` refines that content.
3. `DeveloperCrew` converts approved content into final `index.html`.

The orchestration lives in `src/website_crew/flows/website_flow/website_flow.py`.

## Requirements

- Python `>=3.10,<3.14`
- [uv](https://docs.astral.sh/uv/) installed
- CrewAI dependency from `pyproject.toml` (`crewai[tools]==1.14.2`)

## Setup

From project root:

```bash
uv sync
```

Configure `.env` (example for local Ollama):

```env
MODEL=ollama/qwen3.5:9b
API_BASE=http://localhost:11434
```

## Run

### Default run

Uses the topic defined in `src/website_crew/main.py`:

```bash
crewai run
```

or

```bash
uv run run_crew
```

## Output Files

Generated artifacts are written to:

- `output/generated_website_content.md` (generator output)
- `output/corrected_website_content.md` (corrector output)
- `output/final_output.md` (final approved markdown from flow)
- `output/index.html` (final frontend output)

## Project Structure

- `src/website_crew/main.py` - run entrypoints (`run`, `run_with_trigger`)
- `src/website_crew/flows/website_flow/website_flow.py` - flow orchestration
- `src/website_crew/flows/website_flow/crews/generator_crew/` - generation crew
- `src/website_crew/flows/website_flow/crews/corrector_crew/` - correction crew
- `src/website_crew/flows/website_flow/crews/developer_crew/` - frontend crew
