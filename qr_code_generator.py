import qrcode

# Your URL
url = "https://upsound.com/cloud/files/715e3162-cd53-47cf-b1c4-6720eb2d881b"

# Generate QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data(url)
qr.make(fit=True)

# Generate image
img = qr.make_image(fill_color="black", back_color="white")

# Save QR code
img.save("ayvan_writes.png")

print("QR Code generated successfully!")
