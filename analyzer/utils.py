def format_time(seconds):
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.2f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.2f} hours"
    elif seconds < 31536000:
        return f"{seconds/86400:.2f} days"
    else:
        return f"{seconds/31536000:.2f} years"


def estimate_crack_time(entropy):
    guesses_per_sec = 1_000_000
    total_guesses = 2 ** entropy
    return total_guesses / guesses_per_sec


def password_tips(password):
    tips = []

    if len(password) < 8:
        tips.append("Use at least 8 characters")

    if not any(c.islower() for c in password):
        tips.append("Add lowercase letters")

    if not any(c.isupper() for c in password):
        tips.append("Add uppercase letters")

    if not any(c.isdigit() for c in password):
        tips.append("Include numbers")

    if not any(not c.isalnum() for c in password):
        tips.append("Use special symbols")

    return tips