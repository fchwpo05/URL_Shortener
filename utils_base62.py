ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
base = 62

def encode_Base62(num: int):
    if num == 0: return 0

    chars=[]
    
    while (num > 0):
        rem = num % base
        num = num // base
        char = ALPHABET[rem]
        chars.append(char)

    return "".join(reversed(chars))  


def decode_base62(s: str) -> int:
    num = 0
    for ch in s:
        num = num * base + ALPHABET.index(ch)
    return num


# print(encode_Base62(6756442321))
# print(decode_base62('7NFLI9'))