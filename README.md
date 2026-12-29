# SUITS AIA: AI Assistant Prototype for NASA SUITS

[![CI](https://github.com/hyowoo-cs/suits-aia/actions/workflows/ci.yml/badge.svg)](https://github.com/hyowoo-cs/suits-aia/actions/workflows/ci.yml)

Prototype code I wrote for the **Columbia Space Initiative NASA SUITS team (AI Assistant subteam)**. NASA SUITS challenges student teams to build augmented-reality spacesuit interfaces; this prototype explores an assistant that answers astronaut questions during an EVA using the current mission context, with short, low-cognitive-load responses.

> This repository holds my own contributions. The team's full AR application is maintained separately.

## What it does

- Sorts a question into one of 5 types: navigation, suit systems, biomedical, procedure, or general.
- Answers from the current readings. If a reading is missing, it says "no data" instead of guessing.
- Puts a warning first whenever a reading is outside its limits, whatever the question was.

```
Q: What should I do next?
A: [high] WARNING: O2 low (18%). Current task: collect rock sample. Next: seal container.
```

It is rule-based and does not use a language model. The limits are demo placeholders, not NASA values.

## Files

| File | Purpose |
|---|---|
| `src/assistant.py` | Question types, answers, and alerts |
| `src/context.py` | Readings, limits, and waypoint distance and heading |
| `src/response.py` | Color, duration, and priority for the AR overlay |
| `examples/sample_queries.py` | Demo |
| `tests/` | Unit tests |

## Run

```bash
pip install -r requirements.txt
python -m examples.sample_queries
python -m pytest -q
```

## Next steps

- Connect to live telemetry from the SUITS Telemetry Stream Server (TSS)
- Hand responses to the team's Unity / MRTK AR interface

Developed with help from AI coding tools.
