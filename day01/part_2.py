with open('input.txt') as f:
    ids = {}
    for line in f.readlines():
        line = line.strip()
        try:
            ids[line] += 1
        except KeyError:
            ids[line] = 1

    sorted_ids = sorted(ids.items(), key=lambda item: item[1])
    lowest_3 = [int(id[0]) for id in sorted_ids[:3]]
    result = lowest_3[0] * lowest_3[1] * lowest_3[2]
    print(result)
