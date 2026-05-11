
from flask import Flask, request, jsonify
from flask_cors import CORS
from scanner.headers import check_headers

app = Flask(__name__)
CORS(app)

@app.route('/scan', methods=['POST'])
def scan():
    url = request.json.get("url")

    vulnerabilities = []

    header_issues = check_headers(url)
    vulnerabilities.extend(header_issues)

    # Risk level logic
    if len(vulnerabilities) == 0:
        risk = "Low"
    elif len(vulnerabilities) < 3:
        risk = "Medium"
    else:
        risk = "High"

    return jsonify({
        "url": url,
        "vulnerabilities": vulnerabilities or ["No major issues found"],
        "risk": risk
    })

if __name__ == '__main__':
    app.run(debug=True)