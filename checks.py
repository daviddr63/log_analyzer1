def check_IP(logs: list[list[str]]):
    out_ip = []
    for log in logs:
        if not log[1].startswith('10.') and not log[1].startswith('192.168.'):
            out_ip.append((log[1]))
    return out_ip

