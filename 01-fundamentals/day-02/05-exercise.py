# Collect user Input
tool_name = input("Enter tool name: ")
total_tests = int(input("Enter total of test cases: "))
passed_tests = int(input("Enter total of PASSED test cases: "))
critical_bugs = int(input("Number of Critical Bugs: "))
major_bugs = int(input("Number of major Bugs: "))

# Input validation
if total_tests <= 0: 
    print("Invalid input")    
elif passed_tests > total_tests:
    print("Invalid input")
elif passed_tests < 0 or critical_bugs < 0 or major_bugs < 0: 
    print("Invalid input")
else:     
# Calculate failed tests and pass rate
    failed_tests = total_tests - passed_tests  
    pass_rate = passed_tests / total_tests * 100
    release_decision = ""

    # Determine release decision
    if critical_bugs > 0 or pass_rate < 70:
        release_decision = "Not Ready"
    elif major_bugs > 0 or pass_rate < 90:
        release_decision = "Conditional"
                
    else: 
        release_decision = "Ready"
                
    # Display test summary
    print("=== QA Test Summary ===")
    print(f"Tool: {tool_name}")
    print(f"Total tests: {total_tests}")
    print(f"Passed tests: {passed_tests}")
    print(f"Failed tests: {failed_tests}")
    print(f"Pass rate: {pass_rate: .2f}%")
    print(f"Critical bugs: {critical_bugs}")
    print(f"Major bugs: {major_bugs}")
    print(f"Release decision: {release_decision}")