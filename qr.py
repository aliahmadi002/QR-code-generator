import qrcode
url = input('enter your URL: ').strip()
file_path = 'C:\\Users\\asus\\Desktop\\musicplayer project\\pngqrcode.png'
qr = qrcode.QRCode()
qr.add_data(url)
img = qr.make_image()
img.save(file_path)
print('qrcode was generated.')