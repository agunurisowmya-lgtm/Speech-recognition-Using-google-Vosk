import speech_recognition as sr

# Create a recognizer
recognizer = sr.Recognizer()

# Access microphone
with sr.Microphone() as source:
    print("Adjusting microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=1)

    print("Speak something...")

    audio = recognizer.listen(source)

    print("Processing your voice...")

try:
    text = recognizer.recognize_google(audio)

    print("You said:", text)

except sr.UnknownValueError:
    print("Sorry, I could not understand your voice.")

except sr.RequestError:
    print("Could not connect to the speech recognition service.")