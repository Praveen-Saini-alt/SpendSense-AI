import os; os.environ.pop("GEMINI_API_KEY", None)
from streamlit.testing.v1 import AppTest
at = AppTest.from_file("app.py", default_timeout=30).run()
assert not at.exception, at.exception
at.text_input[0].set_value("chai 20 aur petrol 500")
at.button[0].click().run()
assert not at.exception, at.exception
print("added:", at.success[0].value)
print("insights:", [m.value for m in at.markdown if m.value.startswith("•")][:3])
