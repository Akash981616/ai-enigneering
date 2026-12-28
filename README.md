## Configure model credentials

If you don't already have a local `.env` file, create one from the template:

```bash
cp -n .env.example .env
```

Set `LLM_KEY` in `.env` to your Groq API key. The file is ignored by Git.
Never commit or paste your real API key into source code, chat, logs, or a
public repository.

## Test the Groq model

This sends a request to Groq:

```bash
uv run python -c 'from ai_engineering.agent import run_agent; print(run_agent("Say hello in one sentence."))'
```

The model uses `openai/gpt-oss-20b` with the `add`, `multiply`, and `divide`
tools. `uv run dev` starts an interactive agent session.

## Run

```bash
uv run dev
```

You can also use:

```bash
uv run start
uv run ai-engineering
```