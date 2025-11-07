import io
import qrcode

def generate_qr_code(data: str):
    img = qrcode.make(data)
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    print("qr code olusturuldu")
    return buffer