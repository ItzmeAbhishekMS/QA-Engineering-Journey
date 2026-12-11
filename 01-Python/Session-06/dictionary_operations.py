#1. Dictionary Initialization
test_case = {"test_id": "TC001", "test_name": "Login Validation", "test_module": "Authentication", "test_status": "PASSED", "response_time": 1.8, "environment": "QA"}

#2. Printing the Dictionary
print("\n2. Printing the Dictionary")
print("Test Case Dictionary: ", test_case)

# Accessing Values in the Dictionary
print("\nAccessing Values in the Dictionary")
#3. Accessing the value of "test_id"
print("\n3.Test ID: ", test_case["test_id"])

#4. Accessing the value of "test_name"
print("\n4. Test Name: ", test_case["test_name"])

#5. Accessing the value of "response_time"
print("\n5. Response Time: ", test_case["response_time"])

#6. Add a new key-value pair "execution_date" to the dictionary
print("\n6. Adding a new key-value pair 'execution_date' to the dictionary")
test_case["execution_date"] = "2024-06-15"
print("\n6. Updated Dictionary: ", test_case)

#7. Updating the value of "test_status" to "FAILED"
print("\n7. Updating the value of 'test_status' to 'FAILED'")
test_case["test_status"] = "FAILED"

#8. Adding new key called error_message to the dictionary with value "Invalid Credentials"
print("\n8. Adding new key called 'error_message' to the dictionary with value 'Invalid Credentials'")
test_case["error_message"] = "Invalid Credentials"

#9. Remove the key "execution_date" from the dictionary using pop() method
print("\n9. Removing the key 'execution_date' from the dictionary using pop() method")
test_case.pop("execution_date")

#10. Printing all dictionary keys
print("\n10. Printing all dictionary keys")
print("Dictionary Keys: ", list(test_case.keys()))

#11. Printing all dictionary values
print("\n11. Printing all dictionary values")
print("Dictionary Values: ", list(test_case.values()))

#12. Printing Total Number of Key-Value Pairs in the Dictionary
print("\n12. Printing Total Number of Key-Value Pairs in the Dictionary")
print("Total Key-Value Pairs:", len(test_case))

#13. Printing Final Dictionary
print("\n13. Printing Final Dictionary")
print("Final Dictionary: ", test_case)