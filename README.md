# AI Research Agent

A beginner-friendly research website built with Streamlit, one CrewAI agent, Google Gemini, and DuckDuckGo search.

## Files

- `app.py` — contains the Streamlit website, CrewAI agent, and DuckDuckGo search tool.
- `requirements.txt` — Python packages installed by Streamlit Cloud.
- `README.md` — these instructions.

## Deploy on Streamlit Community Cloud

1. Download and extract this project ZIP.
2. Create a repository at https://github.com/new.
3. Upload `app.py`, `requirements.txt`, and `README.md` to the repository's main (root) folder.
4. Open https://share.streamlit.io/ and sign in with GitHub.
5. Create an app, choose your repository, and set the main file to `app.py`.
6. In the deployment's advanced settings, choose Python 3.12 if the option is available.
7. Deploy the app.
8. Open the app's Settings → Secrets and add the following, replacing the example with your real key:

```toml
GEMINI_API_KEY = "paste-your-google-ai-studio-api-key-here"
```

Get a Gemini API key at https://aistudio.google.com/apikey.

**Never put your real API key in GitHub or directly in `app.py`.** Keep it in Streamlit Cloud Secrets.

## How it works

1. The user enters a research topic.
2. The CrewAI agent uses DuckDuckGo to search the web.
3. Google Gemini helps analyze the findings and write a report.
4. The report appears on the page and can be downloaded as a Markdown file.

## Notes

- DuckDuckGo search is free to use but is not guaranteed to be available at all times and may rate-limit requests.
- Gemini API usage is subject to Google's current model availability, quotas, and pricing policies.
- AI-generated information should be checked against the linked sources.
