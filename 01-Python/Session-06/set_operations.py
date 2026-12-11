#Sets where we are going to perform different operations
smoke_tests = {"Login", "Registration", "Search", "Payment"}
regression_tests = {"Login", "Search", "Logout", "Profile Update"}

#Operations
#1. Printing both sets
print("\n1. Printing both sets")
print("Smoke Testing Set:", smoke_tests)
print("Regression Testing Set:", regression_tests)

#2. Finding all unique test cases
print("\n2. Finding all unique test cases")
unique_test_cases = smoke_tests | regression_tests #using Union operator(|)
print("Unique Test Cases in both sets: ", unique_test_cases)

#3. Finding common Test cases
print("\n3. Finding common Test cases")
common_test_cases = smoke_tests & regression_tests
print("Common Test Cases in both sets: ",common_test_cases)

#4. Finding test cases exclusive to smoke test set
print("\n4. Finding test cases exclusive to smoke test set")
smoke_tests_exclusive = smoke_tests - regression_tests
print("Test Cases Exclusive to smoke testing: ",smoke_tests - regression_tests)

#5. Add "Password Reset" to Smoke Testing Set
smoke_tests.add("Password Reset")

#6. Removing "Registration" from Smoke Testing Set
smoke_tests.remove("Registration")

#7. Printing final Smoke Testing Set
print("\n#7. Printing final Smoke Testing Set")
print("New Smoke Testing Set: ", smoke_tests)

#8. Printing Total Number of Unique Test cases
print("\n#8. Printing Total Number of Unique Test cases")
unique_test_cases = smoke_tests | regression_tests #using Union operator(|)
total_unique_test_cases = len(unique_test_cases)
print("Total Unique Test Cases: ", total_unique_test_cases,"\n")
