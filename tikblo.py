from flask import Flask, request, jsonify
from flask_cors import CORS # سنحتاج هذه المكتبة للسماح لـ Blogger بالاتصال بالخادم
import requests
import logging

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)
CORS(app) # تفعيل CORS للسماح بالطلبات من أي نطاق (مثل مدونتك)

@app.route('/download', methods=['POST'])
def download_endpoint():
    data = request.get_json()
    url = data.get('url', '').strip()
    if not url:
        return jsonify({"error": "الرجاء إدخال رابط صالح."}), 400

    api_url = f"https://www.tikwm.com/api/?url={url}"
    try:
        response = requests.get(api_url, timeout=15 )
        response.raise_for_status()
        api_data = response.json()

        if api_data.get("code") == 0 and "play" in api_data.get("data", {}):
            video_data = api_data["data"]
            result = {
                "title": video_data.get("title", "فيديو تيك توك"),
                "video_url": video_data.get("play")
            }
            return jsonify(result)
        else:
            return jsonify({"error": "فشل في معالجة الفيديو. تأكد من أن الرابط صحيح وعام."}), 400
    except Exception as e:
        logging.error(f"Server Error: {e}")
        return jsonify({"error": "حدث خطأ في الخادم. يرجى المحاولة مرة أخرى."}), 500

# هذا الجزء ليس ضروريًا للنشر على Render ولكن من الجيد إبقاؤه
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
