def cifrar_cesar(mensagem: str, deslocamento: int):
    resultado = []
    for char in mensagem:
        if not char.isalpha():
            continue
        char_upper = char.upper()
        code = ord(char_upper) + deslocamento
        # Trata wraparound (Z -> A ou A -> Z)
        if deslocamento > 0:
            if code > ord('Z'):
                code -= 26
        else:
            if code < ord('A'):
                code += 26
        resultado.append(chr(code))
    return ''.join(resultado)

def mostrar_menu() -> None:
    """Exibe o menu de opções"""
    print("\n=== Cifra de César ===")
    print("1. Criptografar mensagem")
    print("2. Descriptografar mensagem")
    print("3. Sair")

def main():
    while True:
        mostrar_menu()
        opcao = input("\nEscolha uma opção (1-3): ").strip()
        
        if opcao == '1':
            mensagem = input("Digite a mensagem para criptografar: ")
            mensagem_criptografada = cifrar_cesar(mensagem, 1)
            print(f"\nMensagem criptografada: {mensagem_criptografada}")
        
        elif opcao == '2':
            mensagem = input("Digite a mensagem para descriptografar: ")
            mensagem_descriptografada = cifrar_cesar(mensagem, -1)
            print(f"\nMensagem descriptografada: {mensagem_descriptografada}")
        
        elif opcao == '3':
            print("Saindo do programa...")
            break
        
        else:
            print("Opção inválida! Escolha 1, 2 ou 3.")

if __name__ == "__main__":
    main()
