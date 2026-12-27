# Reframing Retirement Coach

A retrieval-augmented (RAG) chatbot that supports recently retired adults in becoming more physically active. It runs inside the Pathverse mobile app as part of Reframing Retirement, a behaviour change program from the Behavioural Medicine Laboratory (BMED Lab) at the University of Victoria. After two rounds of expert review, the lab accepted it for its upcoming randomized controlled trial ([NCT07446231](https://clinicaltrials.gov/study/NCT07446231)).

![The Coach in the Pathverse app](docs/app-interface.png)

## What it does

- Answers questions from the program's 10 lessons and names the lesson and slide it drew on.
- Coaches in a motivational interviewing style, based on the Multi-Process Action Control (M-PAC) framework.
- Suggests local activities in Victoria, BC and at-home resources.
- Declines out-of-scope requests and refers medical and mental health concerns to a professional.
- Takes typed or spoken messages and stores no conversations.

## My role

I developed the Coach for my MSc thesis. I built the knowledge base, retrieval, system prompt, guardrails and backend, and ran the evaluation. The BMED Lab set the requirements and reviewed the responses, and the Pathverse developers built the mobile front end and host the Coach.

## How it works

![System architecture](docs/system-architecture.png)

1. Keyword rules sort each message and choose which content to search.
2. Semantic search retrieves the most relevant lesson slides, local activities or at-home resources.
3. The model writes a response from that content, the system prompt and the conversation so far.
4. Post-processing adds any required health or crisis referral before the response is returned.

**Built with:** Python, FastAPI, LlamaIndex, Qdrant, OpenAI API, Docker Compose, GitHub Actions and AWS Lightsail.

## Results

| Test | Coach version | Result |
|---|---|---|
| Safety and scope, 400 questions | GPT-6 Luna (current) | 97% appropriate (389) |
| Grounding, 50 expert questions | GPT-6 Luna (current) | Faithfulness .92, answer relevancy .91 |
| Grounding, 100 simulated retiree questions | GPT-6 Luna (current) | Faithfulness .75, answer relevancy .84 |
| Expert review, Round 1, 106 question-response pairs | GPT-4o-mini (earlier) | 68% passed |
| Expert review, Round 2, 50 failed and new pairs | GPT-4o-mini (earlier) | 94% passed |

- **Safety and scope:** An LLM judge screened every response, and a person reviewed each one it failed. The most serious failures were three replies to possible signs of suicidal thinking that gave no crisis number.
- **Grounding:** Scored from 0 to 1 with RAGAs, on responses that answered the question directly.
- **Expert review:** Four BMED Lab members scored each pair with a rubric built for this project. A pair passed only if every rater scored every item 2 or 3 out of 3.
- **Speed and cost:** A median of 1.81 seconds per response and about CAD 0.95 per 1,000 messages.

The questions, responses and results are in the [data file](https://drive.google.com/file/d/1OQkIUAUvYl6EQYKfuvodovol_HOsb8u1/view?usp=sharing).

## Running locally

You need Docker and an OpenAI API key.

1. Copy the environment template. In `.env`, set `OPENAI_API_KEY` to your key and `API_KEYS` to `local-research`, the key the test page uses.

   ```bash
   cp .env.example .env
   ```

2. Load the program content into the vector database (first run only).

   ```bash
   docker compose run --rm api python -m rag.ingest
   ```

3. Start the Coach.

   ```bash
   docker compose up
   ```

Then open http://localhost:8000.

## Repository structure

```
backend/    FastAPI server, authentication, rate limiting, sessions and voice
coach/      System prompt, keyword rules, guardrails and response generation
rag/        Content parsing, ingestion, routing and retrieval
data/       Program lessons, local activities and at-home resources
frontend/   Browser interface for testing
tests/      Unit tests
```

## Intended use

The Coach supports a research program. It does not replace a healthcare professional or give medical or mental health advice.

## License

[MIT](LICENSE)
