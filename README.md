# My AI Chatbot

AI chatbot built with Python, Streamlit and the Claude API.

## Files

| File | Purpose |
|---|---|
| app.py | The whole app |
| requirements.txt | Packages (Streamlit Cloud installs these automatically) |
| .gitignore | Keeps secret files out of GitHub |
| .streamlit/secrets.toml.example | Template for the API key |

---

## A. Run on your computer

1. Install Python 3.10+
2. In this folder: `pip install -r requirements.txt`
3. Get an API key at https://console.anthropic.com
4. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste your key
   (or skip this and paste the key in the app sidebar)
5. `streamlit run app.py`

## B. Upload to GitHub

1. Go to https://github.com and sign in, then click **New repository**.
2. Name it `ai-chatbot`, choose **Public**, click **Create repository**.
3. Click **uploading an existing file**.
4. Unzip this project, drag ALL files into the page (app.py, requirements.txt, README.md, .gitignore and the .streamlit folder).
   Do NOT upload a real secrets.toml.
5. Click **Commit changes**.

## C. Deploy on Streamlit Community Cloud (free)

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **Create app** then **Deploy a public app from GitHub**.
3. Repository: `your-username/ai-chatbot`, Branch: `main`, Main file path: `app.py`.
4. Click **Advanced settings** then **Secrets**, and paste:

   ```
   ANTHROPIC_API_KEY = "sk-ant-your-real-key"
   ```

5. Click **Deploy**. In 2 to 3 minutes you get a public link like `https://your-app.streamlit.app`.

## Important

- NEVER put your API key inside app.py or upload it to GitHub. Anyone can steal and use it.
- A public link means anyone can chat using YOUR API credits. Set a spend limit in the Anthropic Console, or make the app private in Streamlit settings.
- To update the app later: edit the file on GitHub and Streamlit redeploys automatically.
