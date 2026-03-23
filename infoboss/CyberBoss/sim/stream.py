import random

ATTACK_TYPES = ["normal", "ddos", "bruteforce", "portscan", "exfiltration", "beaconing"]

def stream(mode="auto"):

    data = []

    for _ in range(10):

        current_mode = mode
        if mode == "auto":
            current_mode = random.choice(ATTACK_TYPES)

        if current_mode == "ddos":
            size = random.randint(2500, 4000)
            status = "fail"

        elif current_mode == "bruteforce":
            size = random.randint(1500, 3000)
            status = "fail"

        elif current_mode == "portscan":
            size = random.randint(50, 300)
            status = "fail"

        elif current_mode == "exfiltration":
            size = random.randint(3000, 5000)
            status = "fail"

        elif current_mode == "beaconing":
            size = random.randint(200, 400)
            status = "fail"

        else:
            size = random.randint(100, 1000)
            status = "ok"

        data.append({
            "ip": f"192.168.0.{random.randint(1,255)}",
            "size": size,
            "status": status,
            "type": current_mode
        })

    return data