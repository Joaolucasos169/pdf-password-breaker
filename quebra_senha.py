import pikepdf
import time

def descobrir_pin_5_digitos(arquivo_alvo):
    print(f"Iniciando busca de senha de 5 DÍGITOS em: {arquivo_alvo}")
    inicio = time.time()

    # Loop de 0 a 99999 (100 mil combinações)
    for i in range(100000):
        # Garante 5 dígitos. Ex: 5 vira "00005", 123 vira "00123"
        senha = str(i).zfill(5)

        try:
            # Tenta abrir o PDF
            with pikepdf.open(arquivo_alvo, password=senha) as pdf:
                tempo_total = time.time() - inicio
                print("\n" + "="*40)
                print(f"✅ SUCESSO! A SENHA É: {senha}")
                print(f"Tempo levado: {tempo_total:.2f} segundos")
                print("="*40)

                # Salva o arquivo desbloqueado
                nome_saida = "arquivo_desbloqueado.pdf"
                pdf.save(nome_saida)
                print(f"Arquivo salvo como: {nome_saida}")
                return 
                
        except pikepdf.PasswordError:
            # Mostra progresso a cada 5000 tentativas
            if i % 5000 == 0:
                print(f"Testando faixa {senha}...")
                
        except Exception as e:
            print(f"Erro inesperado: {e}")
            break

    print("\nFim. Se não encontrou, a senha não é de 5 números.")

# --- Nome do PDF ---
arquivo_pdf = "nome_pdf.pdf" 

if __name__ == "__main__":
    descobrir_pin_5_digitos(arquivo_pdf)