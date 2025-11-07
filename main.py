import flask as fk
from tools.qrcode_tool import generate_qr_code
from tools.video_downloader import fetch_youtube_video
app = fk.Flask(__name__)

@app.route('/')
def dashboard():
    return fk.render_template('dashboard.html')

@app.route('/qrcode')
def qrcode_tool():
    return fk.render_template('qrcode.html')
@app.route('/api/qr', methods=['POST'])
def generate_qr():
    data = fk.request.form.get('data', '')
    img_io = generate_qr_code(data)
    return fk.send_file(img_io, mimetype='image/png')
@app.route('/video_downloader')
def video_downloader():
    return fk.render_template('video_downloader.html')

@app.route("/api/video_downloader", methods=["POST"])
def download_video():
    url = fk.request.form.get("url")
    return fetch_youtube_video(url)
    

    
if __name__ == '__main__':
    app.run(debug=True)

