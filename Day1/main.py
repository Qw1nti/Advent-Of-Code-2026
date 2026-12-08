IDs = []

with open("Day1/input.txt") as f:
    for line in f:
        IDs.append(int(line))


one = [0, 1]
two = [0, 1]
three = [0, 1]

print(IDs)

for i in range(len(IDs)):
        count = IDs.count(IDs[i])

        print(count)
        if count > one[1]:
                one[0] = IDs[i]
                one[1] = count
        if  count > two[1] and IDs[i] != one[0] and IDs[i] != three[0]:
                two[0] = IDs[i]
                two[1] = count
        if count > three[1] and IDs[i] != two[0] and IDs[i] != one[0]:
                three[0] = IDs[i]
                three[1] = count

        print(one[0], two[0] , three[0])
        print(one[1], two[1], three[1])

answer = one[0] * two[0] * three[0]

print(answer)

