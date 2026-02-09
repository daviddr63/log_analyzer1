def ride_file():
    with open("network_traffic.log" , "r") as file:
        lines = []
        for line in file:
            line.strip('\n')
            lines.append(line.split(','))
        return lines

