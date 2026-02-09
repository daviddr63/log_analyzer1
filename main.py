import reder
import checks
def main ():
    logs = reder.reade_file()
    print(logs)
    out_ip = checks.check_IP(logs)
    print(out_ip)


if __name__ == '__main__':
    main()