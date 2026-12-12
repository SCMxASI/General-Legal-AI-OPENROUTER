from flask import Flask, request, jsonify
from flask_cors import CORS
import pdfplumber
from io import BytesIO
import re
import os
from groq import Groq

# -------------------- APP SETUP --------------------

app = Flask(__name__)
CORS(app)

# -------------------- GROQ CONFIG --------------------

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
MODEL_NAME = "qwen/qwen3.8-27b"

# -------------------- UTILS --------------------

def clean_markdown(text: str) -> str:
    if not text:
        return ""

    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)

    # Normalize bold markers
    text = re.sub(r'\*{3,}([^*]+)\*{3,}', r'**\1**', text)

    # Collapse multiple spaces and tabs inside lines
    text = re.sub(r'[ \t]+', ' ', text)

    # Strip leading/trailing spaces for each line
    lines = [line.lstrip() for line in text.split('\n')]

