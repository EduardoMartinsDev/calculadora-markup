# 📊 Calculadora de Markup

Aplicação desktop desenvolvida em **Python** para ajudar empreendedores a entenderem a diferença entre **markup** e **margem de lucro** — uma confusão extremamente comum no mundo dos negócios que pode levar a precificações erradas e prejuízos.

---

## 💡 Motivação

Muitos empreendedores acreditam que aplicar 30% de markup é o mesmo que ter 30% de lucro. **Não é.**

| Conceito | Incide sobre | Exemplo (custo R$ 100) |
|---|---|---|
| **Markup 30%** | Custo do produto | Preço de venda = R$ 130,00 |
| **Margem 30%** | Preço de venda | Preço de venda = R$ 142,86 |

Criei esta ferramenta para que meus amigos empreendedores possam calcular seus preços com segurança, sem depender de planilhas complicadas.

---

## ✨ Funcionalidades

- **Calcular preço de venda** a partir do custo + markup %
- **Descobrir o markup aplicado** entre dois preços
- **Calcular pelo lucro desejado** (margem de lucro %)
- Exibe também o **markup equivalente** ao calcular pela margem
- **Histórico** de todos os cálculos da sessão
- Aceita valores com **vírgula ou ponto** como separador decimal
- Tecla **Enter** para calcular rapidamente
- Botão para **copiar resultado** para a área de transferência

---

## 🖥️ Interface

Interface moderna com tema escuro, desenvolvida com **CustomTkinter**.

---

## 🛠️ Tecnologias utilizadas

- **Python 3.13**
- **CustomTkinter** — interface gráfica moderna
- **Tkinter** — base da GUI
- **Pillow** — geração do ícone personalizado
- **PyInstaller** — empacotamento em executável `.exe`

---

## 🚀 Como instalar (Windows)

### Opção 1 — Executável pronto (sem precisar de Python)

1. Vá até a aba [Releases](../../releases) e baixe o arquivo `Calculadora.Markup.Instalador.zip`
2. Extraia o `.zip`
3. Dê duplo clique em `instalar.bat`
4. Aceite a permissão de administrador
5. Pronto — atalho criado na Área de Trabalho e no Menu Iniciar

### Opção 2 — Rodar pelo código-fonte

```bash
# Clone o repositório
git clone https://github.com/EduardoMartinsDev/calculadora-markup.git
cd calculadora-markup

# Instale as dependências
pip install -r requirements.txt

# Execute
python calculator_gui.py
```

### Opção 3 — Gerar o executável você mesmo

```bash
pip install -r requirements.txt
pip install pyinstaller

# Gera o ícone
python gerar_icone.py

# Gera o .exe
build.bat
```

---

## 📁 Estrutura do projeto

```
calculadora-markup/
├── calculator_gui.py   # Aplicação principal
├── gerar_icone.py      # Script para gerar o ícone .ico
├── requirements.txt    # Dependências Python
├── build.bat           # Script para gerar o executável
└── README.md
```

---

## 📚 Conceitos explicados no app

### Markup
> Percentual aplicado **sobre o custo** para chegar ao preço de venda.
>
> `Preço de venda = Custo × (1 + Markup / 100)`

### Margem de Lucro
> Percentual do lucro em relação ao **preço de venda**.
>
> `Preço de venda = Custo / (1 - Margem / 100)`

### Por que isso importa?
Um produto que custa R$ 100 vendido com **markup de 30%** sai por R$ 130 — mas a **margem de lucro real é 23,08%**, não 30%. Precificar usando o conceito errado pode comprometer a saúde financeira do negócio.

---

## 👨‍💻 Autor

**Eduardo Martins**
[github.com/EduardoMartinsDev](https://github.com/EduardoMartinsDev)
