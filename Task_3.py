import re
#This function returns clean phone numbers
def normalize_phone(phone_number):
    clean_phone=re.sub(r"[^0-9+]","",phone_number)  #delete all symbols but numbers or +
    if clean_phone.startswith("38"):                #if number starts from 38, just add +
        clean_phone="+" + clean_phone
    elif not clean_phone.startswith("+38"):         #if number does not include country code, add it
        clean_phone="+38"+clean_phone
    return clean_phone

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]
cleaned_nums=[normalize_phone(num) for num in raw_numbers]
print("Normalised numbers:",cleaned_nums)