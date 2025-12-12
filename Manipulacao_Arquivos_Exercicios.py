print("\n* Manipulação Arquivos - Exercícios *")

input("\n 1. Escreva e Leia um Arquivo de Texto Simples")
#	* Crie um arquivo '.txt'
#	* Escreva o texto "Python é divertido!" nele
#	* Em seguida, leia o conteúdo e imprima-o
#		>  Use pathlib.Path.write_text() e .read_text()

from pathlib import Path
# Apontando o local
local_arq = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / "arqexerc1.txt"
# Criando o arquivo
local_arq.write_text("\nPrimeiro conteúdo do arquivo.\nPython é divertido!")
# Inserindo conteúdo arquivo na variável para imprimir na tela
ler_arq = local_arq.read_text()

# verificando se o arquivo existe
if local_arq.exists():
	print("	O arquivo existe! Segue seu conteúdo...")
	print(ler_arq,"\n\n ..fim do conteúdo.") # imprimi conteúdo na tela
else:
	print("Arquivo não existe!")


input("\n 2. Verifique se um Arquivo Existe e Leia-o")
#	* Peça ao usuário para inserir um nome de arquivo
#	* Verifique se o arquivo existe
#	* Se existir, imprima seu conteúdo
#	* Caso contrário, imprima "Arquivo não encontrado."
#		>  Use 'Path.exists()'
#		>  Pratique entrada/saída com arquivos

from pathlib import Path
# Solicitando nome do arquivo
arq_usuario = input("Digite o nome do arquivo: ")
# Apontando o local
local_arq_usuario = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / arq_usuario
# verificando se o arquivo existe
if local_arq_usuario.exists():
	print("	O arquivo existe! Segue seu conteúdo...")
	# Inserindo conteúdo arquivo na variável para imprimir na tela
	ler_arq_usuario = local_arq_usuario.read_text()
	print(ler_arq_usuario,"\n\n ..fim do conteúdo.") # imprimi conteúdo na tela
else:
	print("Arquivo não existe!")


input("\n 3. Anexar Log Acesso No Arquivo")
#	* Crie ou abra um arquivo com extensão '.txt'
#	* Adicione uma linha com a data e hora atuais (use 'datetime.datetime.now()')
#	* Cada vez que você executar o script, uma nova linha com registro de data e hora deverá ser adicionada.
#		> Use open(".txt", "a") ou Path.open(mode="a")
from pathlib import Path
from datetime import datetime
# Apontando o local
local_arq3 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / "arqexerc3.txt"
# Atribuíndo Data Atual e formando para "string"
agora = datetime.now()
arqexerc3 = agora.strftime("%Y-%m-%d %H:%M:%S")
# Criando o arquivo
with local_arq3.open(mode='a', encoding='utf-8') as f:
	f.write("\n")
	f.write(arqexerc3)
# Inserindo conteúdo arquivo na variável para imprimir na tela
ler_arq3 = local_arq3.read_text()

# verificando se o arquivo existe
if local_arq3.exists():
	print(ler_arq3) # imprimi conteúdo na tela
else:
	print("Arquivo não existe!")


input("\n 4. Crie um Diretório e Salve um Arquivo")
#	* Verifique se existe uma pasta chamada 'reports/' — caso contrário, crie-a.
#	* Dentro dela, crie um arquivo 'summary.txt' que contenha "Relatório de Resumo: OK"
#		> Use 'Path("reports").mkdir(exist_ok=True)'
from pathlib import Path
# Criando Pasta
# Apontando o local
local_pasta4 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos") / "Reports"
local_pasta4.mkdir(exist_ok=True) # Cria a pasta caso não exista
# Criando o arquivo
# Apontando o local
local_arq4 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/Reports") / "summary.txt"
# Escrevendo no arquivo
local_arq4.write_text("\nRelatório de Resumo: OK")
# Inserindo arquivo na variável para imprimir na tela
ler_arq4 = local_arq4.read_text()
# imprimi conteúdo na tela
print(ler_arq4,"\n\n ..fim do conteúdo.")


input("\n5. Ler um Arquivo Linha por Linha")
#	* Ler um arquivo com várias linhas ('.txt') linha por linha
#	* Conte e imprima o número de linhas
#	* Imprima também cada linha com um número de linha ('Linha 1: ...')
#		> Use '.readlines()' ou um loop 'for line in file:'
from pathlib import Path
# Apontando o local
local_arq5 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / "arqexerc5.txt"
# Inserindo arquivo na variável
ler_arq5 = local_arq5.read_text()
# Imprima cada linha com um número de linha
with open("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises/arqexerc5.txt", "r") as file:
    for i, line in enumerate(file, start=1):
        print(f"Line {i}: {line.rstrip()}")


input("\n6. Copiar conteúdo de um arquivo para outro")
#	* Ler conteúdo de 'source.txt'
#	* Gravar o mesmo conteúdo em 'backup.txt'
#	* Se 'backup.txt' existir, sobrescrevê-lo
#		> Use '.read_text()' + '.write_text()' ou manualmente com 'open()'
from pathlib import Path
# Apontando o local
local_arq6 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / "arqexerc6.txt"
bkplocal_arq6 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / "bkparqexerc6.txt"
# Verificando se o arquivo existe
if local_arq6.exists():
	ler_arq6 = local_arq6.read_text() # Inserindo arquivo na variável
	bkplocal_arq6.write_text(ler_arq6) # Efetuando a copia do arquivo
	print("Arquivo copiado para 'bkparqexerc6.txt'")
else:
	print("Local ou arquivo não encontrado")


input("\n7. Encontrar todos os arquivos '.txt' em uma pasta")
#	* Em uma determinada pasta ('documents/'), encontrar todos os arquivos '.txt'
#	* Exibir o nome de cada arquivo
#	* Contar quantos arquivos '.txt' foram encontrados
#		> Use 'Path("documents").glob("*.txt")'
from pathlib import Path
# Apontando o local
local_arq7 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises")
# Localizar arquivos
if local_arq7.exists(): # Verifica se o caminho existe
	txt_files = list(local_arq7.glob("*.txt")) # Verifica se há arquivos '.txt'
	for arquivo in txt_files:
		print("Localizado:", arquivo.name)
	print(f"Total arquivos '.txt': {len(txt_files)}")
else:
	print("Pasta não encontrada.")


input("\n8. Contagem de palavras de um arquivo")
#	* Leia um arquivo 'article.txt'
#	* Contagem:
#		* Número de palavras
#		* Número de caracteres
#		* Número de linhas
#		* Imprima um relatório
#			> Use 'split()', 'len()' e 'for line in file'
from pathlib import Path
# Apontando o local
local_arq8 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / "arqexerc8.txt"
if local_arq8.exists(): # Verifica se o arquivo existe
	texto = local_arq8.read_text() # Ler conteúdo arquivo
	palavras = texto.split() # Separa as palavras
	linhas = texto.splitlines() # Separa as linhas

	print("Caracteres:", len(texto))
	print("Palavras:", len(palavras))
	print("Linhas:", len(linhas))
else:
	print("'arqexerc8.txt' não foi encontrado.")


input("\n9. Limpar um arquivo removendo linhas em branco")
#	* Leia um arquivo 'old.txt'
#	* Remova todas linhas em branco
#	* Grave o conteúdo limpo em 'new.txt'
from pathlib import Path
# Apontando o local
local_arq9 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / "arqexerc9.txt"
newlocal_arq9 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises") / "arqexerc9_new.txt"
if local_arq9.exists():  # verifica se o local existe
	ler_arq9 = local_arq9.read_text().splitlines() # ler o arquivo sem quebra de linhas
	ler_arq9_new = [linha for linha in ler_arq9 if linha.strip() != ""]  # Limpas as linhas em branco
	newlocal_arq9.write_text("\n".join(ler_arq9_new))  # Escreve o conteúdo limpo em um novo arquivo
	print("Linhas em branco removidas. Saída salva em 'arqexerc9_new.txt'") # Confirmar sucesso
else:
	print("Arquivo não encontrado.")


input("\n10. Renomear todos os arquivos '.log' em uma pasta")
#	* Dentro de uma pasta 'logs/', encontre todos os arquivos '.log'
#	* Renomeie cada um para adicionar '_backup' no final, como:
#	* 'error.log' → 'error_backup.log'
#		> Use '.rename()' com 'Path.stem' e 'Path.suffix'
from pathlib import Path
# Apontando o local
local_arq10 = Path("C:/Users/A695805/Documents/Learning/Python_Learning/Python-Learning-Intermediario-ManipulacaoArquivos/FilesUsedExercises")
if local_arq10.exists():  # verifica se o local existe
	arq_log = list(local_arq10.glob("*.log")) # localizar todos os arquivos '.log'
	for arq_logs in arq_log:    # percorre cada arquivo '.log'
		# Cria um novo nome de arquivo com '_backup' antes da extensão
		new_nome = arq_logs.with_name(arq_logs.stem + "_backup" + arq_logs.suffix)
		arq_logs.rename(new_nome)  # renomeia o arquivo
		print(f"Renomeado: {arq_logs.name} -> {new_nome.name}")  # imprime o resultado das mudanças
else:
	print("Pasta não encontrada")
