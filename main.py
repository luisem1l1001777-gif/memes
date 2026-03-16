meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso","¡¡¡¡¡¡67!!!!":"un meme muy xd de basketball"
            }
print("estas son las palabras que puedes consultar",meme_dict.keys)
word = input("Que palabra quieres conocer")
    
if word in  meme_dict.keys():
    
     print(meme_dict[word])
else:
    print("esta  palabra no esta")
