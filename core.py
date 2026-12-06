"""secfin-py-iban-mod97-engine — ISO 13616 international IBAN Modulo-97 checksum validator in pure Python."""
def iban_valid(iban):
    s = iban.replace(' ', '').upper()
    if len(s) < 15: return False
    r = s[4:] + s[:4]
    num = ''.join(str(ord(c) - 55) if c.isalpha() else c for c in r)
    return int(num) % 97 == 1
