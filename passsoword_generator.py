import secrets
import string

try:
    length = int(input("Password ki length (kam se kam 8): "))
except ValueError:
    print("Sirf number likho")
else:
    if length < 8:
        print("Length kam se kam 8 honi chahiye")
    else:
        chars = string.ascii_letters + string.digits
        if input("Symbols chahiye? (y/n): ").lower() == "y":
            chars += string.punctuation

        password = ""
        for i in range(length):
            password += secrets.choice(chars)

        print("Aapka password:", password)