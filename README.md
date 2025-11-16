# Türkçe Metin Seslendirme (Google Gemini TTS)

Türkçe metinleri Google Gemini TTS API'si kullanarak seslendiren basit bir web uygulaması. Metinleri kadın (Kore) veya erkek (Orus) sesiyle seslendirebilir ve oluşturulan ses dosyalarını dinleyip indirebilirsiniz.

## Özellikler

- 📝 Türkçe metin girişi
- 🎤 İki ses seçeneği: Kadın (Kore) ve Erkek (Orus)
- 🔊 Oluşturulan ses dosyasını tarayıcıda dinleme
- 💾 Ses dosyasını indirme
- 📁 Ses dosyaları `ses_kayitlari` klasörüne otomatik kaydedilir
- 🔢 Sıra numaralı dosya kaydetme (output.wav, output2.wav, ...)

## Kurulum

1. Projeyi klonlayın veya indirin.

2. Gerekli paketleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

## Çalıştırma

1. `app.py` dosyasını açın ve `API_KEY` değişkenine kendi Google Genai API anahtarınızı yazın:
   ```python
   API_KEY = "BURAYA_OWN_GOOGLE_GENAI_API_KEYINIZI_YAZIN"
   ```

2. Uygulamayı başlatın:
   ```bash
   python app.py
   ```

3. Tarayıcınızda şu adresi açın:
   ```
   http://127.0.0.1:5000
   ```

## API Key Hakkında

Bu proje Google Gemini TTS API'sini kullanır. Uygulamayı çalıştırmadan önce:

1. Google Genai API anahtarınızı alın.
2. `app.py` dosyasındaki `API_KEY` değişkenine kendi anahtarınızı yazın.
3. **Önemli:** API anahtarınızı GitHub'a yüklemeyin. Güvenlik için `.gitignore` dosyasına `app.py` ekleyebilir veya API anahtarınızı ayrı bir yapılandırma dosyasında tutabilirsiniz.

## Dosya Yapısı

```
ses_donusumu/
├── app.py                 # Ana Flask uygulaması
├── requirements.txt        # Python bağımlılıkları
├── README.md              # Bu dosya
├── templates/
│   └── index.html         # Web arayüzü
└── ses_kayitlari/         # Oluşturulan ses dosyaları (otomatik oluşturulur)
```

## Kullanım

1. Web arayüzünde metin alanına seslendirmek istediğiniz Türkçe metni yazın.
2. Ses seçimi dropdown'ından "Kadın" veya "Erkek" sesini seçin.
3. "Seslendir" butonuna tıklayın.
4. Oluşturulan ses dosyası sayfada gösterilir ve tarayıcıda dinlenebilir veya indirilebilir.

