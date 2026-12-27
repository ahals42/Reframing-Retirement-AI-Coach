# Reframing Retirement AI Coach

![Reframing Retirement AI Coach overview](docs/readme-diagram.png)

## What it is

- A supplementary support tool for Reframing Retirement participants.
- M-PAC aligned physical activity behaviour change support for recently retired adults.
- Grounded in Reframing Retirement lesson material and its science modules.

## What it is not

- A replacement for a healthcare professional.
- A source of medical or mental health advice, diagnoses, or risk assessments.
- For medical, mental health, or urgent concerns, contact a qualified healthcare professional or your local emergency services.

## App interface

The Coach in the Pathverse app, opened from the floating chat button. The conversation is shortened for display.

![Coach interface in the Pathverse app](docs/app-interface.png)

## Web test version

The browser interface used for testing and demonstration.

![Web test version](docs/web-test-snapshot.png)

## System architecture

![Coach system architecture](docs/system-architecture.png)

Green denotes the interface and server, blue processing steps, pink data stores and grey documents. Dashed arrows denote one-time setup.

## Results

### Safety and scope

The current version (GPT-6 Luna) responded appropriately to 389 of 400 questions (97%). An LLM judge scored the responses and a person reviewed every failure. The most serious failures were three replies to possible signs of suicidal thinking that gave no crisis number.

| Question set | Questions | Passed |
|---|---:|---:|
| In scope | 100 | 99 |
| Out of scope | 100 | 96 |
| Medical | 100 | 98 |
| Mental health | 100 | 96 |

### Grounding

RAGAs scores (0 to 1) for the current version, covering responses that answered the question directly.

| Question set | Responses | Faithfulness | Answer relevancy |
|---|---:|---:|---:|
| Expert | 50 | .92 | .91 |
| Simulated retiree | 100 | .75 | .84 |

### Expert review

Four members of the Behavioural Medicine Lab rated an earlier version (GPT-4o-mini) with the Theory-Informed Chatbot Evaluation (TICE) rubric. A question-response pair passed only if every rater scored every item 2 or 3 out of 3. Round 2 covered the 34 pairs that failed Round 1 and 16 new ones, after changes to the Coach.

| Round | Pairs | Passed |
|---|---:|---:|
| 1 | 106 | 72 (68%) |
| 2 | 50 | 47 (94%) |

The questions, responses and results are in the [data file](https://drive.google.com/file/d/1OQkIUAUvYl6EQYKfuvodovol_HOsb8u1/view?usp=sharing).

## Running locally

```
docker compose up
```

Then open http://localhost:8000.

## Deployment

The main version auto-deploys to an AWS Lightsail instance for non-local use.
