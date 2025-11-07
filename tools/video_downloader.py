import http.client
import json
def fetch_youtube_video(url):
    video_id = url.split("v=")[1].split("&")[0]
    conn = http.client.HTTPSConnection("ytstream-download-youtube-videos.p.rapidapi.com")

    headers = {
        'x-rapidapi-key': "3a6439360fmsh3a3240844130ad5p1fb8fajsn0d8bf2de0ed3",
        'x-rapidapi-host': "ytstream-download-youtube-videos.p.rapidapi.com"
    }

    conn.request("GET", f"/dl?id={video_id}", headers=headers)


    res = conn.getresponse()
    data = res.read().decode("utf-8")


    # JSON olarak parse et
    json_data = json.loads(data)
    status = json_data.get('status')
    if status != 'OK':
        return None
    # Örnek: formats listesindeki ilk videonun URL'sini al
    video_url = json_data['formats'][0]['url']
    return video_url
