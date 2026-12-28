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
uv run --env-file .env python -c 'from ai_engineering.agent import model; print(model.invoke("Say hello in one sentence.").content)'
```

The model uses `openai/gpt-oss-20b`; `agent.py` also binds the `add`, `multiply`,
and `divide` tools to it.

## Run

```bash
uv run dev
```

You can also use:

```bash
uv run start
uv run ai-engineering
```