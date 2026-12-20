tool_name = input("Enter tool name: ")
total_tests = int(input("Enter total of test cases: "))
passed_tests = int(input("Enter total of PASSED test cases: "))
failed_test = total_tests - passed_tests
pass_rate = passed_tests/total_tests * 100

print("=== QA Test Summary ===")
print(f"Tool: {tool_name}")
print(f"Total tests: {total_tests}")
print(f"Passed tests: {passed_tests}")
print(f"Failed tests: {failed_test}")
print(f"Pass rate: {pass_rate: .2f}%")