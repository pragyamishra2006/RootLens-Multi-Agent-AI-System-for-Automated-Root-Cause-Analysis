from app.simulator import generate_telemetry, SCENARIOS
from app.engine import investigate

def test_each_scenario_identifies_injected_root_cause():
    for scenario,(service,_,_) in SCENARIOS.items():
        incident={"id":"TEST","scenario":scenario,"status":"created","verification":[],
                  **generate_telemetry(scenario)}
        result=investigate(incident)
        assert result["hypotheses"][0]["service"] == service
        assert result["evaluation"]["top1_accuracy"] is True
        assert result["remediation"]["executed"] is False
