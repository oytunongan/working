import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    matches = re.search(r"^(\d\d?:?\d?\d?)\s(AM|PM)\sto\s(\d\d?:?\d?\d?)\s(PM|AM)$", s)
    if matches:
        formated = []
        k = 1
        for i in range(2):
            time = matches.group(k) + " " + matches.group(k + 1)
            if ":" in time.split()[0]:
                h = int(time.split()[0].split(":")[0])
                m = int(time.split()[0].split(":")[1])
                if h > 12 or m >= 60:
                    raise ValueError
                if "PM" in time.split()[1] and h != 12:
                    h += 12
                    formated.append(f"{h:02}:{m:02}")
                elif "PM" in time.split()[1] and h == 12:
                    formated.append(f"{h:02}:{m:02}")
                elif "AM" in time.split()[1] and h == 12:
                    h -= 12
                    formated.append(f"{h:02}:{m:02}")
                else:
                    formated.append(f"{h:02}:{m:02}")
            else:
                h = int(time.split()[0])
                if h > 12:
                    raise ValueError
                if "PM" in time.split()[1] and h != 12:
                    h += 12
                    formated.append(f"{h:02}:00")
                elif "PM" in time.split()[1] and h == 12:
                    formated.append(f"{h:02}:00")
                elif "AM" in time.split()[1] and h == 12:
                    h -= 12
                    formated.append(f"{h:02}:00")
                else:
                    formated.append(f"{h:02}:00")
            k += 2
        return f"{formated[0]} to {formated[1]}"
    else:
        raise ValueError

if __name__ == "__main__":
    main()
