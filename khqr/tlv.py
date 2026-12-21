# tag
from binascii import crc_hqx

def tlv(tag: str, value: str):
    return f"{tag}{len(value):02}{value}"
print(tlv("01","12"))


def crc (qr: str) -> str:
    return f"{crc_hqx(qr.encode("utf-8"),0xFFFF):04X}"
