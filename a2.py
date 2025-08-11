class india():
    def capital(self):
        print("New Delhi is the capital of India")
    def language(self):
        print("Hindi is the most widely spoken language of India")
    def type(self):
        print("India is a developing country")
    
class usa():
    def capital(self):
        print("Washington DC is the capital of the United States")
    def language(self):
        print("English is the most widely spoken language of the United States")
    def type(self):
        print("The United States is a developed country")

objind = india()
objusa = usa()

for country in (objind, objusa):
    country.capital()
    country.language()
    country.type()
    