# AI Text Summariser

A small Python command-line app that summarises your text in 3 bullet points using the Google Gemini API.

## Setup
1. Install Python (3.10 or newer) and Git.
2. Put these files in one folder and rename `gitignore.txt` to `.gitignore`.
3. Open a terminal in that folder:

```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Mac/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

4. Create a free API key in [Google AI Studio](https://aistudio.google.com).
5. Create a file named `.env` containing:

```
GEMINI_API_KEY=paste_your_key_here
```

## Run
```bash
python summariser.py
```
Paste text, type `END` on a new line, and press Enter.

## How it works
- **API:** a way for one program to ask another for something. This app sends text over the internet to Gemini and gets a reply.
- **API key:** a secret password that identifies you. Never share it or commit it.
- **Prompt:** the instruction plus your text.
- **Response:** the model's answer (`response.text`).
- **Error handling:** `try/except` shows a message instead of crashing.

## Push to GitHub
Create an empty repository on GitHub (no README), then run:

```bash
git init
git add .
git status        # check that .env is NOT listed
git commit -m "Add AI text summariser"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-summariser.git
git push -u origin main
```

## Troubleshooting
| Problem | Fix |
|---|---|
| Error 400 or 403 | Check the key in `.env` |
| Error 404 | The model name changed; set `GEMINI_MODEL` in `.env` |
| Error 429 | Free limit reached; wait and retry |
| `ModuleNotFoundError` | Activate `.venv`, then install requirements |

Free-tier text may be used by Google to improve its products, so don't paste private or company data.
