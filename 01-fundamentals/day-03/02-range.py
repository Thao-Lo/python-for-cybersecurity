# range(start, stop, step) 
# start: 0 
# stop: required
# step: 1 (increment or decrement)

# Start
for i in range(5):
    print(i)
    
# start - stop    
for i in range(1,6):
    print(i)

# specify the step: display number from 0 - 11 jump 2 steps
for i in range(0, 11, 2):
    print(f"number: {i}")
    
# Count backward
for i in range(5, 0, -1):
    print(f"backward: {i}")
    
# practical example
total_tests = int(input("Enter total test cases: "))

for i in range(1, total_tests + 1):
    print(f"TC-{i:03d}")