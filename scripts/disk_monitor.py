service_name = "cloud-native-api"

disk_usage = float(input("Enter the disk utilization: "))

if disk_usage >= 95:
    print("CRITICAL")
elif disk_usage >= 80:
    print("WARNING")
else:
    print("NORMAL")
