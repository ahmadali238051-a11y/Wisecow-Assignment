import re
from collections import Counter

# Path to your access log
log_file = r"C:\Users\Acer\Documents\Wisecow\access.log"

# Regex to parse log lines
log_pattern = re.compile(r'(\d+\.\d+\.\d+\.\d+).*?"GET (.*?) HTTP.*?" (\d+)')

ips = []
pages = []
errors_404 = 0

with open(log_file, "r") as f:
    for line in f:
        match = log_pattern.search(line)
        if match:
            ip, page, status = match.groups()
            ips.append(ip)
            pages.append(page)
            if status == "404":
                errors_404 += 1

print("===== Log Analysis Report =====")
print(f"Total 404 errors: {errors_404}")
print("Most requested pages:", Counter(pages).most_common(3))
print("Top requesting IPs:", Counter(ips).most_common(3))
