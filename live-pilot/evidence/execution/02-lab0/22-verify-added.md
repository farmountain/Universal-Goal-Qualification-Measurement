### Verify

After sections 1–3, check the setup without making a paid API call:

- **SDKs installed:** importing the integration package for each provider you installed (for example `langchain_anthropic` or `langchain_openai`) finishes without an import error.
- **.env configured:** the `.env` file exists in the root of `langgraph-agent-lab`, `load_dotenv()` runs, and each provider key you plan to use is present and non-empty — check presence only, never print the key.
- **Model router wired:** calling `get_model` with a configured provider name returns a chat-model object, and an unsupported provider name raises the router's `ValueError`; neither check sends a request.
