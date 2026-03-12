from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key="API-KEY")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/improve", methods=["POST"])
def improve():
    data = request.json
    prompt = data.get("prompt")


    # DEMO MODE (No API call)
    prompt_lower = prompt.lower()

    action_words = ["explain", "describe", "introduce", "write", "tell", "give"]

    if any(word in prompt_lower for word in action_words):
        improved_prompt = f"{prompt.strip()} clearly with examples in simple language."
    else:
        improved_prompt = f"Explain {prompt.strip()} clearly with examples in simple language."
    return jsonify({"improved": improved_prompt})

if __name__ == "__main__":
    app.run(debug=True)