from datetime import datetime


def chatbot_reply(user_input):
    user_input = user_input.lower().strip() ##strip() for remove extra spaces at the begining or end of the string.
    

##Greetings
    if any(word in user_input for word in ["hello", "hi", "hey"]):
     return "Hi How's Your Day? How Can I Help You?"
    
    elif "how are you" in user_input:
       return "I am fine, What About You?."
    
    ##about the bot
    elif "who are you" in user_input:
       return "I am a simple a Chat Bot."
    
    ##Aking About  Time
    elif "time" in user_input:
       return "The Current time is " + datetime.now().strftime("%H:%M:%S")
    

    else:
       return "I am Sorry, I didn't understand, Check command Again"
    

print("Chatbot: Hello Type 'Bye' to exit.")
while True:
   message = input("Me: ")
   if "bye" in message.lower():
      print("Done For The Day? GoodBye Have a Great Day")
      break
   print("Chatbot:", chatbot_reply(message))

