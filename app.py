from flask import Flask, render_template, request
from agent_module import TechifyAgent

app = Flask(__name__)
agent = TechifyAgent()
techify_url = "https://techifysolutions.com/"
agent.load_data(techify_url)

@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""
    if request.method == "POST":
        question = request.form["question"]
        answer = agent.ask(question)
    return render_template("index.html", answer=answer)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)