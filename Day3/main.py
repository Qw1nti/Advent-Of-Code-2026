forest = []

squares = 0

with open("Day3/test.txt") as f:
    f = f.read().splitlines()

    for line in f:
        forest.append(line)

forest = list(map(list, forest))

def findSquares(r, c):
    startingRow = r
    startingColumn = c
    counter = 0
    c += 1

    while c < len(forest):
        if forest[startingRow][startingColumn] == forest[r][c]:
            if startingRow + counter > len(forest) - 1:
                return 0
            if forest[startingRow + counter][startingColumn] == "#" and forest[r + counter][c] == "#":
                return 1

        c += 1
        counter += 1
        print(counter)

    return 0
         

for i in range(len(forest)):
    for c in range(len(forest[i])):
        print(forest[i][c], end="")
    print("\n")



for r in range(len(forest)):
    for c in range(len(forest[r])):
        if forest[r][c] == "#":
            print("Searching")
            squares += findSquares(r, c)
            #print(squares)
            c += 1

print(squares)