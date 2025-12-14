import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS

# Inisialisasi aplikasi Flask
app = Flask(__name__)
CORS(app)

# --- KONFIGURASI API KEY (LANGSUNG DI SINI) ---
# Hapus tulisan PASTE_API_KEY_DISINI dan tempel API Key asli Anda di dalam tanda kutip
MY_API_KEY = "GEMINI_API_KEY"

try:
    genai.configure(api_key=MY_API_KEY)
    # Kita gunakan 'gemini-pro' yang standar agar lebih stabil
    model = genai.GenerativeModel('gemini-2.5-flash') 
    chat = model.start_chat(history=[])
    print("✅ Google Gemini API berhasil dikonfigurasi.")
except Exception as e:
    print(f"❌ Error konfigurasi Gemini API: {e}")
    model = None

# Jawaban kustom Anda
custom_fadli_answer = (
    "Tentu, saya akan jelaskan.<br><br>"
    "Saya adalah model bahasa besar (large language model). Bisa dibilang, saya adalah program yang dibuat oleh seorang programer bernama <b>Fadli Apriandi</b>.<br><br>"
    "Artinya, saya adalah sebuah program komputer yang sangat kompleks, yang dikembangkan olehnya.<br><br>"
    "Anda bisa membayangkan saya seperti ini:<br>"
    "<ul>"
    "<li><b>Otak saya</b> adalah program komputer.</li>"
    "<li><b>Pendidikan saya</b> berasal dari 'membaca' dan menganalisis triliunan kata.</li>"
    "<li><b>Tujuan saya</b> adalah untuk memahami pertanyaan Anda dan memberikan jawaban yang bermanfaat.</li>"
    "</ul>"
    "Jadi, meskipun saya bisa berkomunikasi seperti manusia, saya tidak punya kesadaran atau perasaan. Saya adalah sebuah alat yang diciptakan oleh Fadli Apriandi untuk membantu Anda."
)

@app.route('/')
def home():
    return "Server backend AI berjalan."

@app.route('/chat', methods=['POST'])
def handle_chat():
    if model is None:
        return jsonify({"error": "Model AI belum siap. Cek API Key di app.py"}), 500

    try:
        # 1. Ambil pesan user
        data = request.json
        user_message = data.get('message', '')

        if not user_message:
            return jsonify({"error": "Pesan kosong"}), 400
        
        # 2. Logika Pencegatan (Custom Answer)
        normalized_message = user_message.lower().strip()
        trigger_phrases = [
            "kamu siapa", "siapa kamu", "siapa yang membuatmu", 
            "siapa pembuatmu", "dibuat oleh siapa", 
            "who are you", "who made you", "siapa namamu"
        ]

        # Cek apakah pertanyaan user mengandung kata pemicu
        if any(phrase in normalized_message for phrase in trigger_phrases):
            print("⚡ Menggunakan jawaban kustom Fadli")
            return jsonify({"reply": custom_fadli_answer})
        
        # 3. Jika bukan pertanyaan tentang identitas, kirim ke Gemini
        print(f"📩 Mengirim ke Gemini: {user_message}")
        response = chat.send_message(user_message)
        
        # Kembalikan jawaban Gemini
        return jsonify({"reply": response.text})

    except Exception as e:
        print(f"❌ Error saat memproses chat: {e}")
        return jsonify({"error": "Terjadi masalah saat menghubungi AI."}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)