"""STEP 3 - Samjhana (Explain): turn numbers into simple insights. Pure Python, no AI needed, so they are always correct."""
import pandas as pd

def make_insights(df, budget=None):
    if df.empty:
        return ["Abhi koi kharcha nahi hai. Upar likh ke shuru karo!"]
    df = df.copy(); df["spent_on"] = pd.to_datetime(df["spent_on"])
    this_m = df[df.spent_on.dt.to_period("M") == df.spent_on.max().to_period("M")]
    tips = []
    total = this_m.amount.sum()
    tips.append(f"Is mahine ab tak kul kharcha: ₹{total:,.0f}")
    by_cat = this_m.groupby("category").amount.sum().sort_values(ascending=False)
    top = by_cat.index[0]
    tips.append(f"Sabse zyada paisa {top} pe gaya: ₹{by_cat.iloc[0]:,.0f} ({by_cat.iloc[0] / total:.0%})")
    small = this_m[this_m.amount <= 50]
    if len(small) >= 5:
        tips.append(f"Chhote kharche (₹50 tak) {len(small)} baar hue, total ₹{small.amount.sum():,.0f}. Chhote kharche bhi jud jaate hain!")
    days = this_m.spent_on.dt.day.max()
    tips.append(f"Roz ka average: ₹{total / days:,.0f}")
    if budget:
        used = total / budget
        tips.append(("⚠️ " if used > 0.8 else "✅ ") + f"Budget ₹{budget:,.0f} me se {used:.0%} use ho gaya")
    return tips
