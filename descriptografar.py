#0. Importar bibliotecas
#   - cryptography.fernet: Biblioteca para criptografia simétrica
#   - Fernet: Classe para criptografia simétrica
#   - os: Biblioteca para manipulação de arquivos e diretórios
from cryptography.fernet import Fernet
import os

#1. Carregar a chave salva
#   - A função carrega a chave de criptografia salva no arquivo "chave.key"
def carregar_chave():
    return open("chave.key", "rb").read()

#2. Descriptografar um unico arquivo
#   - A função descriptografa um arquivo usando a chave de criptografia fornecida
def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open (arquivo, "rb") as file:
        dados = file.read()
        dados_descriptografados = f.decrypt(dados)
    with open (arquivo, "wb") as file:
        file.write(dados_descriptografados)

#3 . Encontrar arquivos para descriptografar
#   - A função percorre o diretório especificado e retorna uma lista de arquivos que não são o próprio script ou arquivos com a extensão ".key"
def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "descriptografar.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

#4. Execução principal
#   - A função principal executa as etapas do processo de descriptografia: carregar chave, encontrar arquivos e descriptografar arquivos
def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Arquivos descriptografados com sucesso!")    

#5. Execução do script
if __name__ == "__main__":
    main()