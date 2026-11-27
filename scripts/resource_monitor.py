def check_cpu(cpu_usage):
    if cpu_usage >= 90:
        return "CRITICAL"
    elif cpu_usage >= 70:
        return "WARNING"
    else:
        return "NORMAL"


service = {
    "name": "cloud-native-api",
    "cpu_usage": 85.5,
    "replicas": 3
}

service["status"] = check_cpu(service["cpu_usage"])

print(service)
