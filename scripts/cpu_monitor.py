service_name = "cloud-native-api"
cpu_usage = float(input("Enter CPU utilization: "))

print("Service:", service_name)
print("CPU Usage:", cpu_usage, "%")

if cpu_usage >= 90:
    print("CRITICAL: CPU utilization is very high")
elif cpu_usage >= 70:
    print("WARNING: CPU utilization is increasing")
else:
    print("NORMAL: CPU utilization is healthy")


