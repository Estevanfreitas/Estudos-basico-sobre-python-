primeiiro_valor = input("Digite um valor: ")
segundo_valor = input("Digite outro valor: ")

if primeiiro_valor > segundo_valor:
    print(f'{primeiiro_valor} é maior que {segundo_valor}.')
elif segundo_valor > primeiiro_valor:
    print(f'{segundo_valor} é maior que {primeiiro_valor}.')
else:
    print("Os valores são iguais.")