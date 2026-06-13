def theft_alert(is_safe):

    if is_safe:
        return "✅ Vehicle Safe"

    return "🚨 Theft Alert! Vehicle Left Safe Zone"
if __name__ == "__main__":

    print(theft_alert(True))
    print(theft_alert(False))