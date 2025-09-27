import speech_recognition as sr
import yagmail

# Initialize recognizer
recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("Clearing background noise...")
    recognizer.adjust_for_ambient_noise(source, duration=1)
    print("Waiting for your message...")
    recorded_audio = recognizer.listen(source)
    print("Done recording!")

try:
    print("Printing the message...")
    text = recognizer.recognize_google(recorded_audio, language='en-US')
    print("Your message: {}".format(text))

    # Email automation
    receiver = 'enter you mail id'
    message = text
    sender = yagmail.SMTP('enter mail id')  # Gmail account
    sender.send(
        to=receiver,
        subject='This is an automated mail',
        contents=message
    )
    print("Email sent successfully!")

except Exception as ex:
    print("Error:", ex)
