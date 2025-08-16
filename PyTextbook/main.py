passedResult = 0
failedResult = 0

for i in range(10):
    result = int(input("Enter result: "))
    if result == 1:
        passedResult += 1
    if result == 2:
        failedResult += 1

print(passedResult)
print(failedResult)
if passedResult >=8 :
    print("Bonus to instructor")


