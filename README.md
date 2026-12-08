# BrainMRI Assist
AI-Powered Brain MRI Analysis and Report Explanation Assistant Using Prompt Engineering. **Educational prototype. Not a medical device, not medically validated, never a diagnosis.**

## 1-3. Introduction, problem, objectives
Medical imaging text is hard for students to read. This project shows how prompt engineering (zero-shot, few-shot, role-based, structured output) shapes LLM explanations of MRI terms, sample reports and images, with safety rules built into every prompt.

## 4-5. Features and stack
MRI image description (vision LLM), report explanation (4 styles), prompt playground with side-by-side comparison, 1-5 rating evaluation with Chart.js, DEMO_MODE. Stack: HTML/CSS/JS, Bootstrap 5, Flask, SQLite, Chart.js, Anthropic Messages API (key in `.env`).

## 6. Architecture
Browser (fetch) -> Flask routes in `app.py` -> `services/prompt_service.py` builds prompts -> `services/ai_service.py` calls the LLM (or returns demo data) -> JSON back to browser. Ratings go through `evaluation_service.py` into SQLite. Images are processed in memory and never stored.

## 7. Folder structure
`app.py, config.py, services/, templates/, static/{css,js,images}, database/, uploads/` as in the assignment.

## 8-10. Install and run (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```
Open http://127.0.0.1:5000. Keep `DEMO_MODE=true` to run with no API key. For real AI: set `DEMO_MODE=false` and `ANTHROPIC_API_KEY` in `.env` (never commit it). Change the model with `AI_MODEL`.

## 11. How to use
MRI Analysis: upload a public educational image. Report Explanation: use a sample button, choose a style. Prompt Playground: enter a term (or tap a chip), pick a technique, optionally compare, rate, save. Evaluation: view chart and table.

## 12. Prompt techniques
Zero-shot (instruction only), few-shot (two examples), role-based (instructor persona), structured output (JSON fields). Templates live in `services/prompt_service.py`; the exact prompt is shown for every response.

## 13. Testing checklist
1. Valid upload: PNG/JPG shows preview, result card appears.
2. Invalid upload: a .txt or renamed file shows an error.
3. Empty report: "Please paste an MRI report first."
4. Valid report: choose each style, copy button works.
5-8. Playground: run each of the 4 techniques, check the prompt and output.
9. Missing key: `DEMO_MODE=false` with empty key shows the setup message.
10. API failure: use a wrong key; a friendly error appears (no stack trace).
11. Scores: ratings 5,4,4,5,4 save as average 4.4.
12. Responsive: resize the browser or use DevTools device mode (menu collapses, cards stack).

## 14. Evaluation methodology
Users rate Accuracy, Clarity, Completeness, Relevance and Prompt Effectiveness (1-5). Average = mean of the five. Scores are subjective and show nothing about medical accuracy.

## 15-16. Limitations and future work
Small subjective samples; general LLMs are not validated for imaging; no authentication. Future: reference datasets verified by clinicians, multiple evaluators, export of results.

## 17. Team responsibilities
Member 1: backend/AI service. Member 2: UI/JS. Member 3: prompts, evaluation, docs.
