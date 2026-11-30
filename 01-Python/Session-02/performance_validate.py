#values for performance validation
average_response_time = 1.8
response_time_limit = 2.0
cpu_usage = 85
cpu_limit = 80
error_rate = 1.5
error_rate_limit = 2.0

#Boolean flags checking for performance validation
response_time_limit_flag = average_response_time <= response_time_limit
cpu_usage_limit_flag = cpu_usage <= cpu_limit
error_rate_limit_flag =  error_rate <= error_rate_limit

#Printing the performance validation results
print("1. Is the response time within the limit? " + str(response_time_limit_flag))
print("2. Is the CPU usage within the limit? " + str(cpu_usage_limit_flag))
print("3. Is the error rate within the limit? " + str(error_rate_limit_flag))