from database.database import get_conn
from services.prompt_service import TEMPLATES

FIELDS = ["accuracy", "clarity", "completeness", "relevance", "effectiveness"]

def save_evaluation(data):
    technique = data.get("technique")
    if technique not in TEMPLATES:
        return None, "Unknown technique."
    text, resp = str(data.get("user_input", "")).strip(), str(data.get("response", "")).strip()
    if not text or not resp:
        return None, "Input and response are required."
    try:
        scores = [int(data.get(f)) for f in FIELDS]
    except (TypeError, ValueError):
        return None, "All ratings must be whole numbers."
    if any(s < 1 or s > 5 for s in scores):
        return None, "Ratings must be between 1 and 5."
    avg = round(sum(scores) / len(scores), 2)
    with get_conn() as c:
        c.execute("INSERT INTO evaluations (technique,user_input,response,accuracy,clarity,completeness,"
                  "relevance,effectiveness,average) VALUES (?,?,?,?,?,?,?,?,?)",
                  (technique, text[:500], resp[:6000], *scores, avg))
    return avg, None

def get_results():
    with get_conn() as c:
        rows = [dict(r) for r in c.execute("SELECT id,technique,user_input,accuracy,clarity,completeness,"
                                           "relevance,effectiveness,average,created_at FROM evaluations ORDER BY id DESC LIMIT 200")]
        summary = [dict(r) for r in c.execute("SELECT technique, COUNT(*) AS count, ROUND(AVG(average),2) AS average "
                                              "FROM evaluations GROUP BY technique")]
    return rows, summary
