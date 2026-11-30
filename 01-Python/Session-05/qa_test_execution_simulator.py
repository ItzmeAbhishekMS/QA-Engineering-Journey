#list of Test Cases
test_cases = ["Login", "Registration", "Search", "Payment", "Logout"]
total_test_cases = 0
passed_test_cases = 0
failed_test_cases = 0
skipped_test_cases = 0

print("\n===================== QA TEST EXECUTION REPORT =====================\n")
#for Loop for iterating through test cases
for tests in test_cases:
    print(f"\nExecuting Test: {tests}")
    total_test_cases += 1

    if (tests == "Search"):
        print("Result: FAILED")
        failed_test_cases += 1
    elif (tests == "Payment"):
        print("Result: SKIPPED")
        skipped_test_cases += 1
    else:
        print("Result: PASSED")
        passed_test_cases += 1

#Summarry of Test Execution
print("\n===================== Test Execution Summary =====================\n")
print(f"Total Test Cases: {total_test_cases}")
print(f"Passed: {passed_test_cases}")
print(f"Failed: {failed_test_cases}")
print(f"Skipped: {skipped_test_cases}")
print("\nOverall Execution Status: COMPLETED\n")
