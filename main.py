import sounddevice as sd
from scipy.io.wavfile import write


def ses_kaydet(saniye, dosya_adi):
    frekans = 44100  # Standart ses kalitesi
    print(f"🎤 Kayıt başladı... {saniye} saniye boyunca konuşabilirsin.")

    # MSI Katana'nın mikrofonundan sesi alıyoruz
    kayit = sd.rec(int(saniye * frekans), samplerate=frekans, channels=2)

    sd.wait()  # Kayıt bitene kadar bekle
    print("✅ Kayıt tamamlandı.")

    # Veriyi dosyaya yazdırıyoruz
    write(dosya_adi, frekans, kayit)
    print(f"💾 Ses '{dosya_adi}' olarak kaydedildi.")


# Uygulamayı çalıştıralım
if __name__ == "__main__":
    kayit_suresi = 5  # Kaç saniye kaydetmek istersen
    isimlendirme = "anka_icin_not.wav"

    ses_kaydet(kayit_suresi, isimlendirme)