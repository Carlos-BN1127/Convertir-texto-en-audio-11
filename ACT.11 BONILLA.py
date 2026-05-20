from gtts import gTTS

def main():
    texto = "QUE VIVA MEXICO Y LOS PUEBLOS INDIGENAS."
    voz = gTTS(text=texto, lang='es')
    voz.save("audio.mp3")
    print("Audio generado correctamente")

main()
