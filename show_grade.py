"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "b53444386193772a7a05d1d49f1a9c3c"
GRADE_HASH = "525ccedfb636de2b7e37050fe5f55adc5e5ddc0fe557ece3152a5651bab0c971"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
