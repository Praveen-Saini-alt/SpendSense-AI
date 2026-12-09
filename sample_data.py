"""Fills kharcha.db with ~2 months of SAMPLE expenses (fictional) so the dashboard has something to show."""
import random, datetime as dt
from store import add
random.seed(3)
daily = [("chai", 20, "Food"), ("samosa", 30, "Food"), ("auto", 60, "Travel"), ("lunch", 120, "Food"), ("petrol", 500, "Travel"), ("swiggy order", 280, "Food"), ("metro", 40, "Travel")]
rare = [("mobile recharge", 299, "Bills"), ("bijli bill", 1450, "Bills"), ("netflix", 199, "Entertainment"), ("movie", 350, "Entertainment"),
        ("shirt", 799, "Shopping"), ("dawai", 240, "Health"), ("gym fees", 1000, "Health"), ("udemy course", 499, "Education"), ("kiraya", 6000, "Rent")]
start = dt.date.today() - dt.timedelta(days=60)
for d in range(61):
    day = start + dt.timedelta(days=d)
    picks = random.sample(daily, random.randint(1, 3))
    if random.random() < 0.15:
        picks.append(random.choice(rare[:-1]))
    if day.day == 1:
        picks.append(rare[-1])
    add([{"item": i, "amount": a, "category": c} for i, a, c in picks], "sample data", day)
print("sample data added")
