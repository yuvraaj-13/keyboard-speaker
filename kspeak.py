import pyttsx3


if __name__ == "__main__":
    #Intialize text to speech engine
    engine = pyttsx3.init()
    
    print("Keyboard Speaker is running...")
    while True:
        x = input("enter what you want to say")
        if x.lower() == "q":
            break
        #tell the engine what to say
        engine.say(x)
        
        #run and wait method to process the voice command
        engine.runAndWait()
