def multiply(numbers: list):
    return numbers[0] * numbers[1] * numbers[2]


with open('input.txt') as f:
    containers = {}

    for line in f.readlines():
        line = line.strip()
        try:
            container_id = int(line)
        except:
            continue

        try:
            containers[container_id] += 1
        except KeyError:
            containers[container_id] = 1

    sorted_ids = sorted(containers.items(), key=lambda item: item[1])
    sorted_ids.reverse()

    most_common = [id[0] for id in sorted_ids[:3]]
    result_1 = multiply(most_common)
    assert result_1 == 84238448

    least_common = [id[0] for id in sorted_ids[-3:]]
    result_2 = multiply(least_common)
    assert result_2 == 388672872

    print(f"part 1 result: {result_1}\npart 2 result: {result_2}")

