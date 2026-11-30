# SUITS AIA: AI Assistant Prototype for NASA SUITS

[![CI](https://github.com/hyowoo-cs/suits-aia/actions/workflows/ci.yml/badge.svg)](https://github.com/hyowoo-cs/suits-aia/actions/workflows/ci.yml)

Prototype code I wrote for the **Columbia Space Initiative NASA SUITS team (AI Assistant subteam)**. NASA SUITS challenges student teams to build augmented-reality spacesuit interfaces; this prototype explores an assistant that answers astronaut questions during an EVA using the current mission context, with short, low-cognitive-load responses.

> This repository holds my own contributions. The team's full AR application is maintained separately.

## What's here

| File | Purpose |
|---|---|
| `src/assistant.py` | Core assistant: takes a query plus mission context and produces a response |
| `src/context.py` | Holds the EVA / telemetry context the assistant reasons over |
| `src/response.py` | Formats responses to be brief and readable on a head-mounted display |
| `examples/sample_queries.py` | Example astronaut queries to try the assistant |

## Run

```bash
pip install -r requirements.txt
python -m examples.sample_queries
```

## Next steps

- Connect to live telemetry from the SUITS Telemetry Stream Server (TSS)
- Hand responses to the team's Unity / MRTK AR interface
