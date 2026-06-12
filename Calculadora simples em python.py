def calculadora():
    print("=" * 35)
    print("            CALCULADORA")
    print("=" * 35)
    print("Operações: +  -  * /  %  **")
    print("Dica de Porcentagem: Use '*' (Ex: 50% * 50)")
    print("Digite 'sair' para encerrar")
    print("=" * 35)

    while True:
        entrada = input("\nDigite a expressão: ").strip()

        if entrada.lower() == "sair":
            print("Desligando!")
            break

        try:
            permitido = set("0123456789 +-*/.%() ")
            if not all(c in permitido for c in entrada):
                raise ValueError("Caracteres inválidos na expressão.")

            expressao_formatada = entrada.replace("%", "/100")

            resultado = eval(expressao_formatada)
            print(f"  Resultado: {resultado}")

        except ZeroDivisionError:
            print("  Erro: divisão por zero!")
        except Exception as e:
            print(f"  Expressão inválida. Verifique a digitação.")


if __name__ == "__main__":
    calculadora()