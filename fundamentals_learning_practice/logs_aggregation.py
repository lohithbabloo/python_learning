from collections import Counter

# logs = [
#     {"service": "payment-service", "severity": "ERROR"},
#     {"service": "auth-service", "severity": "WARN"},
#     {"service": "payment-service", "severity": "ERROR"},
#     {"service": "user-service", "severity": "INFO"},
#     {"service": "auth-service", "severity": "ERROR"},
# ]

# logs = [
#     {"service": "payment-service", "severity": "ERROR"},
#     {"service": "auth-service", "severity": "WARN"},
#     {"service": "payment-service", "severity": "ERROR"},
#     {"service": "user-service", "severity": "INFO"},
#     {"service": "auth-service", "severity": "ERROR"},
#     {"service": None, "severity": "ERROR"},
#     {"service": "payment-service", "severity": None}
# ]

# logs = [
#     {"service": "payment-service", "severity": "ERROR"},
#     {"service": "auth-service", "severity": "WARN"},
#     {"service": "payment-service", "severity": "ERROR"},
#     {"service": "user-service", "severity": "INFO"},
#     {"service": "auth-service", "severity": "ERROR"},
#     {"service": None, "severity": "ERROR"},
#     {"service": "payment-service", "severity": None},
#     {"service": None, "severity": None}
# ]

logs = [
    {"service": "payment-service", "severity": "ERROR"},
    {"service": "auth-service", "severity": "WARN"},
    {"service": "payment-service", "severity": "ERROR"},
    {"service": "user-service", "severity": "INFO"},
    {"service": "auth-service", "severity": "ERROR"},
    {"service": None, "severity": "ERROR"},
    {"service": "payment-service", "severity": None},
    {"service": None, "severity": None},
    {"service": "payment-service"},
    {"severity": "WARN"}
]

# predefined logs


# {
#     "total_logs": 5,
#     "severity_count": {
#         "ERROR": 3,
#         "WARN": 1,
#         "INFO": 1
#     },
#     "service_count": {
#         "payment-service": 2,
#         "auth-service": 2,
#         "user-service": 1
#     },
#     "unique_services": 3
# }

# required output is as above

# dont thing we will have only 5 logs
# using base dictionaries
def generateoutput(logs):
    output = {}
    output["total_logs"] = len(logs)
    severity_count = {}
    service_count = {}
    for row in logs:
        for k, v in row.items():
            if (k == "severity"):
                if (v not in severity_count):
                    severity_count[v] = 1
                else:
                    severity_count[v] += 1
            if (k == "service"):
                if (v not in service_count):
                    service_count[v] = 1
                else:
                    service_count[v] += 1
    output["severity_count"] = severity_count
    output["service_count"] = service_count
    return output


def main():
    print(generateOutput_v5(logs))

# understood usage of counter


def generateOutput_v2(logs):
    output = {}
    output["total_logs"] = len(logs)
    severities = []
    services = []
    for row in logs:
        severities.append(row["severity"])
        services.append(row["service"])

    severity_count = Counter(severities)
    service_count = Counter(services)
    output["severity_count"] = severity_count
    output["service_count"] = service_count
    output["unique_services"] = len(set(services))
    return output

# added validations


def generateOutput_v3(logs):
    output = {}
    severities = []
    services = []
    dataMissingRecords = []
    invalidRecordsCount = 0
    for row in logs:
        isRecordValid = True
        if row["severity"] is not None:
            severities.append(row["severity"])
        else:
            dataMissingRecords.append("severity")
            isRecordValid = False

        if row["service"] is not None:
            services.append(row["service"])
        else:
            dataMissingRecords.append("service")
            isRecordValid = False
        if (not isRecordValid):
            invalidRecordsCount += 1

    output["total_logs"] = len(logs)
    severity_count = Counter(severities)
    service_count = Counter(services)
    output["severity_count"] = severity_count
    output["service_count"] = service_count
    output["unique_services"] = len(set(services))
    output["valid_record"] = output["total_logs"]-invalidRecordsCount
    output["invalid_records"] = invalidRecordsCount
    output["missing_fields"] = Counter(dataMissingRecords)
    return output

# tried to reduce the time complexity


def generateOutput_v4(logs):
    output = {}
    # severities = []
    # services = []
    dataMissingRecords = []
    invalidRecordsCount = 0
    for row in logs:
        isRecordValid = True
        if "severity" not in row:
            dataMissingRecords.append("severity")
            isRecordValid = False

        if "service" not in row:
            dataMissingRecords.append("service")
            isRecordValid = False
        if (not isRecordValid):
            invalidRecordsCount += 1

    output["total_logs"] = len(logs)
    # severity_count = Counter(
    #     row["severity"] for row in logs if "severity" in row and row["severity"] is not None)
    # service_count = Counter(
    #     row["service"] for row in logs if "service" in row and row["service"] is not None)
    output["severity_count"] = Counter(
        row["severity"] if "severity" in row and row["severity"] is not None else dataMissingRecords.append("severity") for row in logs)
    output["service_count"] = Counter(
        row["service"] if "service" in row and row["service"] is not None else dataMissingRecords.append("service") for row in logs)
    output["unique_services"] = len(output["service_count"])
    output["valid_record"] = output["total_logs"]-invalidRecordsCount
    output["invalid_records"] = invalidRecordsCount
    output["missing_fields"] = Counter(dataMissingRecords)
    return output

# minimised the space complexity


def generateOutput_v5(logs):
    output = {}
    severities = Counter()
    services = Counter()
    dataMissingRecords = Counter()
    invalidRecordsCount = 0
    for row in logs:
        isRecordValid = True

        severity = row.get("severity")
        service = row.get("service")
        if severity is not None:
            severities[severity] += 1
        else:
            dataMissingRecords["severity"] += 1
            isRecordValid = False
        if service is not None:
            services[service] += 1
        else:
            dataMissingRecords["service"] += 1
            isRecordValid = False
        if (not isRecordValid):
            invalidRecordsCount += 1

    output["total_logs"] = len(logs)
    print(services.total())

    print(services.most_common(2)[0][0])
    print(services.most_common(2)[1][0])
    print(services.most_common()[-1][0])
    print(services.most_common()[-1][1])

    return {
        "total_logs": len(logs),
        "severity_count": severities,
        "service_count": services,
        "unique_services": len(services),
        "valid_record": len(logs)-invalidRecordsCount,
        "invalid_records": invalidRecordsCount,
        "missingFields": Counter(dataMissingRecords)
    }


main()
