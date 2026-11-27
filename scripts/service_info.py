service_name = "cloud-native-api"
environment = "development"
port = 8080
replicas = 3
cpu_usage = 75.5
is_healthy = True

print("Service:", service_name)
print("Environment:", environment)
print("Port:", port)
print("Replicas:", replicas)
print("CPU Usage:", cpu_usage)
print("Healthy:", is_healthy)
