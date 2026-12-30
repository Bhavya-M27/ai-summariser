"""AI Text Summariser: paste text, get a short summary."""
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()  # reads the .env file in this folder
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


def read_text():
    """Read several lines until the user types END on its own line."""
    print("\nPaste your text, then type END on a new line:")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            return "\n".join(lines).strip()
        lines.append(line)


def summarise(client, text):
    """Send the prompt to the LLM and return its reply."""
    prompt = (
        "Summarise the text below in 3 short bullet points, "
        "using simple English.\n\nTEXT:\n" + text
    )
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text or "The model returned no text. Try different input."


def main():
    if not API_KEY:
        sys.exit("No API key found. Add GEMINI_API_KEY to your .env file.")
    client = genai.Client(api_key=API_KEY, http_options={"timeout": 30000})

    while True:
        try:
            text = read_text()
            if not text:
                print("You didn't enter any text.")
            else:
                print("\nSummarising...\n")
                print(summarise(client, text))
            if input("\nSummarise another? (y/n): ").strip().lower() != "y":
                break
        except errors.APIError as e:
            print(f"API error {e.code}: {e.message}")
            print("Check your key, model name or usage limit, then try again.")
        except (KeyboardInterrupt, EOFError):
            break
        except Exception as e:  # e.g. no internet connection
            print(f"Something went wrong: {e}")
    print("\nGoodbye!")


if __name__ == "__main__":
    main()
