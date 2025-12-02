from flask import Flask, jsonify, request, render_template
from services.extraction_service import ExtractionService
from dotenv import load_dotenv
import os

# Load env
load_dotenv()

app = Flask(__name__, template_folder="templates")
service = ExtractionService()

# --------------------------
# HEALTH
# --------------------------
@app.route('/health')
def health():
    return jsonify({"status": "ok"}), 200


# --------------------------
# API: Start Scan via token
# --------------------------
@app.route('/start-scan', methods=['POST'])
def start_scan():
    token = request.headers.get("Authorization", "").replace("Bearer ", "").strip()
    if not token:
        return jsonify({"error": "Missing Authorization token"}), 401

    payload = request.json or {}
    result = service.run_scan(token, payload)
    return jsonify(result), 200


# --------------------------
# Fetch Deals (user token)
# --------------------------
@app.route("/fetch-deals")
def fetch_deals():
    token = request.headers.get("Authorization", "").replace("Bearer ", "").strip()
    if not token:
        return jsonify({"error": "Missing Authorization token"}), 401

    return jsonify(service.run_scan(token, {})), 200


# --------------------------
# DEMO extract (uses .env token)
# --------------------------
@app.route("/demo-deals")
def demo_deals():
    token = os.getenv("HUBSPOT_ACCESS_TOKEN")
    if not token:
        return jsonify({"error": "HUBSPOT_ACCESS_TOKEN missing"}), 500

    return jsonify(service.run_scan(token, {})), 200


# --------------------------
# UI PAGE
# --------------------------
@app.route("/deals-ui")
def deals_ui():
    token = os.getenv("HUBSPOT_ACCESS_TOKEN")
    if not token:
        return "HUBSPOT_ACCESS_TOKEN missing in .env", 500

    # Extract deals
    result = service.run_scan(token, {})

    # get deals list (we will add this in extraction_service)
    deals = result.get("deals", [])

    return render_template("deals.html", deals=deals)


# --------------------------
# Run
# --------------------------
if __name__ == "__main__":
    port = int(os.getenv("SERVICE_PORT", 5200))
    app.run(host="0.0.0.0", port=port, debug=True)
