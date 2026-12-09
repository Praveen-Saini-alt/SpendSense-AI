# SpendSense AI ko aise samjho (aur interview me aise samjhao)

## Ek line me
"Main normal bhasha me kharcha likhta hoon, AI use samajh ke category me daalta hai, aur app mujhe dikhata hai ki paisa kahan ja raha hai."

## 3 step (yahi poora project hai)
1. **Samajhna (parser.py)**
   "kal chai 20 aur petrol 500" ek gandha (messy) sentence hai. Computer ko saaf data chahiye.
   AI (Gemini) is sentence ko padh ke deta hai:
   `[{item: chai, amount: 20, category: Food}, {item: petrol, amount: 500, category: Travel}]`
   Isko kehte hain **unstructured text se structured data nikalna**.
2. **Yaad rakhna (store.py)**
   Ye saaf data ek chhote database (SQLite file `kharcha.db`) me save hota hai. Har row = ek kharcha.
3. **Samjhana (insights.py + app.py)**
   Database se mahine ka total, sabse bada category, roz ka average, budget kitna use hua nikalta hai, aur pie chart + bar chart dikhata hai.

## AI kyun? Rules kaafi nahi the?
Pehle maine bina AI ke "rules" banaye: ek list ki chai = Food, petrol = Travel.
Problem: "golgappe", "pani puri", "cab se airport" list me nahi the, to rules fail.
Test kiya 20 sentences par:
- Rules: **16/20** sahi
- AI (Gemini): **18/20** sahi (results `eval_result.txt` me)
AI naye words bhi samajh leta hai, rules sirf wahi jo maine likhe.

## Smart cheezein jo interview me bolni hain
- **AI pe andha bharosa nahi:** AI ka har jawab check hota hai: amount number hai? 0 se bada? category list me hai? Nahi to "Other".
- **Backup:** internet ya API band ho to app khud rules pe chal jaata hai. App kabhi band nahi hoti.
- **Free API busy ho to:** dusra model try karta hai (503/429 error handle).
- **Testing:** rules vs AI ka score naapa, guess nahi kiya.
- **Insights me AI nahi:** total aur percentage seedha Python se, kyunki math me AI galti kar sakta hai.

## Interview ke common sawaal
- **LLM kya hai?** Bahut saare text pe train hua model jo language samajhta aur likhta hai. Yahan main use text se data nikalne ke liye use kar raha hoon.
- **Prompt kya likha?** "Is note ko JSON list me badlo: item, amount, category (in categories me se). 2k matlab 2000."
- **Temperature 0 kyun?** Taaki har baar same input pe same jawab aaye.
- **Aage kya karoge?** WhatsApp bot, bill ki photo se kharcha padhna, mahine ki AI summary, multiple users ke liye login.

## Chalane ka tareeka
```
pip install -r requirements.txt
python sample_data.py        # 2 mahine ka sample (fake) data
streamlit run app.py
set GEMINI_API_KEY=apni_key   # AI mode ke liye (Windows)
```
