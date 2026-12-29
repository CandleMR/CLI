from flask import Flask, jsonify
import random
servers= [
    {
        "id": 1,
        "name": "name",
        "status":"running",
        "cpu_usage":0,
        "hourly_cost": 0.5,
        "idle_ticks":0
    }
]
app = Flask(__name__)
def simulate_metrics():
    for server in servers:
        if server["status"] == "running":
            server["cpu_usage"] = random.randint(5, 95)
            if server["cpu_usage"] < 15:
                server["idle_ticks"] += 1
            else:
                server["idle_ticks"] = 0
        elif server["status"] == "stopped":
            server["idle_ticks"] = 0
            server["cpu_usage"] = 0
@app.route("/instances", methods=["GET"])
def get_instances():
    simulate_metrics()
    return jsonify(servers), 200
@app.route("/instances/<int:server_id>/stop", methods=["POST"])
def stop_instance(server_id):
    for server in servers:
        if server["id"] == server_id:
            server["status"] = "stopped"
            server["cpu_usage"] = 0
            server["idle_ticks"] = 0
            return jsonify({"message": "stopped"}), 200
    return jsonify({"error": "not found"}), 404
@app.route("/instances/create", methods=["POST"])
def create_instance():
    new_id = len(servers) + 1
    new_server={
    "id": new_id,
    "name": f"auto-server-{new_id}",
    "status": "running",
    "cpu_usage": 20,
    "hourly_cost": 0.5,
    "idle_ticks": 0}
    servers.append(new_server)
    return jsonify(new_server), 201
if __name__ == "__main__":
    app.run(debug=True)

