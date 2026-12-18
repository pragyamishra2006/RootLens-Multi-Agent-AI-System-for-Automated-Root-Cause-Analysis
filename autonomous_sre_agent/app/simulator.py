import random

SCENARIOS = {
    "cpu_spike": ("recommendation-service", "CPU saturation in recommendation-service",
                  "Scale recommendation-service replicas after checking CPU-heavy requests."),
    "memory_leak": ("catalog-service", "Memory leak in catalog-service",
                    "Capture a heap profile and roll back the suspected release after approval."),
    "slow_database": ("checkout-service", "Database connection pool exhaustion",
                      "Inspect pool limits and slow queries; validate capacity before changing limits."),
    "bad_deploy": ("payment-service", "Regression introduced by a recent payment-service deployment",
                   "Roll back the recent payment-service deployment after approval."),
}
SERVICES = ["api-gateway", "checkout-service", "payment-service", "catalog-service", "recommendation-service"]

def generate_telemetry(scenario, seed=17):
    if scenario not in SCENARIOS:
        raise ValueError("Unknown scenario")
    rng = random.Random(seed)
    target = SCENARIOS[scenario][0]
    logs, metrics, traces = [], [], []
    for service in SERVICES:
        affected = service == target
        for minute in range(10):
            cpu, mem, latency, errors = rng.randint(20,48), rng.randint(35,62), rng.randint(35,100), round(rng.uniform(0,1),2)
            if affected:
                if scenario == "cpu_spike": cpu, latency = rng.randint(88,99), rng.randint(350,700)
                elif scenario == "memory_leak": mem, latency = min(99,90+minute), rng.randint(180,350)
                elif scenario == "slow_database": latency, errors = rng.randint(500,1200), round(rng.uniform(8,22),2)
                else: latency, errors = rng.randint(300,650), round(rng.uniform(10,30),2)
            metrics.append({"service":service,"minute":minute,"cpu_pct":cpu,"memory_pct":mem,
                            "latency_ms":latency,"error_rate_pct":errors})
            messages = {
                "cpu_spike":"worker queue saturated: request processing delayed",
                "memory_leak":"memory pressure: heap usage above threshold",
                "slow_database":"database pool exhausted: waiting for available connection",
                "bad_deploy":"payment handler returned 500 after deployment",
            }
            error = affected and minute >= 5
            logs.append({"service":service,"minute":minute,"level":"ERROR" if error else "INFO",
                         "message":messages[scenario] if error else "request completed successfully"})
            traces.append({"trace_id":f"tr-{service[:3]}-{minute:02d}","service":service,
                           "span":"database.query" if scenario=="slow_database" and affected else "http.request",
                           "duration_ms":latency,"status":"ERROR" if error and scenario in ("bad_deploy","slow_database") else "OK",
                           "parent":"api-gateway"})
    return {"logs":logs,"metrics":metrics,"traces":traces}
