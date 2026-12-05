from datetime import datetime
TIMESTAMP_FORMAT = "%H:%M:%S"
DATE_FORMAT = "%Y-%m-%d"

VALID_SEVERITIES = ["ERROR", "INFO", "WARN"]
PREDEFINED_SERVICES = ["payment-service", "auth-service", "user-service"]
REQUIRED_FIELDS = ["service", "description", "severity"]


def main():
    with open("testfile", "r") as file:
        for line in file:
            print(parse_line(line))


def parse_line(line):
    split_line = line.strip().split(" ")
    if (verifyDateFormat(split_line[0])):
        parsed_line = line.strip().split(maxsplit=4)
    else:
        parsed_line = line.strip().split(maxsplit=3)
    mydict = {
        "timestamp": None,
        "date": None,
        "severity": None,
        "service": None,
        "description": None
    }
    for s in parsed_line:
        if (verifyTimeFormat(s)):
            mydict["timestamp"] = s
        elif (verifyDateFormat(s)):
            mydict["date"] = s
        elif (s in VALID_SEVERITIES):
            mydict["severity"] = s
        elif (s in PREDEFINED_SERVICES):
            mydict["service"] = s
        else:
            mydict["description"] = s
    for a in REQUIRED_FIELDS:
        if mydict[a] is None:
            mydict["response"] = "Invalid"
    return mydict


def verifyTimeFormat(s):
    try:
        datetime.strptime(s, TIMESTAMP_FORMAT)
        return True
    except ValueError:
        return False


def verifyDateFormat(s):
    try:
        datetime.strptime(s, DATE_FORMAT)
        return True
    except ValueError:
        return False


main()
