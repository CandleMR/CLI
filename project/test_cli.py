import cli
def test_stop_idle_server(monkeypatch):
    calls = []
    def fake_post(url):
        calls.append(url)
    def fake_log(instance_id, action_taken, reason, cost_saved):
        calls.append((instance_id, action_taken, reason, cost_saved))
    monkeypatch.setattr(cli.requests, "post", fake_post)
    monkeypatch.setattr(cli, "log_action", fake_log)
    servers= [
        {
            "id": 1,
            "name": "name",
            "status":"running",
            "cpu_usage":10,
            "hourly_cost": 0.5,
            "idle_ticks":3
            }
            ]
    cli.evaluate_servers(servers)
    assert "http://localhost:5000/instances/1/stop" in calls
    assert (1, "STOP", "Idle for 3+ ticks", 0.5) in calls
def test_scale_up_high_cpu(monkeypatch):
        calls = []
        def fake_post(url):
                calls.append(url)
        def fake_log(instance_id, action_taken, reason, cost_saved):
            calls.append((instance_id, action_taken, reason, cost_saved))
        monkeypatch.setattr(cli.requests, "post", fake_post)
        monkeypatch.setattr(cli, "log_action", fake_log)
        servers= [
                {
                    "id": 1,
                    "name": "name",
                    "status":"running",
                    "cpu_usage":90,
                    "hourly_cost": 0.5,
                    "idle_ticks":0
                    }
                    ]
        cli.evaluate_servers(servers)
        assert "http://localhost:5000/instances/create" in calls
        assert (0, "SCALE_UP", "High average CPU", 0.0) in calls
