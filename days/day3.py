# part 1

file = open('day3.txt','r')
lines = file.readlines()

total = 0

for line in lines:
    line = line.strip()
    chars = list(line)
    ints = list(map(int, chars))
    maxInt1 = max(ints[:len(ints) - 1])
    maxIndex = ints.index(max(ints[:len(ints) - 1]))
    maxInt2 = max(ints[maxIndex + 1:])
    toAdd = int(str(maxInt1) + str(maxInt2))
    total += toAdd

print('part 1 ', total)

# part 2

total = 0

for line in lines:
    line = line.strip()
    chars = list(line)
    ints = list(map(int, chars))

    maxValues = []
    tempInts = ints

    for i in range(12):
        window = i + 1 - 12

        if(window != 0):
            maxValue = max(tempInts[:window])
        else:
            maxValue = max(tempInts)

        maxIndex = tempInts.index(maxValue)
        tempInts = tempInts[maxIndex + 1:]
        maxValues.append(maxValue)

    valueToAdd = int(''.join(str(x) for x in maxValues))
    total += valueToAdd

print('part 2 ', total)