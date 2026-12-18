
GREETINGS = {
    "english": "Welcome",
    "czech": "Vitejte",
    "danish": "Velkomst",
    "dutch": "Welkom",
    "estonian": "Tere tulemast",
    "finnish": "Tervetuloa",
    "flemish": "Welgekomen",
    "french": "Bienvenue",
    "german": "Willkommen",
    "irish": "Failte",
    "italian": "Benvenuto",
    "latvian": "Gaidits",
    "lithuanian": "Laukiamas",
    "polish": "Witamy",
    "spanish": "Bienvenido",
    "swedish": "Valkommen",
    "japan": "dozzo",
}


def greet(language: str) -> str:
    if not isinstance(language, str):
        return "Welcome"
    return GREETINGS.get(language.lower(), "Welcome")



print(greet("english"))    
print(greet("dutch"))     
print(greet("IP_ADDRESS_INVALID"))  
print(greet("japan"))         