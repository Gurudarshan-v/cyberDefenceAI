def predict(df):

    if 'size' not in df:
        return "LOW RISK"

    avg = df['size'].mean()
    future = int(avg * 1.3)

    if future > 3000:
        return f"HIGH RISK ({future})"
    elif future > 1500:
        return f"MEDIUM RISK ({future})"
    else:
        return f"LOW RISK ({future})"