Simulated Cloud Monitor CLI


Video Demo: https://youtu.be/i_ZCXyKKdbU


Description:

Simulated Cloud Monitor CLI is a command-line tool written in Python that monitors locally simulated cloud servers every 3 seconds (time.sleep(3)). The main goal of the project is to automate two common cloud infrastructure tasks: reducing wasted cost on idle servers and adding capacity when demand rises. When a server has a running status and its idle_ticks counter reaches 3 or more, the tool sends a stop request to save its hourly_cost. In addition, when the average cpu_usage across all currently running servers exceeds 85%, the tool automatically creates a new server instance to handle the load. Every automated action is recorded in a local SQLite database so the user can review a history of decisions and total hourly savings at any time.

Files:

cloud_simulator.py: a local server that simulates cloud servers. It runs on port 5000 with Flask and keeps each server's id, name, status, cpu_usage, hourly_cost, and idle_ticks. It gives /instances to read the list, /instances/<id>/stop to stop one server, and /instances/create to add a new running server.
database.py: a file that organizes the database and actions_log table, log_action, init_db, get_report functions. It stores the data inside sentinel_logs.db. init_db makes the table the first time the program starts, log_action saves a new row with the time, server id, action name, reason, and saved money, and get_report reads all saved rows back as a list.
cli.py: a command-line tool includes evaluate_servers, monitor, show_report, --monitor and --report, main, handles KeyboardInterrupt, ConnectionError. monitor loops every 3 seconds and passes the servers list to evaluate_servers. When --report is used, show_report prints every saved row and adds up total saved at the end. Catching KeyboardInterrupt lets Ctrl+C exit cleanly, and catching ConnectionError prints a short message if the simulator is closed.
test_cli.py: testing test_stop_idle_server and test_scale_up_high_cpu using monkeypatch. It replaces cli.requests.post and cli.log_action with fake_post and fake_log, which save every call inside a calls list. Then assert checks that the right URL and log values were saved without starting the simulator.
requirements.txt: lists the required packages: flask, requests, and pytest. Other modules like sqlite3, argparse, and time already come with Python, so they do not need to be listed here.

Usage:

Install the required packages:
pip install -r requirements.txt
Start the local simulator in the first terminal:
python cloud_simulator.py
Start monitoring in a second terminal (press Ctrl+C to stop):
python cli.py --monitor
View the logged actions and total savings:
python cli.py --report
Run the unit tests:
pytest

Design Choices:

Why didn't I use a real paid cloud servers?
To avoid the operating cost. If a loop stops or creates servers by mistake while testing, a real cloud account can charge money right away, while a local simulator is free and safe to reset.
Why did I separate the decision logic within evaluate_servers?
To facilitate testing it with pytest, without modifying sentinel_logs.db. Passing a simple list of server dictionaries into one function makes both tests fast and easy to run.
Why were 0 and 0.0 recorded for the SCALE_UP event?
Expansion is a decision that concerns the entire system and does not result in any cost savings; therefore, it is not included in the total_saved sum.
