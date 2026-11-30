#Variable list
test_name = input("Enter the Test Name: ")
test_status = input("Enter the Test Status (passed/failed): ")
response_time = float(input("Enter the Response Time (in seconds): "))
test_environment = input("Enter the Test Environment (eg: development, staging or production): ")

#Result Output
print("TEST EXECUTION SUMMARY")
print("----------------------")
print(f"Test Name: {test_name.strip()}")
print(f"Status: {test_status.strip().upper()}")
print(f"Response Time: {response_time:.2f} seconds")
print(f"Test Environment: {test_environment.strip().upper()}")
if test_status.strip().upper() == "PASSED":
    print("Test Result: SUCCESS")
else:
    print("Test Result: CHECK REQUIRED")
    