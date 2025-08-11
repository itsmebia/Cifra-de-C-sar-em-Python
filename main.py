mensagem = input("Digite sua mensagem: ")
cipher = ''
for char in mensagem:
    if not char.isalpha(): # Desconsidera caracteres especiais ou espaços em branco
        continue
    char = char.upper()
    code = ord(char) + 1
    if code > ord('Z'):
        code = ord('A')
    cipher += chr(code)

print(f"Mensagem Criptografada: {cipher}")
