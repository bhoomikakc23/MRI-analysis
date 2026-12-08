import base64
import json
import requests
import config

API_URL = "https://api.anthropic.com/v1/messages"
DEMO_NOTE = "DEMONSTRATION DATA: this is a predefined sample response. No AI model analyzed your input.\n\n"
DISCLAIMER = "This is for education only. It is not a diagnosis. A qualified radiologist must interpret MRI images."

def _call(content, demo_text):
    """Run one request. Returns {ok, text, demo, error}."""
    if config.DEMO_MODE:
        return {"ok": True, "demo": True, "text": DEMO_NOTE + demo_text}
    if not config.API_KEY:
        return {"ok": False, "demo": False, "error":
                "API key missing. Copy .env.example to .env and set ANTHROPIC_API_KEY, or set DEMO_MODE=true."}
    try:
        r = requests.post(API_URL, timeout=config.TIMEOUT,
                          headers={"x-api-key": config.API_KEY, "anthropic-version": "2023-06-01",
                                   "content-type": "application/json"},
                          json={"model": config.MODEL, "max_tokens": 1500,
                                "messages": [{"role": "user", "content": content}]})
        if r.status_code != 200:
            return {"ok": False, "demo": False,
                    "error": f"The AI service returned an error (HTTP {r.status_code}). Check your API key and model name."}
        text = "".join(b.get("text", "") for b in r.json().get("content", []))
        return {"ok": True, "demo": False, "text": text}
    except requests.Timeout:
        return {"ok": False, "demo": False, "error": "The AI request timed out. Please try again."}
    except (requests.RequestException, ValueError):
        return {"ok": False, "demo": False, "error": "Could not reach the AI service. Check your connection."}

def describe_image(image_bytes, mime, prompt):
    demo = ("1. Image Description\nSample text only. No image was analyzed in demo mode.\n\n"
            "2. Visible Anatomical Structures\nBrain MRI slices can show the cerebral hemispheres, ventricles, "
            "gray and white matter, and the skull boundary.\n\n"
            "3. General Educational Explanation\nMRI uses magnetic fields and radio waves to create images; "
            "different sequences (T1, T2, FLAIR) highlight tissues differently.\n\n"
            "4. Image Quality Limitations\nCannot be assessed in demo mode.\n\n5. Medical Disclaimer\n" + DISCLAIMER)
    content = [{"type": "image", "source": {"type": "base64", "media_type": mime,
                                            "data": base64.b64encode(image_bytes).decode()}},
               {"type": "text", "text": prompt}]
    return _call(content, demo)

def explain_report(prompt):
    demo = ("1. Report Summary\nA fixed sample summary. Your pasted text was not read.\n\n"
            "2. Explanation of Medical Terms\nT2/FLAIR: MRI sequences that make fluid and some tissue changes look bright. "
            "Nonspecific: the finding has no single clear cause.\n\n"
            "3. Important Information Mentioned in the Report\nConnect to an AI model (set DEMO_MODE=false) for real explanations.\n\n"
            "4. Limitations\nDemo text cannot reflect any report.\n\n5. Medical Disclaimer\n" + DISCLAIMER)
    return _call(prompt, demo)

def generate_prompt_answer(technique, term, prompt):
    if technique == "structured":
        demo = json.dumps({"term": term, "definition": "Sample definition (demo data).",
                           "simple_explanation": "Sample plain-language explanation.",
                           "educational_example": "Sample educational example.",
                           "limitations": "Educational only; not a diagnosis."}, indent=2)
    else:
        demo = (f"Sample answer for '{term}' using the {technique.replace('_', ' ')} template.\n"
                "Definition: placeholder definition.\nExample: placeholder example.\n"
                "Educational only; not a diagnosis.")
    return _call(prompt, demo)
