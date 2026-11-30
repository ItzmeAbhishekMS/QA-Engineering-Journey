#Variable declaration and initialization
response_code = int(input(f"Enter the Http Status Code: "))
response_time = float(input(f"Enter the Average response time in seconds: "))
cpu_usage_percentage = float(input(f"Enter the CPU usage in percentage: "))
error_rate_percentage = float(input(f"Enter Error rate in percentage: "))
testing_environment = input(f"Enter the Testing Environment(QA/STAGING): ").strip().upper()

#Conditional check
if(response_code == 200):
    http_status_code_validation_status = "PASSED"
else:
    http_status_code_validation_status = "FAILED"
if(response_time <= 2.0):
    response_time_validation_status= "PASSED"
else:
    response_time_validation_status = "FAILED"
if(cpu_usage_percentage <= 80.0):
    cpu_usage_validation_status = "PASSED"
else:
    cpu_usage_validation_status = "FAILED"
if(error_rate_percentage <= 2.0):
    error_rate_validation_status = "PASSED"
else:
    error_rate_validation_status = "FAILED"
if(testing_environment in ["QA", "STAGING"]):
    environment_validation_status = "PASSED"  
else:
    environment_validation_status = "FAILED"

#Status validation Variables
http_status_code_validation_flag = (response_code == 200)
response_time_validation_flag = (response_time <= 2.0)
cpu_usage_validation_flag = (cpu_usage_percentage <= 80.0)
error_rate_validation_flag = (error_rate_percentage <= 2.0)
environment_validation_flag = (testing_environment in ["QA", "STAGING"])

#Output Enabling Section
print(f"\n===================== QA Test Execution Report ====================\n")
print(f"HTTP Status Validation: "+http_status_code_validation_status)
print(f"Response Time Validation: "+response_time_validation_status)
print(f"CPU Usage Validation: "+cpu_usage_validation_status)
print(f"Error Rate Validation: "+error_rate_validation_status)
print(f"Environment Validation: "+environment_validation_status)

if(http_status_code_validation_flag and response_time_validation_flag and cpu_usage_validation_flag and error_rate_validation_flag and environment_validation_flag):
    print(f"\nFINAL RESULT: PERFORMANCE TEST PASSED")
else:
    print(f"\nFINAL RESULT: PERFORMANCE TEST FAILED")