def execute(fileName: str = "advent2025/day1/example.txt", part: int = 1, printDebug: bool = False) -> None:
    with open(fileName) as f:
        lines = f.readlines()

    current = 50
    timesAtZero = 0

    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        rotations = 0

        if part == 1:
            current = rotate_dial_part1(current, line, printDebug)
            if current % 100 == 0:
                rotations = rotations + 1
        elif part == 2:
            current, rotations = rotate_dial_part2(current, line, printDebug)

        timesAtZero += rotations

    print(f"Times at zero: {timesAtZero}")

def rotate_dial_part1(current: int, instruction: str, printDebug: bool = False) -> int:
    lr = instruction[0]
    distance = instruction[1:]

    if lr == "L":
        current -= int(distance)
    elif lr == "R":
        current += int(distance)
    else:
        raise ValueError(f"Invalid direction: {lr}")
    
    if printDebug:
        print(f"The dial is rotated {lr}{distance} to point at {current} ({current % 100})")
    
    return current % 100

def rotate_dial_part2(start: int, instruction: str, printDebug: bool = False) -> int:
    lr = instruction[0]
    distance = instruction[1:]

    current = start

    if lr == "L":
        current -= int(distance)
    elif lr == "R":
        current += int(distance)
    else:
        raise ValueError(f"Invalid direction: {lr}")
    
    rotations = abs(current) // 100

    if current == 0:
        rotations += 1

    if start != 0 and current < 0:
        rotations += 1

    if printDebug:
        print(f"The dial is rotated {lr}{distance} to point at {current} ({current % 100}); during this rotation, it points at 0 '{rotations}' times.")
    
    return [current % 100, rotations]