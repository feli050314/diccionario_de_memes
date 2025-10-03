meme_dict = {
            "CRINGE": "algo excepcionalmente raro o embarazoso",
            "LOL": "una respuesta común a algo gracioso",
            "XD": "una forma de expresar risa"
            }
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
word = word.upper()

if word in meme_dict.keys():
    print("Lo que significa es", meme_dict[word], ".")
else:
    print("Lo siento, aún esa palabra no está aquí.")
