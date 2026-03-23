from sklearn.ensemble import IsolationForest

model = IsolationForest(contamination=0.15)
data = []
trained = False

def classify(df):
    avg = df['size'].mean()

    if avg > 3500:
        return "EXFILTRATION"
    elif avg > 2500:
        return "DDOS"
    elif avg > 1500:
        return "BRUTEFORCE"
    elif avg < 300:
        return "PORTSCAN"
    elif 200 <= avg <= 400:
        return "BEACONING"
    return "NORMAL"


def evaluate(df):
    global trained

    if 'size' not in df:
        return "SAFE"

    for val in df['size']:
        data.append([val])

    if len(data) > 30:
        model.fit(data)
        trained = True

    if trained:
        pred = model.predict([[df['size'].iloc[-1]]])[0]

        if pred == -1:
            attack_type = classify(df)
            return f"THREAT ({attack_type})"

        return "SAFE"

    return "LEARNING"