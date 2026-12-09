"""STEP 1 - Samajhna (Understand): messy Hinglish text -> clean list of expenses.
Example: "kal chai 20 aur petrol 500" -> [{item: chai, amount: 20, category: Food}, {item: petrol, amount: 500, category: Travel}]

Two ways:
  1. AI way  : Gemini LLM reads the sentence and returns JSON (understands any wording).
  2. Rule way: keyword list + regex (works without internet/key, but only knows words we wrote).
"""
import datetime as dt, json, os, re, urllib.request

CATEGORIES = ["Food", "Travel", "Bills", "Shopping", "Entertainment", "Health", "Education", "Rent", "Other"]

# ---------- Rule way (baseline) ----------
KEYWORDS = {
    "Food": ["chai", "tea", "coffee", "samosa", "khana", "lunch", "dinner", "breakfast", "nashta", "zomato", "swiggy", "pizza", "doodh", "milk", "sabzi", "kirana", "biryani", "maggi"],
    "Travel": ["petrol", "diesel", "auto", "uber", "ola", "bus", "train", "metro", "rapido", "parking", "toll"],
    "Bills": ["bijli", "electricity", "recharge", "wifi", "internet", "gas", "paani", "water", "mobile bill", "emi"],
    "Shopping": ["kapde", "shirt", "jeans", "shoes", "joote", "amazon", "flipkart", "myntra", "meesho"],
    "Entertainment": ["movie", "netflix", "hotstar", "prime", "spotify", "game", "party"],
    "Health": ["dawai", "medicine", "doctor", "gym", "hospital", "test"],
    "Education": ["book", "kitab", "course", "fees", "fee", "udemy", "coaching"],
    "Rent": ["rent", "kiraya", "pg"],
}

def rule_parse(text):
    out = []
    # split on commas, "aur", "and", "+"
    for part in re.split(r",|\baur\b|\band\b|\+|\n", text, flags=re.I):
        m = re.search(r"(\d+(?:\.\d+)?)\s*(k\b)?", part, re.I)
        if not m:
            continue
        amount = float(m.group(1)) * (1000 if m.group(2) else 1)
        item = re.sub(r"(?i)\b(rs\.?|rupaye|rupees|₹|kal|aaj|ka|ki|ke|me|mein|diya|diye|liya|liye|ko)\b|₹|\d+(\.\d+)?\s*k?\b", " ", part)
        item = " ".join(item.split()) or "unknown"
        cat = next((c for c, words in KEYWORDS.items() if any(w in part.lower() for w in words)), "Other")
        out.append({"item": item, "amount": amount, "category": cat})
    return out

# ---------- AI way (Gemini) ----------
PROMPT = """You turn a person's expense note (Hindi, Hinglish or English) into JSON.
Return ONLY a JSON list. Each element: {{"item": short name, "amount": number in rupees, "category": one of {cats}}}.
"2k" means 2000. Ignore words that are not expenses. If there is no expense, return [].
Note: {text}"""

def ai_available():
    return bool(os.getenv("GEMINI_API_KEY"))

def ai_parse(text):
    body = {"contents": [{"parts": [{"text": PROMPT.format(cats=CATEGORIES, text=text)}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    raw, last = None, None
    for model in [os.getenv("GEMINI_MODEL", "gemini-flash-lite-latest"), "gemini-3.1-flash-lite", "gemini-flash-latest"]:
        try:  # free-tier models are sometimes busy (503): try the next one
            req = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
            with urllib.request.urlopen(req, timeout=40) as r:
                raw = json.loads(r.read())["candidates"][0]["content"]["parts"][0]["text"]
            break
        except Exception as e:
            last = e
    if raw is None:
        raise last
    items = json.loads(raw[raw.find("["): raw.rfind("]") + 1])
    clean = []
    for e in items:  # never trust AI output blindly: validate every field
        try:
            amt = float(e["amount"])
        except Exception:
            continue
        if amt <= 0:
            continue
        cat = next((c for c in CATEGORIES if c.lower() == str(e.get("category", "")).strip().lower()), "Other")
        clean.append({"item": str(e.get("item", "unknown"))[:40], "amount": amt, "category": cat})
    return clean

def parse(text):
    """Use AI when a key is set, else rules. If AI fails (no internet), fall back to rules."""
    if ai_available():
        try:
            return ai_parse(text), "AI"
        except Exception:
            pass
    return rule_parse(text), "Rules"
