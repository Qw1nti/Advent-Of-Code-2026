forest = []

squares = 0

with open("Day3/input.txt") as f:
    f = f.read().splitlines()

    for line in f:
        forest.append(line)

forest = list(map(list, forest))

def findSquares(r, c):
    startingColumn = c
    counter = 1
    c += 1

    squaresFound = 0

    while c < len(forest) and r + counter < len(forest):
        print(forest[r][c])
        if forest[r][startingColumn] == forest[r][c]:
            if forest[r + counter][startingColumn] == "#" and forest[r + counter][c] == "#":
                squaresFound += 1

        c += 1
        counter += 1
        print("Counter: ", counter)
        print("Row: ", r)
        print("Column", c)


    if squaresFound > 0:
        return squaresFound
    else:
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

print(squares)