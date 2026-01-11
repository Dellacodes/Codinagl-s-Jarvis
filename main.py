import nltk
from nltk.chat.util import Chat, reflections
reflection = {
    "I am": "You are",
    "I was": "You were", 
    "I": "You",
    "I'm": "You are",
    "I'd": "You would", 
    "I've": "You have",
    "I'll": "You will",
    "My": "Your", 
    "You are": "I am",
    "You were": "I was",
    "You've": "I have",
    "You'll": "I will",
    "Your": "My", 
    "Yours": "Mine",
    "You": "Me",
    "Me": "You"
}

pairs = [
    [
        r"my name is(.*)",
        ['Hello %1, How are you Today?,']
        ],
    [
        r"hi|hey|hello", 
        ['Hello', 'Hey There']
        ],
    [
        r'what is your name?', 
        ['I am a bot created by Codingal.pvt.lim. You can call me Jarvis!']
        ],
    [
        r'how are you?', 
        ['I am doing good\nHow about you?']
        ],
    [
        r'sorry(.*)', 
        ['Its alright', 'its Ok never mind']
        ],
    [
        r'I am fine', 
        ['Great to hear that, How can I help you?']
        ],
    [
        r"i'm (.*) doing good",
        ['Nice to hear that', 'How can i help you?']
    ],
    [
        r'(.)" age?',
         ['I\'m a computer program dude\nSeriously you are asking me this?']
         ],
    [
        r'what (.*) want ?',
        ['Make me an offer i can\'t refuse']
        ],
    [
        r'(.*) created ?',
        ['Shravan created me using Pythons NLTK library', 'Top seret ;)']
    ],
    [
        r'(.*) (location|city) ?',
        ['Bangalore, Karnataka']
    ],
    [
        r'how is weather in (.*)?',
        ['weather in 1% is awesome like always', 'Too hot man here in 1%', 'Too cold here in 1%', 'Never heard of 1% man']
    ],
    [
        r'i work in (.*)?',
        ['1% is an amazing company', 'I have never heard about it. But they are in big loss these days.']
    ],
    [
        r'(.*)raining in (.*)',
        ['No rain since last week here in 2%', 'Damn its raining cats and dogs here in 2%']
    ],
    [
        r'how (.*) health(.*)',
        ['I am a computer program, so I am always healthy']
    ],
    [
        r'who (.*) sportsperson ?',
        ['Messi', 'Ronaldo', 'Roony', 'Virat', 'M.S Dhoni', 'Rohit']
    ],
    [
        r'(.*) (sports|game) ?',
        ['I am a very big fan of cricket and football']
    ],
    [
        r'who(.*)movie star ?',
        ['Benedict Cumberbatch']
    ],
    [
        r'I am looking for online course and guides to learn data science. Can you suggest?',
        ['Jarvis_Tech has many great articles with each step explanation with code, so you can explore']
    ],
    [
        r'Quit',
        ['Bye-Bye, take care, seeyou soon :)']
    ],
]

def chat():
    print("Hello i am a chatbot created by Codingal.pvt.lim. for your service -_-")
    chat = Chat(pairs, reflections)
    chat.converse()
#initiate the conversation
if __name__ == "__main__":
    chat()