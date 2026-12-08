with open("Day2/input.txt") as f:
    input = f.read().strip()

roygbv = "roygbv"

roygbvLonger = "oygbvr"

input = sorted(input, reverse=True, key=roygbvLonger.index)

print(input)

count = 0

distanceTotal = 0
distanceFromLast = 0

for i in input:
    while i != roygbv[count]:
        if count % 5 == 0 and count != 0:
            count = 0
        else:
            count += 1
        distanceFromLast += 1
    if distanceFromLast == 0:
        distanceFromLast = 6

    distanceTotal += distanceFromLast
    print(i, " ", roygbv[count], "", count, distanceFromLast)
    distanceFromLast = 0

print(distanceTotal)