# Tkinter Bingo 

**Tkinter Bingo** é um programa em Python que funciona como um aplicativo desktop para gerar cartelas de bingo em formato PDF

![demo-ready-tkinter-bingo](https://github.com/user-attachments/assets/ae5cf849-a6c1-4080-a31d-fa789490d9cc)

## Tabela de Conteúdos

1. [Especificações Técnicas Obrigatórias](#especificações-técnicas-obrigatórias)
2. [Tecnologias utilizadas](#tecnologias-utilizadas)
3. [Principais desafios](#principais-desafios-o-que-aprendi)
4. [Manual de Uso](#manual-de-uso)
5. [Antecedentes](#antecedentes)

## Especificações Técnicas Obrigatórias

O aplicativo deve permitir ao usuário gerar cartelas de bingo em formato PDF, utilizando uma interface gráfica para computador. O usuário pode personalizar o título, o tipo de fonte, a cor da fonte e a cor de fundo dos cabeçalhos das cartelas.


## Tecnologias utilizadas:

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html): conjunto padrão de ferramentas para criação de interfaces gráficas em Python.
- [fpdf2](https://py-pdf.github.io/fpdf2/): biblioteca para geração de arquivos PDF com Python.


## Principais desafios (O que aprendi):

### 🎲 Algoritmo para gerar cartelas de bingo
O primeiro desafio foi compreender e replicar a estrutura de uma cartela de bingo. Para isso, criei a classe *Card*, responsável por gerenciar os dados de cada cartela. Utilizei a biblioteca nativa *random* para gerar números aleatórios dentro dos intervalos válidos de cada coluna, conforme as regras tradicionais do bingo.

### 🗃️ Criação de estrutura para múltiplas cartelas
Em seguida, foi necessário desenvolver uma solução modular para gerar e administrar múltiplas cartelas simultaneamente. Criei então a classe Bingo, que permite gerar um conjunto completo de cartelas a partir da quantidade desejada. Essa classe também oferece um método que facilita a iteração sobre cada cartela individual, promovendo reutilização e organização do código.

### 📄 Geração de arquivo PDF
Utilizei a biblioteca *fpdf2* para gerar o arquivo PDF com as cartelas. Estendi a classe *FPDF* conforme orientações da documentação oficial e encapsulei toda a lógica de geração em uma classe personalizada. Aprendi a trabalhar com o sistema de coordenadas da biblioteca, criando os métodos *print_one_card*, responsável por imprimir uma cartela por vez considerando o espaço disponível na página, e *print_all_cards*, que repete o processo até completar todas as cartelas, salvando o resultado final em disco.

### 🖥️ Criação da interface gráfica do usuário
Para a interface gráfica, utilizei o *Tkinter*, que já vem incluído na instalação padrão do Python. A interface permite ao usuário personalizar o título, fonte e cores das cartelas de forma intuitiva.

Durante o desenvolvimento, aprendi a utilizar diferentes widgets do *Tkinter*, como *Radiobutton, Button, Entry, e Label*. Também explorei o uso de janelas de diálogo, como *colorchooser.askcolor ou messagebox*, e o gerenciador de geometria *grid* para estruturar o layout da interface. Aprendi a trabalhar com variáveis controladas pelo Tkinter, como *StringVar e IntVar*, além de definir validações e associar funções de callback aos eventos dos widgets da interface gráfica.

## Manual de Uso

### Entrar na pasta do repositorio

```shell
cd tkinter-bingo
```
### Criar um ambiente virtual
Você pode usar o gerenciador de ambientes virtuais que preferir. No exemplo a seguir, utilizamos o python-venv, que já vem incluído na instalação padrão do Python, para criar um ambiente virtual chamado venv.

> [!NOTE]
> Em sistemas Linux, pode ser necessário especificar a versão do Python, por exemplo **python3 -m venv venv**, em vez de **python -m venv venv**

### Ativar o ambiente virtual

Para ativar o ambiente virtual em diferentes sistemas operacionais, utilize os seguintes comandos no terminal

<details>
    <summary>Ativar ambiente virtual em Linux ou MacOS</summary>

```bash
source venv/bin/activate
```
</details>

</br>
<details>
    <summary>Ativar ambiente virtual em Windows</summary>

```powershell
.\venv\Scripts\Activate.ps1
```

é possível que o Windows bloqueie a execução do script por motivos de segurança. Nesse caso, será necessário modificar a política de execução do PowerShell.

🛠️ Como resolver?

1. Abra o PowerShell como administrador.

2. Execute o seguinte comando:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

3. Quando for perguntado, confirme digitando S e pressionando Enter.

4. Após isso, você poderá ativar novamente o ambiente virtual com:

```powershell
.\venv\Scripts\Activate.ps1
```

</details>

</br>

### Instalar as dependências

Instale as dependências do projeto utilizando o seguinte comando:

```shell
pip install -r requirements.txt
```

### Excecutar o programa

Após instalar as dependências e ativar o ambiente virtual, execute o programa com:

```shell
python main.py
```

## Antecedentes

Desenvolvi [a primeira versão deste programa](https://github.com/keinermendoza/bingo) para ser executada em linha de comando. Desde o início, porém, já havia a intenção de criar uma interface gráfica para facilitar o uso. A interface atual mantém todos os parâmetros aceitos originalmente na versão para terminal, garantindo compatibilidade e preservando as funcionalidades principais.
