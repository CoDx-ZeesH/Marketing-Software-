import pyttsx3
engine = pyttsx3.init()
engine.setProperty("rate",125)
engine.say("tum husn pari tum jaane jahaan, tum sabse haseen, tum sabse jawaan, soundarya sabon nirma.")
for voice in engine.getProperty("voices"):
    print(voice)

engine.runAndWait()