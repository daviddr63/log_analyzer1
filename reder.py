def reade_file():
    with open("network_traffic.log" , "r") as file:
        lines = []
        for line in file:
            l = line.strip('\n')
            lines.append(l.split(','))
    return lines

