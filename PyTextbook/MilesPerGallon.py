num = 10
mi = 10

for row in range(mi):
    for column in range(num):
        if column == 5:
            break
        print("*", end = ' ')
    num +=1
    mi +=1
    print()
