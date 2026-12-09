"""SpendSense AI - apne kharche normal bhasha me likho, AI samjhe, dashboard dikhaye.
Run: streamlit run app.py"""
import datetime as dt
import pandas as pd
import plotly.express as px
import streamlit as st
from insights import make_insights
from parser import ai_available, parse
from store import add, all_rows, delete

st.set_page_config(page_title="SpendSense AI", page_icon="💸", layout="wide")
st.title("💸 SpendSense AI")
st.caption("Apne kharche normal Hindi, Hinglish ya English me likho. AI unhe samjhega aur hisaab rakhega.")
st.write("Mode:", "🤖 AI (Gemini)" if ai_available() else "📏 Rules (no API key)")

# ---- 1. Likho (input) ----
with st.form("add", clear_on_submit=True):
    text = st.text_input("Kya kharcha kiya?", placeholder="e.g. chai 20, petrol 500 aur Netflix 199")
    day = st.date_input("Kab?", dt.date.today())
    go = st.form_submit_button("Add karo")
if go and text.strip():
    items, mode = parse(text)
    if items:
        add(items, text, day)
        st.success(f"{len(items)} kharche add hue ({mode}): " + ", ".join(f"{i['item']} ₹{i['amount']:.0f} → {i['category']}" for i in items))
    else:
        st.warning("Isme koi kharcha samajh nahi aaya. Amount number me likho, jaise 'chai 20'.")

df = pd.DataFrame(all_rows(), columns=["id", "spent_on", "item", "amount", "category"])
budget = st.sidebar.number_input("Mahine ka budget (₹)", min_value=0, value=15000, step=500)

# ---- 2. Samjho (insights) ----
st.subheader("📌 Is mahine ka hisaab")
for tip in make_insights(df, budget or None):
    st.write("• " + tip)

if not df.empty:
    df["spent_on"] = pd.to_datetime(df["spent_on"])
    month = df[df.spent_on.dt.to_period("M") == df.spent_on.max().to_period("M")]
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(px.pie(month, names="category", values="amount", title="Paisa kahan gaya", hole=0.4), width="stretch")
    with c2:
        daily = df.groupby(df.spent_on.dt.date).amount.sum().reset_index()
        st.plotly_chart(px.bar(daily, x="spent_on", y="amount", title="Roz ka kharcha", labels={"spent_on": "Din", "amount": "₹"}), width="stretch")
    # ---- 3. List ----
    st.subheader("🧾 Saare kharche")
    show = df.assign(spent_on=df.spent_on.dt.date)
    st.dataframe(show, width="stretch", hide_index=True)
    rid = st.number_input("Galat entry hatani hai? ID daalo", min_value=0, step=1)
    if st.button("Delete") and rid:
        delete(int(rid)); st.rerun()
    st.download_button("Excel/CSV download", show.to_csv(index=False), "kharcha.csv")
