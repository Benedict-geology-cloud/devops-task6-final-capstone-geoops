from flask import Flask, jsonify, request, render_template_string
import os, time
app = Flask(__name__)
wells = [
  {"id": 1, "name": "Well-01 Benin Basin", "depth": 2450, "gas": 12.5, "status": "drilling"},
  {"id": 2, "name": "Well-02 Niger Delta", "depth": 3100, "gas": 8.2, "status": "monitoring"}
]
HTML = "<h1>GeoOps Wellsite Dashboard</h1><p>Live Wells: 2 | Status: Healthy</p><p>Go to /api/wells for data</p>"
@app.route('/')
def home(): return render_template_string(HTML)
@app.route('/health')
def health(): return jsonify({"status": "healthy", "uptime": "99.9%"}), 200
@app.route('/api/wells', methods=['GET'])
def get_wells(): return jsonify(wells)
@app.route('/api/wells', methods=['POST'])
def add_well():
    data = request.get_json(silent=True)
    if not data or not data.get("name"): return jsonify({"error": "name required"}), 400
    new = {"id": len(wells)+1, "name": data.get("name"), "depth": data.get("depth", 0), "gas": data.get("gas", 0), "status": "drilling"}
    wells.append(new); return jsonify(new), 201
@app.route('/api/alerts')
def alerts():
    high = [w for w in wells if w["gas"] > 10]
    return jsonify({"alerts": len(high), "high_gas_wells": high})
if __name__ == '__main__': app.run(host='0.0.0.0', port=5000)
