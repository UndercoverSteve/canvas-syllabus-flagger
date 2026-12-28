from flask import Flask, render_template, request
from docx import Document

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from modules.required_elements import required_elements

from txt_scan import check_for_headers

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])

def home():
    results = None

    if request.method == "POST":    # Form submitted
        uploaded = request.files["syllabus"] # name= in HTML
        doc = Document(uploaded.stream) # python-docx
        results = check_for_headers(doc)

    return render_template("index.html", title="Syllabus Checker", results=results)

@app.route("/about")
def about():
    return "<h1>About</h1><p>This tool checks for required sections in syllabi</p>"

@app.route("/hello/<name>")
def hello(name):
    return f"Hello {name}!"

@app.route("/sections")
def sections():
    text = ""
    for section, info in required_elements.items():
        text += f"<p>{str(section)}</p>"
    return text
    

if __name__ == "__main__":
    app.run(debug=True)