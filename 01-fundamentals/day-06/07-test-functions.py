from importlib import import_module

analyser = import_module("06-exercise")

try:
    assert analyser.validate_score(-1)
except ValueError as e:
    print(e)
    print("PASS: Negative score rejected")
else:
    raise AssertionError("FAIL:Negative score accepted")


try: 
    record = {"id": "CVE-001", "package": "zip"}
    assert analyser.validate_record(record)  
except ValueError as e:
    print(e)
    print("PASS: Missing field detected")
else: 
    raise AssertionError("FAIL: missing field accepted")

print("valid score test passed")

# !r: displays the representation of a value, helping distinguish strings from numbers
def assert_invalid_score(score, expected_exception):
    try:
        assert analyser.validate_score(score)
    except expected_exception:
        print(f"PASS: {score!r} rejected")
    else:
        raise AssertionError(f"FAIL: {score!r} was accepted")    
    
assert_invalid_score("abe", TypeError)
assert_invalid_score(None, TypeError)
assert_invalid_score(11, ValueError)


valid, errors = analyser.process_vulnerabilities(analyser.vulnerabilities)

assert len(valid) == 5, "Incorrect valid record count"
assert len(errors) == 6, "Incorrect errors count"

assert round(
    analyser.calculate_average_score(valid),2 
) == 7.17

print("All processing tests passed")
