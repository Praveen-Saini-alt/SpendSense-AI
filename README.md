# 💸 SpendSense AI: expense tracker that understands Hinglish

Type expenses the way you talk: **"kal chai 20 aur petrol 500, Netflix 199"**.
An LLM (Google Gemini) turns the note into structured data (item, amount, category), saves it in SQLite, and a Streamlit dashboard shows where the money goes.

## How it works
```
Messy text  →  LLM (Gemini, JSON output, temperature 0)  →  validation (amount > 0, category in fixed list)
            →  SQLite (kharcha.db)  →  insights in pure Python  →  Streamlit charts
Fallback: if no API key / API down → keyword rules parser, so the app always works
```

| File | Role |
|---|---|
| `parser.py` | LLM parser + rule-based baseline + model fallback on 503/429 |
| `store.py` | SQLite storage |
| `insights.py` | Monthly total, top category, small-spend alert, daily average, budget used |
| `app.py` | Streamlit UI: add expense, charts, list, delete, CSV download |
| `eval.py` | 20 hand-written Hinglish notes, rules vs LLM accuracy |
| `sample_data.py` | 2 months of fictional sample expenses |
| `SAMJHO_HINDI.md` | Simple Hindi explanation + interview Q&A |

## Results (20 test notes, exact amount + category)
| Parser | Accuracy |
|---|---|
| Keyword rules (baseline) | 16/20 |
| Gemini LLM | 18/20 |

Rules failed on words not in the list (golgappe, pani puri, cab) and on "2,500". See `eval_result.txt`.

## Run
```bash
pip install -r requirements.txt
python sample_data.py
streamlit run app.py
# AI mode: get a free key at aistudio.google.com
export GEMINI_API_KEY=your_key      # Windows: set GEMINI_API_KEY=your_key
python eval.py
```
Never commit your API key. Sample data is fictional.
