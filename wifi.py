
import qrcode

wifi_name = "YOUR_WIFI_NAME"
wifi_password = "YOUR_WIFI_PASSWORD"

wifi_data = f"WIFI:T:WPA;S:{wifi_name};P:{wifi_password};;"

qr = qrcode.make(wifi_data)
qr.save("wifi_qr.png")

print("Wi-Fi QR code generated successfully!")
