#A. List of test cases
test_cases = ["Login", "Registration", "Search", "Payment", "Logout"]

#B. Tuple of test environments
test_environments = ("QA", "STAGING", "PRODUCTION")

#C. Dictionary of test results
test_results = {
    "Login" : "PASSED",
    "Registration" : "PASSED",
    "Search" : "FAILED",
    "Payment" : "SKIPPED", 
    "Logout" : "PASSED"
    }

#D. Set of execution statuses
execution_statuses = {"PASSED", "FAILED", "SKIPPED"}

#E. Initializing counters for test case results
total_test_cases = 0
passed_test_cases = 0
failed_test_cases = 0
skipped_test_cases = 0
unknown_test_cases = 0

#QA Test Execution Report 
print("\n================================================================")
print("                     QA Test Execution Report                     ")
print("================================================================")
print("\n")
print(f"\nTesting Environment: QA")
print("\n")
print("\n------------------Execution Details-----------------------\n")
for index, test_case in enumerate(test_cases, start=1):

    result = test_results.get(test_case, "UNKNOWN STATUS")
    total_test_cases += 1
    if result == "PASSED":
        passed_test_cases += 1
        message = "SUCCESS"

    elif result == "FAILED":
        failed_test_cases += 1
        message = "DEFECT IDENTIFIED"

    elif result == "SKIPPED":
        skipped_test_cases += 1
        message = "NOT EXECUTED"

    else:
        message = "UNKNOWN STATUS"
        unknown_test_cases += 1
    print(f"\n{index}. Test Case: {test_case}")
    print(f"   Execution Status: {result}")
    print(f"   Description: {message}\n")
print("\n------------------Execution Statistics -----------------------")
print(f"\nTotal Test Cases: {total_test_cases}")
print(f"Passed Test Cases: {passed_test_cases}")
print(f"Failed Test Cases: {failed_test_cases}")
print(f"Skipped Test Cases: {skipped_test_cases}")
print(f"Unknown Test Cases: {unknown_test_cases}")
print("\n------------------Execution Summary -----------------------")
#Calculating percentages
if total_test_cases > 0:
    passed_percentage = (passed_test_cases / total_test_cases) * 100
    failed_percentage = (failed_test_cases / total_test_cases) * 100
    skipped_percentage = (skipped_test_cases / total_test_cases) * 100
else:
    passed_percentage = 0.00
    failed_percentage = 0.00
    skipped_percentage = 0.00
#Printing execution statistics
print(f"Passed Percentage: {passed_percentage:.2f}%")
print(f"Failed Percentage: {failed_percentage:.2f}%")
print(f"Skipped Percentage: {skipped_percentage:.2f}%")
# Overall Execution Status
if failed_test_cases > 0:
    overall_status = "FAILED"

elif unknown_test_cases > 0:
    overall_status = "INCOMPLETE"

else:
    overall_status = "PASSED"

print(f"\nOverall Execution Status: {overall_status}")
print("\n================================================================")