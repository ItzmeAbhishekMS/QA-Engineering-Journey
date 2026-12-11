#List Creation
test_cases = ["Login", "Registration", "Search", "Payment", "Logout"]

#List of Operations on the above List

##1.Printing the complete list
print("\n1. The Original list is:", test_cases)

##2.Printing the first test case
print("\n2. The first test case is: ",test_cases[0])

##3. Printing the last test case
print("\n3. The last test case in the list is: ", test_cases[-1])

##4. Replacing "Search" with "Product Search"
test_cases[2] = "Product Search"

##5. Adding "Profile Update" using append()
test_cases.append("Profile Update")

##6. Insert "Forgot Password" at index 1
test_cases.insert(1, "Forgot Password")

##7. Remove "Payment" from the list
test_cases.remove("Payment")

##8. Printing total number of test cases
total_test_cases = len(test_cases)
print(f"\n4. Total Number of Test Cases: {total_test_cases}")

##9. Printing the final List
print("\n5. Final List: ", test_cases,"\n")
