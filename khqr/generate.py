import hashlib

import qrcode
import time

from khqr.tlv import tlv, crc

CURRENCY = {
    "USD": "840",
    "KHR": "116",
}


def generate(account_id: str, currency: str, amount: float):
    amount = f"{int(amount)}" if currency == "KHR" else f"{amount:.2f}"
    currency = CURRENCY[currency.upper()]
    now_ms = int(time.time() * 1000)
    exp_ms = now_ms + (5 * 60 * 1000)
    text = tlv("00", "01") + tlv("01", "12") + tlv("53", currency) + tlv("54", amount) + tlv("29", tlv("00",
                                                                                                       account_id)) + tlv(
        "59", "test shop") + tlv("52", "5987") + tlv("58", "KH") + tlv("60", "PHNOM PENH") + tlv("99", tlv("00",
                                                                                                           str(now_ms)) + tlv(
        "01", str(exp_ms))) + "6304"
    qr = text + crc(text)
    return qr


def to_png(qr: str, filename: str = "qr.png"):
    qrcode.make(qr).save(filename)


def md5(qr: str):
    return hashlib.md5(qr.encode()).hexdigest()


qr = generate(account_id="solyta_phoeurn@bkrt", currency="KHR", amount=3000)

print(f"QR: {qr}")
print(f"MD5: {md5(qr)}")
to_png(qr, "qr.png")
