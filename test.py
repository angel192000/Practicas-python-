import PyPDF2
import pyttsx3

path = 'historia.pdf'
pdfReader = PyPDF2.PdfReader(path)

speak = pyttsx3.init()
for page in pdfReader.pages:
    text = page.extract_text()
    if text: 
        speak.say(text)
        speak.runAndWait()

speak.stop()