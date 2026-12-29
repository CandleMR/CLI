import requests
import time
import argparse
from database import init_db, log_action, get_report


def evaluate_servers(servers):
    for server in servers:
        if server["status"] == "running" and server["idle_ticks"] >= 3:
            requests.post(f"http://localhost:5000/instances/{server['id']}/stop")
            log_action(server["id"], "STOP", "Idle for 3+ ticks", server["hourly_cost"])
            print(f"Stopped server {server['id']} (Saved ${server['hourly_cost']}/hr)" )
    running_servers = []
    total_cpu = 0
    for server in servers:
        if server["status"] == "running":
            running_servers.append(server)
            total_cpu += server["cpu_usage"]
    if len(running_servers) > 0:
        avg_cpu = total_cpu / len(running_servers)
        if avg_cpu > 85:
            requests.post("http://localhost:5000/instances/create")
            log_action(0, "SCALE_UP", "High average CPU", 0.0)
            print(f"High average CPU ({avg_cpu:.1f}%). Created a new server.")


def monitor():
    while True:
        try:
            servers = requests.get("http://localhost:5000/instances").json()
            print("Checking servers...")
            for server in servers:
                print(f"Server {server['id']} | Status: {server['status']} | CPU: {server['cpu_usage']}%")
            evaluate_servers(servers)
            time.sleep(3)
        except KeyboardInterrupt:
            print("\nMonitoring stopped.")
            break
        except requests.exceptions.ConnectionError:
            print("Error: Cloud simulator is not running.")
            break


def show_report():
    rows = get_report()
    if not rows:
        print("No actions logged yet.")
        return
    total_saved = 0
    for row in rows:
        print(f"{row[1]} Server {row[2]} {row[3]} {row[4]} Saved: ${row[5]}")
        total_saved += row[5]
    print(f"total saved: {total_saved}")


def main():
    init_db()
    parser = argparse.ArgumentParser()
    parser.add_argument("--monitor", action="store_true")
    parser.add_argument("--report", action="store_true")
    args = parser.parse_args()
    if args.monitor:
        monitor()
    elif args.report:
        show_report()
if __name__ == "__main__":
    main()
