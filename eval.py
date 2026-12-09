"""Test: does the parser get amount + category right? Rules vs AI on 20 hand-written notes."""
import time
from parser import rule_parse, ai_parse, ai_available
TESTS = [  # (note, expected list of (amount, category))
 ("chai 20", [(20, "Food")]),
 ("petrol 500 aur chai 20", [(500, "Travel"), (20, "Food")]),
 ("Netflix 199, bijli bill 1450", [(199, "Entertainment"), (1450, "Bills")]),
 ("aaj Uber se office gaya 230 laga", [(230, "Travel")]),
 ("mummy ke liye dawai li 340 ki", [(340, "Health")]),
 ("kiraya 6k diya", [(6000, "Rent")]),
 ("Zomato pe biryani 260", [(260, "Food")]),
 ("dost ke saath movie dekhi 450", [(450, "Entertainment")]),
 ("naye joote 1299", [(1299, "Shopping")]),
 ("Udemy course 499", [(499, "Education")]),
 ("golgappe 40 aur auto 50", [(40, "Food"), (50, "Travel")]),
 ("Jio recharge 299", [(299, "Bills")]),
 ("barber ko 150 diye baal katwaye", [(150, "Other")]),
 ("sabzi wale ko 80, doodh 60", [(80, "Food"), (60, "Food")]),
 ("rapido bike 75", [(75, "Travel")]),
 ("cab se airport gaya 640", [(640, "Travel")]),
 ("LIC premium 2,500 bhara", [(2500, "Bills")]),
 ("pani puri 30 khayi", [(30, "Food")]),
 ("electrician ko 400 diye pankha theek karwaya", [(400, "Other")]),
 ("Spotify ka 119 kata", [(119, "Entertainment")]),
]
def score(fn):
    ok = 0
    for note, exp in TESTS:
        if fn is ai_parse: time.sleep(5)  # free API tier rate limit
        try:
            got = sorted((round(e["amount"]), e["category"]) for e in fn(note))
        except Exception as e:
            got = str(e)[:40]
        good = got == sorted(exp); ok += good
        if not good:
            print(f"   miss: {note!r} -> {got}")
    return ok
print(f"Rules: {score(rule_parse)}/{len(TESTS)}")
if ai_available():
    print(f"AI   : {score(ai_parse)}/{len(TESTS)}")
