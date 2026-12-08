from currency_converter import CurrencyConverter
c = CurrencyConverter()
amount = float(input("Enter the amount in EUR: "))
converted_amount = c.convert(amount, 'EUR', 'INR')
print(f"{amount} EUR is equal to {converted_amount:.10f} INR")

import qrcode
image = qrcode.make("https://www.youtube.com/watch?v=a6ywkONO83I")

image.save("kush.png")


