def validate_email(email):
    email = email.strip()

    if '@' not in email:
        return False

    local, domain = email.split('@', 1)

    if len(local) == 0 or len(domain) == 0:
        return False

    if ' ' in email:
        return False

    if '.' not in domain:
        return False

    if domain.startswith('.') or domain.endswith('.'):
        return False

    return True


# Main program
email = input("Enter an email address: ")

if validate_email(email):
    print("Valid Email")
else:
    print("Invalid Email")
