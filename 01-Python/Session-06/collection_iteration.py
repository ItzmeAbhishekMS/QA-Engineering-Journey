#Task-1: List Iteration
test_cases = [
                "Login", 
                "Registration", 
                "Search", 
                "Payment", 
                "Logout"
            ]

print("\nTask-1: List Iteration")
##Requirements of Task-1:
###1. Iterating through List
###2. Print each test case with the message Executing Test:.
###3. Use enumerate() to print each test case with its serial number, starting from 1.
for index,test in enumerate(test_cases, start=1):
    print(f"{index}. Executing Test: {test}")

print("\nTask-2: Tuple Iteration")
#Task-2: Tuple Iteration
test_environment = (
                    "QA", 
                    "STAGING", 
                    "PRODUCTION"
                )

##Requirements of Task-2:
###1. Iterate through Tuple
###2. Print each environment with the message "Testing Environments:"
for index,env in enumerate(test_environment, start=1):
    print(f"{index}. Testing Environments: {env}")

#Task-3: Set Iteration
test_status = {
                "PASSED", 
                "FAILED", 
                "SKIPPED"
            }

print("\nTask-3: Set Iteration")
##Requirements of Task-3:
###1. Iterate through Set
###2. Print each status with the message "Execution Status:"
###3. Remember that the order dosen't matter in Sets, so the output may vary each time you run the code.
for index,status in enumerate(test_status, start=1):
    print(f"{index}. Execution Status: {status}")

#Task-4: Dictionary Iteration
test_results = {
                "Login": "PASSED",
                "Registration": "PASSED",
                "Search": "FAILED",
                "Payment": "SKIPPED",
                "Logout": "PASSED"
                }

print("\nTask-4: Dictionary Iteration")
###Requirements of Task-4:
###1. Print all dictionary keys using iteration
print("Printing all dictionary keys using iteration")
for index,key in enumerate(test_results, start=1):
    print(f"{index}. Key: {key}")
###2. Print all dictionary values using iteration
print("Printing all dictionary values using iteration")
for index, value in enumerate(test_results.values(), start=1):
    print(f"{index}. Value: {value}")
###3. Print all dictionary key-value pairs using items() method
print("Printing all dictionary key-value pairs using items() method")
for index, (key, value) in enumerate(test_results.items(), start=1):
    print(f"{index}. Key: {key}, Value: {value}")

#Task-5: QA Test Result Processor
print("\nTask-5: QA Test Result Processor")
##Requirements of Task-5:
###1. Iterate through the test_results dictionary using items() method
###2. If the result is PASSED, print "SUCCESS"
###3. If the result is FAILED, print "DEFECT IDENTIFIED"
###4. If the result is SKIPPED, print "NOT EXECUTED"
for test_case, result in test_results.items():
    if result == "PASSED":
        print(f"Test Case: {test_case}, Result: {result} - SUCCESS")
    elif result == "FAILED":
        print(f"Test Case: {test_case}, Result: {result} - DEFECT IDENTIFIED")
    else:
        print(f"Test Case: {test_case}, Result: {result} - NOT EXECUTED")
