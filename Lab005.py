import math #habitual import at this point, even if I end up not needing it.
from operator import truediv


def is_valid_part(part):
    if not part.isdigit():
        return False
    if len(part) > 1 and part[0] == '0':
        return False
    num =int(part)
    return 0 <= num <= 255

def is_valid_ip(ip):
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for p in parts:
        if not is_valid_part(p):
            return False
    return True

#Copied and pasted from Github page:
print(is_valid_ip("192.168.1.1"))  # True
print(is_valid_ip("192.168.256.1"))  # False
print(is_valid_ip("192.168.1"))  # False
print(is_valid_ip("192.168.01.1"))  # False

def decimal_to_binary(n):
    if n == 0:
        return "0"
    def anti_leading_zero_block(x):
        if x == 0:
            return ""
        return anti_leading_zero_block(x // 2) + str(x % 2)
    return anti_leading_zero_block(n)

#Copied and pasted from Github page:
print(decimal_to_binary(10))   # "1010"
print(decimal_to_binary(255))  # "11111111"
print(decimal_to_binary(1))    # "1"

def binary_to_decimal(b):
    if b == "":
        return 0
    leftmost_bit = int(b[0])
    power = len(b) - 1
    return leftmost_bit * (2 ** power) + binary_to_decimal(b[1:])

#Copied and pasted from Github page:
print(binary_to_decimal("1010"))      # 10
print(binary_to_decimal("11111111"))  # 255
print(binary_to_decimal("1"))         # 1

def ip_to_binary(ip):
    if not (is_valid_ip(ip)):
        return ("Invalid IP!")
    parts = ip.split(".")
    binary_parts = []
    for p in parts:
        b = decimal_to_binary(int(p))
        b = b.zfill(8)
        binary_parts.append(b)
    return ".".join(binary_parts)

#Copied and pasted from Github page:
print(ip_to_binary("192.168.1.1"))  # "11000000.10101000.00000001.00000001"
print(ip_to_binary("255.255.255.0"))  # "11111111.11111111.11111111.00000000"
print(ip_to_binary("256.1.1.1"))  # "Invalid IP address"


