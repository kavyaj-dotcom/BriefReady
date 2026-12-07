from flask import Flask, render_template, request
from analyzer import analyze_request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    results = None
    project_request = ""

    if request.method == "POST":
        project_request = request.form.get("project_request", "")
        results = analyze_request(project_request)

    return render_template(
        "index.html",
        results=results,
        project_request=project_request,
    )


if __name__ == "__main__":
    app.run(debug=True)