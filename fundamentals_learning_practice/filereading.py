from datetime import datetime

predefined_severiety = ["ERROR", "INFO", "WARN"]
sample_timeStamp = "%H:%M:%S"
dateformat = "%Y-%M-%D"


def readfile(fileName):
    with open(fileName, "r") as file:
        for line in file:
            mydict = {}
            parseLine(line, mydict)
            print(mydict)


def parseLine(line, mydict):
    parsedLine = line.strip().split(" ")
    descripionLine = ""
    for s in parsedLine:
        if (s in predefined_severiety):
            mydict["severity"] = s
        elif (checkIfValidTimeStamp(s)):
            mydict["timestamp"] = s
        elif (s.endswith("service")):
            mydict["service"] = s
        elif (checkIfEntryIsDate(s) == False and s.isalpha()):
            descripionLine = descripionLine + s + " "
            mydict["description"] = descripionLine


def checkIfValidTimeStamp(s):
    try:
        datetime.strptime(s, sample_timeStamp)
        return True
    except ValueError:
        return False


def checkIfEntryIsDate(s):
    try:
        datetime.strptime(s, dateformat)
        return True
    except ValueError:
        return False


def main():
    readfile("testfile")


main()
