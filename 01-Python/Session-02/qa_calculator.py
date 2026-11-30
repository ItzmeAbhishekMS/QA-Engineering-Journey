total_test_cases = 250
passed_test_cases = 220
failed_test_cases = total_test_cases - passed_test_cases
pass_percentage = ((passed_test_cases/total_test_cases)*100)
failure_percentage = ((failed_test_cases/total_test_cases)*100)
pass_flag = (pass_percentage >= 90)

print("Total test cases: "+ str(total_test_cases))
print("Pass Percentage: " + str((pass_percentage)))
print("Failure Percentage: " + str((failure_percentage)))
print("Whether pass percentage is greater than or equal to 90%: " + str(pass_flag))