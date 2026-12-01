from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "ok"
    }), 200


@app.route("/renewals", methods=["POST"])
def renewals():

    data = request.get_json(silent=True) or {}

    applicant_id = data.get("applicant_id")
    renewal_year = data.get("renewal_year")

    if (
        not applicant_id
        or type(renewal_year) is not int
        or not 2025 <= renewal_year <= 2035
    ):

        return jsonify({
            "error": "Invalid applicant_id or renewal_year"
        }), 400

    return jsonify({
        "status": "accepted",
        "reference": "DEMO-001"
    }), 202


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=8080
    )
