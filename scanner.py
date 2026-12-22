import subprocess
def check_host(ip):
    result =subprocess.run(["ping", "-c", "1", "w", ip], capture_output=True, text=True)
    if "1 recieved" in result.stdout:
        return f"{ip} is ONLINE"
    else: 
        return f"{ip} is OFFLINE"
for i in range(1, 60):
    ip = f"45.33.32.{i}"
    print (check_host(ip))
