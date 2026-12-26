import qrcode
import barcode
from barcode.writer import ImageWriter

# Generate QR Code
qr = qrcode.make("https://www.google.com")
qr.save("qrcode.png")

print("QR Code generated successfully!")

# Generate Barcode
code = barcode.get(
    "code128",
    "123456789012",
    writer=ImageWriter()
)

code.save("barcode")

print("Barcode generated successfully!")

from pyzbar.pyzbar import decode
from PIL import Image

img = Image.open("qrcode.png")
result = decode(img)

for data in result:
    print("Decoded QR Data:", data.data.decode("utf-8"))