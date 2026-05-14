import re

file = open(r"/Users/karenstephy/Downloads/modified_sms_v2.xml", "r", encoding="utf-8")

total_transferred = 0
total_received = 0

for line in file:
if "body=" in line:
match = re.search(r"([\d]+(,[\d]+)?) RWF transferred", line)
matching = re.search(r"received ([\d]+(,[\d]+)?) RWF", line)
if match:
total_transferred = total_transferred + int(match.group(1))
if matching:
total_received = total_received + int(matching.group(1))
print("Total transferred:", total_transferred)
print("Total received:", total_received)

file.close()