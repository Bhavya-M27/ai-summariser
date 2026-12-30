# AI Text Summariser

This is my first Generative AI project. I built a small Python command-line app that summarises any text in 3 short bullet points using the Google Gemini API.

## How to Run
These steps are for Windows. You need [Python](https://www.python.org/downloads/) 3.10 or newer (tick "Add Python to PATH"), [Git](https://git-scm.com/downloads) and your own [Gemini API key](https://aistudio.google.com).

**1. Clone the repository**
```
git clone https://github.com/Bhavya-M27/ai-summariser.git
cd ai-summariser
```

**2. Create and activate a virtual environment**
```
python -m venv .venv
.venv\Scripts\Activate.ps1
```
If PowerShell blocks the script, run `Set-ExecutionPolicy -Scope Process RemoteSigned` and activate again.

On Mac or Linux, use `python3 -m venv .venv` and `source .venv/bin/activate`.

**3. Install the libraries**
```
python -m pip install -r requirements.txt
```

**4. Add your API key**

Create a file named `.env` in the project folder:
```
GEMINI_API_KEY=your_key_here
```
Never share or upload this file.

**5. Run the app**
```
python summariser.py
```
Paste your text, type `END` on a new line and press Enter.

## Common errors

| Error | What to do |
|---|---|
| `No module named 'dotenv'` | Activate `.venv` and repeat step 3 |
| `No API key found` | Check that the file is named `.env`, not `.env.txt` |
| 403 free tier not available | Try a key from a new project in AI Studio |
| 429 | You have hit a usage limit, so wait and retry |
