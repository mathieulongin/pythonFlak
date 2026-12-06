from flask import Flask, render_template, request

app = Flask(__name__)


def process_inputs(num1, num2, text1, text2):
    try:
        n1 = float(num1)
        n2 = float(num2)
    except (TypeError, ValueError):
        return None, "num1 and num2 must be numeric."

    results = {
        "num1": n1,
        "num2": n2,
        "sum": n1 + n2,
        "product": n1 * n2,
        "text1": text1,
        "text2": text2,
        "concatenated": f"{text1} {text2}".strip(),
        "uppercase": f"{text1} {text2}".strip().upper(),
    }
    return results, None


@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    error = None

    if request.method == "POST":
        results, error = process_inputs(
            request.form.get("num1"),
            request.form.get("num2"),
            request.form.get("text1", ""),
            request.form.get("text2", ""),
        )

    return render_template("index.html", results=results, error=error)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
