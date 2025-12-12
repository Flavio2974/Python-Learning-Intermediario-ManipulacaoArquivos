print("\n* Manipulação de Arquivos *")
#	- Leitura/Escrita de arquivos de texto ('open', 'read', 'write', 'with')
#	- Trabalhando com caminhos de arquivo ('os', 'pathlib')

# Aprender a manipular arquivos em Python é uma habilidade crucial para muitas tarefas.
#	- processamento de dados;
#	- registro, automação, etc.

* Manipulação de Arquivos *
	- Leitura/Escrita de arquivos de texto ('open', 'read', 'write', 'with')
	- Trabalhando com caminhos de arquivo ('os', 'pathlib')

# Aprender a manipular arquivos em Python é uma habilidade crucial para muitas tarefas.
#	- processamento de dados;
#	- registro, automação, etc.

# 1. Leitura/Escrita de Arquivos de Texto
#	O Python possui funções integradas para trabalhar com arquivos usando a função 'open()'.

	# A. Abrindo Arquivos
file = open("example.txt", "r") # "r" para leitura

	# Modos:
	"r" – Leitura (padrão)
	"w" – Escrita (sobrescreve o arquivo)
	"a" – Anexação
	"x" – Criação (falha se o arquivo existir)
	"b" – Modo binário
	"t" – Modo texto (padrão)
	
	# B. Lendo Arquivos
file = open("example.txt", "r")
content = file.read() # Lê o arquivo inteiro
# content = file.readline() # Lê uma linha
# content = file.readlines() # Lê todas as linhas em uma lista
file.close()
print(content)

# Mas é melhor usar a instrução 'with' para *automaticamente feche* o arquivo:
with open("example.txt", "r") como arquivo:
	content = file.read()
	print(content)

	# C. Escrevendo em Arquivos
with open("example.txt", "w") como arquivo:
	file.write("Olá, mundo!")

# Se o arquivo existir, "w" o *sobrescreverá*. Para *acrescentar*, use "a":
with open("example.txt", "a") como arquivo:
	file.write("\nAdicionando uma nova linha.")

# 2. Trabalhando com Caminhos de Arquivo
#	O Python oferece duas maneiras principais de lidar com caminhos de arquivo: o antigo módulo 'os' e o moderno 'pathlib'.

#	A. Usando o módulo 'os'
import os
# Una caminhos com segurança
file_path = os.path.join("pasta", "exemplo.txt")

# Verifique se um arquivo existe
if os.path.exists(file_path):
	print("Arquivo encontrado!")

# Obtenha o diretório de trabalho atual
cwd = os.getcwd()
print("Diretório atual:", cwd)

#	B. Usando 'pathlib' (Recomendado para novos códigos)
from pathlib import Path

# Defina um caminho
file_path = Path("pasta") / "exemplo.txt"

# Verifique se ele existe
if file_path.exists():
	print("Arquivo existente:", file_path)

# Lendo com pathlib
content = file_path.read_text()
print(content)

# Escrevendo com pathlib
file_path.write_text("Escrevendo usando pathlib!")


#  Resumo

| Tarefa 					| 'open' | 'with' | 'os' | 'pathlib'|
| --------------------- 	| ------ | ------ | ---- | ---------|
| Leitura 					| sim 	 | sim 	  | – 	 | sim 		|
| Escrita 					| sim 	 | sim 	  | – 	 | sim 		|
| Fechando Automaticamente 	| não 	 | sim 	  | – 	 | sim 		|
| Manipulação de Caminho 	| – 	 | – 	  | sim	 | sim 		|

#'open("example.txt", "r")' cria o arquivo?
	# Não cria o arquivo. Se o arquivo não existir, você receberá um erro como:
	# FileNotFoundError: [Errno 2] Nenhum arquivo ou diretório: 'example.txt'
	# Isso ocorre porque você está abrindo o arquivo em modo de leitura ("r") e o Python espera que o arquivo já exista.

# Se você quiser criar um arquivo:
#	Você deve usar:
	# "w" – write (cria o arquivo se ele não existir)
	# "a" – append (também cria se não for encontrado)
	# "x" – criação exclusiva (falha se o arquivo *existir*)

# Isso criará o arquivo se ele não existir
with open("example.txt", "w") as f:
	f.write("Este arquivo foi criado.")

# Você precisa passar o caminho do arquivo
	# Se o arquivo não estiver na mesma pasta do seu script Python, você deve passar o caminho completo ou relativo.
		# Exemplo 1: O arquivo está na mesma pasta
			# with open("example.txt", "r") as f:
				# print(f.read())
		# Exemplo 2: O arquivo está em uma subpasta
			# with open("data/example.txt", "r") as f:
				# print(f.read())

		# Exemplo 3: Caminho completo (caminho absoluto)
			# with open("C:/Usuários/SeuNome/Documentos/example.txt", "r") as f:
				# print(f.read())

# Dica: Usando 'pathlib' para um tratamento de caminhos mais limpo
from pathlib import Path

# Uma maneira mais segura e independente de plataforma de criar caminhos
file_path = Path("data") / "example.txt"

# Verifique se existe antes de ler
if file_path.exists():
	content = file_path.read_text()
	print(content)
else:
	print("Arquivo não encontrado.")

# Usando 'pathlib.Path', você não tem um método 'append_text()' direto.
# Mas você pode anexar conteúdo a um arquivo existente abrindo-o no modo de anexação ('a')
# usando o método padrão 'open()' e, em seguida, escrevendo nele.
from pathlib import Path
local_arq = Path("example.txt")
# Anexar conteúdo ao arquivo existente
with local_arq.open(mode='a', encoding='utf-8') as f:
    f.write("Este é o novo conteúdo a ser anexado.\n")
#	* O modo 'a' abre o arquivo para anexação.
#	* Se o arquivo não existir, ele será criado.
#	* Você também pode usar 'a+' se quiser ler e anexar.

# Resumo

| Situação 										| O que você precisa fazer 						|
| ------------------------ 						| --------------------------------------------  |
| O arquivo não existe 							| Use o modo "w", "a" ou "x" para criá-lo 		|
| O arquivo está em uma subpasta 				| Passe o caminho relativo ou absoluto			|
| Deseja um tratamento de caminho mais seguro 	| Use 'pathlib' ou 'os.path' 					|

file_path = Path("data") / "example.txt"
	Você não está criando nada ainda — está apenas criando um objeto de caminho que aponta para 'data/example.txt'.
	Então, para onde "data" está apontando?
	Depende do seu diretório de trabalho atual — geralmente onde seu script Python está sendo executado.
	 Exemplo: Seu script está em: C:/Usuários/Você/Documentos/meu_script.py
		Então: Caminho("dados") / "exemplo.txt"
		refere-se a: C:/Usuários/Você/Documentos/dados/exemplo.txt

	Portanto, "dados" será criado como uma subpasta do seu diretório atual — não na raiz como 'C:/dados'.
	Isso aponta para uma subpasta 'data' (relativa ao seu script) e um arquivo dentro dela chamado 'example.txt'.

Mas! Isso não cria a pasta. Você precisa certificar-se de que a pasta existe, assim:
from pathlib import Path

# Crie uma pasta se ela não existir
Path("data").mkdir(exist_ok=True)

# Agora crie o caminho do arquivo dentro dela
file_path = Path("data") / "example.txt"
file_path.write_text("Olá da subpasta!")

# Se quiser usar um caminho completo/absoluto
	Você pode fazer: file_path = Path("C:/myfiles/data") / "example.txt"
	Isso apontará exatamente para: C:/myfiles/data/example.txt

#  Resumo

| Seu Código 					| O Que Ele Faz 										|
| --------------------------- 	| --------------------------------------------------- 	|
| 'Path("data")' 				| Aponta para './data' (subpasta no diretório atual) 	|
| 'Path("C:/data")' 			| Aponta para a pasta absoluta 'C:/data' 				|
| Apenas 'Path("data")' 		| Não cria pasta — apenas define o caminho 				|
| Use '.mkdir(exist_ok=True)' 	| Para realmente criar a pasta 							|

** OBSERVAÇÃO IMPORTANTE **

	"pathlib" é atualmente a maneira recomendada e mais moderna de lidar com manipulação de arquivos e caminhos em Python.

# "pathlib' vs 'os.path' e 'open'

| Recurso 						| 'pathlib' 									| 'os' / 'os.path' + 'open()' 		|
| -------------------- 			| ------------------------------------------ 	| --------------------------- 		|
| Introduzido em 				| Python 3.4+ 									| Legado (Python 2.x+) 				|
| Criação de caminhos 			|  Orientado a objetos 							| não Manipulação manual de strings |
| Multiplataforma 				|  Sim 											|  Sim, mas mais confuso 			|
| Leitura/gravação de arquivos 	|  Integrado (`read_text()`, `write_text()`)	| não Use `open()` separadamente 	|
| Operações de diretório 		|  (`mkdir()`, `rmdir()`, `glob()`) 			| sim (via `os`) 					|
| Legibilidade 					|  Sintaxe limpa 								| não Detalhado e sujeito a erros 	|

# Por que 'pathlib' é melhor (na maioria dos casos)

# 1. Sintaxe mais limpa
# pathlib
file = Path("dados") / "exemplo.txt"
texto = file.read_text()

vs.

# os + open
import os
file = os.path.join("dados", "exemplo.txt")
com open(file, "r") como f:
texto = f.read()

# 2. Métodos de arquivo integrados
	Você não precisa chamar 'open()' — basta usar:
file.read_text()
file.write_text("Olá!")

ou binário:

file.read_bytes()
file.write_bytes(b"Some bytes")

# 3. Construção de caminho encadeável e intuitiva
base = Path("logs")
file = base / "2025" / "october" / "log.txt"
	Sem 'os.path.join(os.path.join(...))' bagunçado.

# 4. Verificações de arquivo fáceis
file.exists()
file.is_file()
file.is_dir()

# Quando você ainda pode usar 'os'?
	* Para variáveis ​​de ambiente: `os.environ`
	* Para manipulação de arquivos de baixo nível (por exemplo, permissões, descritores de arquivo)
	* Quando você estiver trabalhando com código antigo ou bibliotecas que ainda esperam caminhos `str` em vez de objetos `Path`

Mesmo assim, você pode converter um objeto `Path` em uma string facilmente:
str(file_path)

# Recomendação
	Para todas bases de código modernas do Python 3.6+**, você deve:
	* Usar 'pathlib' para todas manipulações de caminhos de arquivo/diretório
	* Usar seus '.read_text()', '.write_text()', etc., quando possível
	* Usar 'open()' somente quando precisar de um controle mais preciso (por exemplo, modos como 'rb', buffering, codificação)