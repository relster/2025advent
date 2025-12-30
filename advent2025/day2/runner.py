def execute(fileName: str = "advent2025/day2/example.txt", part: int = 1, printDebug: bool = True) -> None:
    if printDebug:
        print(f"Day 2, Executing Part {part} against file {fileName}")
    with open(fileName) as f:
        lines = f.readlines()

    badItems, badItemsSum = executeDay1(lines, printDebug)
    print(f"bad items found: {badItems}, summing: {badItemsSum}")

def executeDay1(lines: str, printDebug: bool = True):
    badItemCount = 0
    badItemSum = 0
    for line in lines:
        ranges = line.split(',')
        for nextRange in ranges:
            startRange, endRange = nextRange.split('-')
            startRange = int(startRange)
            endRange = int(endRange)+1

            if printDebug: print(f"Range Found: {startRange} to {endRange}")

            for nextCheck in range(startRange, endRange):
                check = False
                strCheck = str(nextCheck)
                
                strLength = len(strCheck)
                isEven = strLength % 2 == 0

                if isEven: # is an even number of digits? going to check if digits repeat
                    halfCount = strLength // 2
                    firstHalf = strCheck[:halfCount]
                    secondHalf = strCheck[halfCount:]
                    
                    if printDebug: print(f"We're an even number of digits, checking {nextCheck}, {firstHalf} == {secondHalf}")
                    check = firstHalf == secondHalf


                if printDebug: print(f"Checked {nextCheck}: repeats twice? {check}")
                if check:
                    badItemCount += 1
                    badItemSum += nextCheck
    return badItemCount, badItemSum
