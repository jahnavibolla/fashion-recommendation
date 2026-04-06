from flask import Flask, request, render_template
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        query = request.form["query"]
        style = request.form["style"]

        response = requests.get(
            "http://127.0.0.1:8000/recommend",
            params={"query": query, "style": style}
        )

        result = response.json()["results"]

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)