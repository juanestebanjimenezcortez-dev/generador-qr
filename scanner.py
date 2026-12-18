
import qrcode

img = qrcode.make("https://github.com/juanestebanjimenezcortez-dev")
img.save("mi_qr.png")
img.show()
