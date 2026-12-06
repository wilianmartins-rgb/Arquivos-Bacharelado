import subprocess
import sys
import os

def compilar_tex(arquivo_tex):
    if not os.path.exists(arquivo_tex):
        print(f"Erro: O arquivo '{arquivo_tex}' não foi encontrado.")
        sys.exit(1)

    print(f"Iniciando compilação de '{arquivo_tex}'...")
    
    try:
        # -interaction=nonstopmode impede que o processo trave esperando input do usuário em caso de erro no LaTeX
        resultado = subprocess.run(
            ['pdflatex', '-interaction=nonstopmode', arquivo_tex],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        if resultado.returncode == 0:
            print("Compilação concluída com sucesso! PDF gerado.")
        else:
            print("Aviso: A compilação falhou ou apresentou erros. Últimas linhas do log:")
            # Exibe apenas as últimas 20 linhas do log para não inundar o terminal
            linhas_log = resultado.stdout.splitlines()[-20:]
            print("\n".join(linhas_log))
            
    except FileNotFoundError:
        print("Erro crítico: O comando 'pdflatex' não foi encontrado no sistema.")
        print("Certifique-se de que uma distribuição LaTeX (TeX Live, MiKTeX, etc.) está instalada e configurada na variável PATH.")

if __name__ == "__main__":
    # Verifica se o usuário passou o arquivo como argumento no terminal
    if len(sys.argv) < 2:
        print("Uso correto: python compilar.py <nome_do_arquivo.tex>")
        sys.exit(1)
        
    arquivo = sys.argv[1]
    compilar_tex(arquivo)