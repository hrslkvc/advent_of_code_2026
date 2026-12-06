waypoints = "roygbv" * 100000
with open('input.txt') as file:
    program = file.readline().strip()

    total_distance = 0
    position = 0 
    distance = 0

    for i in program:
        for j in waypoints[position:]:
            if j == i:
                if position == 0:
                    continue
                total_distance += distance
                position += 1
                distance = 1
                break

            position += 1
            distance += 1

    print(total_distance)
    assert total_distance == 3958
