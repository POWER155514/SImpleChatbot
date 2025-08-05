import os
import tempfile
import google.generativeai as genai
from dotenv import load_dotenv

os.environ["TEMP"] = os.path.abspath("temp")
os.environ["TMP"] = os.path.abspath("temp")
tempfile.tempdir = os.path.abspath("temp")
os.environ["PYTHONPYCACHEPREFIX"] = os.path.abspath("cache/pycache")
os.environ["PIP_CACHE_DIR"] = os.path.abspath("cache/pip")

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

def get_ai_response(query):
    response = model.generate_content(query)
    return response.text

























