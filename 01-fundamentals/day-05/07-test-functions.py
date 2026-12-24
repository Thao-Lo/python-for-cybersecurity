# Automated Unit Testing 
from importlib import import_module

analyser = import_module("06-exercise")

assert analyser.is_valid_score(9.8), "Valid score rejected"

assert not analyser.is_valid_score(-1), "Invalid score accepted"
# assert analyser.is_valid_score(-1) => AssertionError

assert analyser.classify_severity(8) == "High", "High severity classification failed"

score = 6
expected = "High"
actual = analyser.classify_severity(score)
assert actual == expected, (
    f"Score: {score} | Expected: {expected} | Actual: {actual}"  # If failed, will stop here, not execute other following test cases
)

print("All test passed!")