from flask import Flask, render_template, jsonify, request
import random, time

app = Flask(__name__)

# Initial network nodes
network_nodes = {
    "Node-A": "Active",
    "Node-B": "Active",
    "Node-C": "Active",
    "Node-D": "Active",
}

logs = []

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/status')
def status():
    return jsonify(network_nodes)

@app.route('/simulate_failure', methods=['POST'])
def simulate_failure():
    node = random.choice(list(network_nodes.keys()))
    network_nodes[node] = "Failed"
    logs.append(f"{time.strftime('%H:%M:%S')} - {node} failed.")
    return jsonify({"message": f"{node} has failed!"})

@app.route('/recover', methods=['POST'])
def recover():
    failed_nodes = [n for n, s in network_nodes.items() if s == "Failed"]
    if not failed_nodes:
        return jsonify({"message": "No failed nodes to recover."})
    for node in failed_nodes:
        network_nodes[node] = "Recovered"
        logs.append(f"{time.strftime('%H:%M:%S')} - {node} recovered successfully.")
    return jsonify({"message": f"Recovered {len(failed_nodes)} nodes."})

@app.route('/logs')
def get_logs():
    return jsonify(logs[-10:])

if __name__ == '__main__':
    app.run(debug=True)
