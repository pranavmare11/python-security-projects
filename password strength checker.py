import requests
import hashlib

password = input("Enter Your Password: ")
sha1_hash = hashlib.sha1(password.encode()).hexdigest().upper()

half1 = sha1_hash[:5]
half2 = sha1_hash[5:]

url = f"https://api.pwnedpasswords.com/range/{half1}"
req = requests.get(url)

if req.status_code != 200:
    raise RuntimeError("Error Fetching Data From API")

hashes = (line.split(':') for line in req.text.splitlines())
count = 0

for h, count_str in hashes:
    if h == half2:
        count = int(count_str)
        break

if count > 0:
    print(f"Oh no! This password was found {count} times in data breaches. You should change it!")
else:
    print("Good news! This password was NOT found in any known breaches.")
