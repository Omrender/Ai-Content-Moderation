import azure.functions as func
import datetime
import json
import logging
import os
import sys

# Add shared directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from shared.content_safety import analyze_text
from shared.openai_client import get_gpt_analysis
from shared.utils import is_flagged, severity_label

app = func.FunctionApp()


@app.route(route="moderateContent", methods=["POST"])
def moderate_content(req: func.HttpRequest) -> func.HttpResponse:
    """HTTP trigger function for content moderation."""
    logging.info("moderateContent function triggered.")

    try:
        body = req.get_json()
    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": "Invalid JSON body"}),
            status_code=400,
            mimetype="application/json",
        )

    text = body.get("text", "").strip()
    if not text:
        return func.HttpResponse(
            json.dumps({"error": "Field 'text' is required and cannot be empty"}),
            status_code=400,
            mimetype="application/json",
        )

    analyze_with_gpt = body.get("analyze_with_gpt", True)

    # Step 1: Azure Content Safety analysis
    try:
        safety_results = analyze_text(text)
    except Exception as e:
        logging.error(f"Content Safety error: {e}", exc_info=True)
        return func.HttpResponse(
            json.dumps({"error": f"Content Safety analysis failed: {str(e)}"}),
            status_code=500,
            mimetype="application/json",
        )

    # Build category results
    categories = {}
    for category_name, severity in safety_results.items():
        categories[category_name] = {
            "severity": severity,
            "label": severity_label(severity),
        }

    flagged = is_flagged(categories)

    # Step 2: GPT analysis (optional)
    gpt_analysis = None
    if analyze_with_gpt:
        try:
            gpt_analysis = get_gpt_analysis(text, safety_results)
        except Exception as e:
            logging.warning(f"GPT analysis failed: {e}", exc_info=True)
            gpt_analysis = {"error": str(e)}

    result = {
        "content_safety": categories,
        "gpt_analysis": gpt_analysis,
        "flagged": flagged,
    }

    return func.HttpResponse(
        json.dumps(result),
        status_code=200,
        mimetype="application/json",
    )