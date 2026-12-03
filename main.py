data = input("From/To ").split()
if len(data) >= 2:
    start, end = int(data[0]), int(data[1])
else:
    start = int(data[0])
    end = int(input("Enter last digit: "))

step = 1 if start <= end else -1

for i in range(start, end + step, step):
    print(i, end=" ")
print()
