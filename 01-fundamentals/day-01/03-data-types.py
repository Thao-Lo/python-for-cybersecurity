tool_name = "Nikto"
total_tests = 11
passed_tests = 10
pass_rate = passed_tests/total_tests * 100
alpha_ready = False

print(type(tool_name))
print(type(total_tests))
print(type(pass_rate), f"Pass rate {pass_rate: .2f}%")
print(type(alpha_ready))

# type() function: tells the data type of a value
# .2f formats a decimal number to 2 decimal places 
# floor division // => 10 // 3 = 1
# Exponentiation ** => 10 ** 2 = 100 (luy thua)