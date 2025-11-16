# app.py
from google import genai
from google.genai import types
import re
import wave
import os
from flask import Flask, render_template, request, jsonify, send_file

app = Flask(__name__)

# Google Genai API anahtarınızı buraya girin.
API_KEY = "BURAYA_OWN_GOOGLE_GENAI_API_KEYINIZI_YAZIN"
client = genai.Client(api_key=API_KEY)

# ses_kayitlari klasörünü oluştur
SES_KLASORU = "ses_kayitlari"
os.makedirs(SES_KLASORU, exist_ok=True)


def get_next_filename():
    """Sıradaki dosya adını döndürür (output.wav, output2.wav, output3.wav, ...)"""
    counter = 1
    while True:
        if counter == 1:
            filename = "output.wav"
        else:
            filename = f"output{counter}.wav"
        
        filepath = os.path.join(SES_KLASORU, filename)
        if not os.path.exists(filepath):
            return filename, filepath
        counter += 1


def text_to_speech(metin, voice_name="Kore"):
    """
    Türkçe metni sese dönüştürür ve dosyaya kaydeder.
    Mevcut mantık korunmuştur: MIME kontrolü, PCM → WAV dönüştürme.
    
    Args:
        metin: Seslendirilecek metin
        voice_name: Ses adı ("Kore" veya "Orus"), varsayılan "Kore"
    """
    # TTS isteği gönder
    resp = client.models.generate_content(
        model="gemini-2.5-flash-preview-tts",
        contents=metin,
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice_name)
                )
            ),
        ),
    )

    blob = resp.candidates[0].content.parts[0].inline_data
    audio_bytes = blob.data
    mime = (blob.mime_type or "").lower()
    
    # Sıradaki dosya adını al
    filename, filepath = get_next_filename()
    
    if mime.startswith("audio/l16"):
        # PCM → WAV dönüştürme
        m = re.search(r"rate=(\d+)", mime)
        sample_rate = int(m.group(1)) if m else 24000
        nchannels = 1
        sampwidth = 2  # 16-bit PCM = 2 byte

        with wave.open(filepath, "wb") as w:
            w.setnchannels(nchannels)
            w.setsampwidth(sampwidth)
            w.setframerate(sample_rate)
            w.writeframes(audio_bytes)
    else:
        # Diğer formatlar (MP3, OGG, WAV vb.)
        ext = ".bin"
        if "mpeg" in mime or "mp3" in mime:
            ext = ".mp3"
        elif "wav" in mime:
            ext = ".wav"
        elif "ogg" in mime or "opus" in mime:
            ext = ".ogg"
        
        # Dosya adını uzantıya göre güncelle
        if ext != ".wav":
            base_name = filename.replace(".wav", "")
            filename = base_name + ext
            filepath = os.path.join(SES_KLASORU, filename)
        
        with open(filepath, "wb") as f:
            f.write(audio_bytes)
    
    return filename


@app.route("/")
def index():
    """Ana sayfa"""
    return render_template("index.html")


@app.route("/seslendir", methods=["POST"])
def seslendir():
    """TTS isteğini işle"""
    # API key kontrolü
    if not API_KEY or API_KEY == "BURAYA_OWN_GOOGLE_GENAI_API_KEYINIZI_YAZIN" or API_KEY.strip() == "":
        return jsonify({"hata": "API anahtarınız eksik veya geçersiz. Lütfen geçerli bir Google GenAI API key girin."}), 400
    
    try:
        data = request.get_json()
        metin = data.get("metin", "").strip()
        voice_name = data.get("voice_name", "Kore")  # Varsayılan "Kore"
        
        if not metin:
            return jsonify({"hata": "Lütfen metin girin."}), 400
        
        # Geçerli ses adlarını kontrol et
        if voice_name not in ["Kore", "Orus"]:
            voice_name = "Kore"  # Geçersizse varsayılan
        
        # TTS işlemini yap
        filename = text_to_speech(metin, voice_name)
        
        return jsonify({
            "basari": True,
            "dosya_adi": filename,
            "dosya_yolu": f"/ses_kayitlari/{filename}"
        })
    
    except Exception as e:
        # API key hatalarını yakala
        error_str = str(e).lower()
        if "api key not valid" in error_str or "api_key_invalid" in error_str or "invalid api key" in error_str:
            return jsonify({"hata": "API anahtarınız geçersiz. Lütfen API key'i kontrol edin."}), 400
        
        return jsonify({"hata": "Bir hata oluştu. Lütfen tekrar deneyin."}), 500


@app.route("/ses_kayitlari/<filename>")
def ses_dosyasi(filename):
    """Ses dosyasını sun"""
    filepath = os.path.join(SES_KLASORU, filename)
    if os.path.exists(filepath):
        return send_file(filepath)
    return "Dosya bulunamadı", 404


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
