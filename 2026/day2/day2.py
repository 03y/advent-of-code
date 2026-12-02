f = open('input.txt')
instructions = f.readlines()[0]
f.close()

COLOURS = 'roygbv'

# circular buffer
def clockwise_steps(current: str, destination: str) -> int:
    current_index = COLOURS.index(current)
    destination_index = COLOURS.index(destination)
    return (destination_index - current_index) % len(COLOURS)

def part1(instructions: str) -> int:
    position = 'r'
    distance = 0
    for destination in instructions:
        if position == destination:
            # world is infinite so wrap round
            distance += 6
        else:
            distance += clockwise_steps(position, destination)
        position = destination
    return distance

print('Part 1', part1(instructions))            

# f = open('test_input2.txt')
# instructions = f.readlines()[0]
# f.close()

part2 = 0

# since we start at r, order the list r first followed by v,b,g,y,o
# so we always get the big jumps (r->r etc.)
# and then the biggest jumps between colours
new_instructions = (
    'r' * instructions.count('r')
    + ''.join(sorted(
        (colour for colour in instructions if colour != 'r'),
        key=COLOURS.index,
        reverse=True,
    ))
)

print('Part 2', part1(new_instructions))            
