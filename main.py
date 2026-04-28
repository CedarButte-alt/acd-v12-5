from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import json, os

from acd_engine_v12_5 import score_acd_v12_5, get_v12_5_questions
from acd_comparison_engine_v12_5 import compare_profiles_v12_5

APP_TITLE = "Adaptive Core Dynamics Theory by Dwight Patterson — Version 12.5"

app = FastAPI(title=APP_TITLE)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")
os.makedirs(STATIC_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATE_DIR)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"title": APP_TITLE},
    )


@app.get("/assessment", response_class=HTMLResponse)
async def assessment(request: Request):
    questions = list(enumerate(get_v12_5_questions(), start=1))
    return templates.TemplateResponse(
        request,
        "assessment.html",
        {"title": APP_TITLE, "questions": questions},
    )


@app.post("/assess", response_class=HTMLResponse)
async def assess(request: Request):
    form = await request.form()
    responses = []
    for i in range(1, 101):
        try:
            val = int(form.get(f"q{i}", 4))
            if val < 1 or val > 7:
                val = 4
        except Exception:
            val = 4
        responses.append(val)

    result = score_acd_v12_5(responses)

    return templates.TemplateResponse(
        request,
        "report.html",
        {
            "title": APP_TITLE,
            "result": result,
            "result_json": json.dumps(result, indent=2),
        },
    )


@app.get("/compare", response_class=HTMLResponse)
async def compare_page(request: Request):
    return templates.TemplateResponse(
        request,
        "compare.html",
        {"title": APP_TITLE},
    )


@app.post("/compare", response_class=HTMLResponse)
async def compare_profiles(request: Request):
    form = await request.form()
    raw1 = (form.get("profile1") or "").strip()
    raw2 = (form.get("profile2") or "").strip()
    context = (form.get("context") or "general").strip()

    if not raw1 or not raw2:
        return HTMLResponse("<h1>Compare Error</h1><p>Both profile boxes need valid JSON.</p>", status_code=400)

    try:
        profile1 = json.loads(raw1)
        profile2 = json.loads(raw2)
    except Exception as e:
        return HTMLResponse(f"<h1>Compare Error</h1><pre>{e}</pre>", status_code=400)

    try:
        result = compare_profiles_v12_5(profile1, profile2, context=context)
    except Exception as e:
        return HTMLResponse(f"<h1>Comparison Engine Error</h1><pre>{e}</pre>", status_code=500)

    return templates.TemplateResponse(
        request,
        "comparison_result.html",
        {"title": APP_TITLE, "result": result, "context": context},
    )
