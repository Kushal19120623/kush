import qrcode
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=20,
    border=4,
)
qr.add_data("https://www.youtube.com/watch?v=a6ywkONO83I")
qr.make(fit=True)   
image = qr.make_image(fill_color="royalblue", back_color="black")
image.save("kush27.png")