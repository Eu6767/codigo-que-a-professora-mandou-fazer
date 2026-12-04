meme_dict = {
    "PPRT": "Papo reto",
    "BBT": "Biblioteca",
    "MLK": "Muleke",
}

word = input("Digite uma palavra moderna que você não entende (escreva toda a palavra em letras maiúsculas)")

if word in meme_dict.keys():
    print("O significado de " + word + " é: " + meme_dict [word])

else:
    print("Não sei oque isso significa")
