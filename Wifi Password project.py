import subprocess

# Get the list of WiFi profiles
data = subprocess.check_output(
    ['netsh', 'wlan', 'show', 'profiles']
).decode('utf-8', errors="ignore").split('\n')

profiles = []
for line in data:
    if "All User Profile" in line:
        profile = line.split(":")[1].strip()
        profiles.append(profile)

print("\n{:<30} {:<}".format("Wi-Fi Name", "Password"))
print("-" * 45)

# Fetch passwords for each profile
for profile in profiles:
    try:
        result = subprocess.check_output(
            ['netsh', 'wlan', 'show', 'profile', profile, 'key=clear']
        ).decode('utf-8', errors="ignore").split('\n')

        wifi_password = None
        for line in result:
            if "Key Content" in line:
                wifi_password = line.split(":")[1].strip()

        if wifi_password:
            print("{:<30} {:<}".format(profile, wifi_password))
        else:
            print("{:<30} {:<}".format(profile, "No Password Found"))

    except subprocess.CalledProcessError:
        print("{:<30} {:<}".format(profile, "Error Reading Profile"))