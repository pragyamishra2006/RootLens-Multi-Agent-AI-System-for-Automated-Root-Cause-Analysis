from uuid import uuid4
from pathlib import Path
from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from .simulator import SCENARIOS, generate_telemetry
from .engine import investigate

app = FastAPI(title="Autonomous SRE Agent",version="1.0.0",
 description="Multi-agent incident investigation MVP with human approval gate.")
INCIDENTS = {}
BASE = Path(__file__).parent
app.mount("/static",StaticFiles(directory=BASE/"static"),name="static")

class CreateRequest(BaseModel):
    scenario: str = "slow_database"
class ApprovalRequest(BaseModel):
    approved: bool
    note: str = ""

@app.get("/",response_class=HTMLResponse)
def home():
    return (BASE/"static"/"index.html").read_text(encoding="utf-8")
@app.get("/api/health")
def health():
    return {"status":"ok"}
@app.get("/api/scenarios")
def scenarios():
    return [{"id":k,"service":v[0],"root_cause":v[1]} for k,v in SCENARIOS.items()]
@app.post("/api/incidents")
def create(req:CreateRequest):
    if req.scenario not in SCENARIOS:
        raise HTTPException(400,detail=f"Choose one of: {', '.join(SCENARIOS)}")
    iid="INC-"+uuid4().hex[:8].upper()
    incident={"id":iid,"scenario":req.scenario,"created_at":datetime.now(timezone.utc).isoformat(),
              "status":"created","verification":[],"logs":[],"metrics":[],"traces":[]}
    incident.update(generate_telemetry(req.scenario))
    INCIDENTS[iid]=incident
    return incident
@app.get("/api/incidents")
def list_incidents():
    return list(INCIDENTS.values())
@app.get("/api/incidents/{iid}")
def get_incident(iid:str):
    if iid not in INCIDENTS: raise HTTPException(404,detail="Incident not found")
    return INCIDENTS[iid]
@app.post("/api/incidents/{iid}/investigate")
def run(iid:str):
    if iid not in INCIDENTS: raise HTTPException(404,detail="Incident not found")
    if INCIDENTS[iid]["status"]!="created": raise HTTPException(409,detail="Already investigated")
    return investigate(INCIDENTS[iid])
@app.post("/api/incidents/{iid}/approve")
def approve(iid:str,req:ApprovalRequest):
    if iid not in INCIDENTS: raise HTTPException(404,detail="Incident not found")
    item=INCIDENTS[iid]
    if "remediation" not in item: raise HTTPException(409,detail="Investigate before approval")
    item["remediation"].update({"status":"approved" if req.approved else "rejected",
        "executed":False,"review_note":req.note})
    item["status"]="approved" if req.approved else "rejected"
    return {"incident_id":iid,"status":item["status"],
            "message":"Decision recorded; no infrastructure action was executed."}
