input = {}
partOneSolution = 1
partTwoSolution = 1

with open("input.txt", encoding="utf-8") as file:
    for value in file.read().split():
        try:
            input[value] += 1
        except KeyError:
            input[value] = 1

sortedInput = sorted(input.items(), key=lambda pair: pair[1], reverse=True)
topThree = sortedInput[0:3]
bottomThree = sortedInput[-3:]

for id, count in topThree:
    partOneSolution = partOneSolution * int(id)
for id, count in bottomThree:
    partTwoSolution = partTwoSolution * int(id)


print(f"Solution for part 1 = {partOneSolution}")
print(f"Solution for part 2 = {partTwoSolution}")