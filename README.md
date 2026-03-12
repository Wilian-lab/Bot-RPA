# Bot-RPA — Automação de Cadastro em Massa

Bot de automação desenvolvido em Python com Selenium para cadastro automatizado de clientes em formulários web. O projeto foi criado para estudo de RPA (Robotic Process Automation) e demonstração prática de como automatizar tarefas repetitivas.

---

## O que o bot faz

Lê uma planilha Excel com dados de clientes e preenche automaticamente o formulário disponível em:

**https://practice-automation.com/form-fields/**

Para cada cliente na planilha, o bot preenche os seguintes campos:

- Nome completo
- E-mail
- Telefone
- Senha
- Bebida favorita (checkbox)
- Cor favorita (radio button)
- Se gosta de automação (dropdown)

---

## Por que automatizar?

Essa é uma pergunta válida, especialmente para quem está começando. A resposta mais direta é: tempo.

Preenchendo manualmente, um humano leva em média 40 a 50 segundos por cadastro, considerando abrir o formulário, digitar todos os campos, conferir e enviar. O bot faz o mesmo em cerca de 2.5 segundos.

|                    | Humano            | Bot           |
| ------------------ | ----------------- | ------------- |
| Tempo por cadastro | ~45 segundos      | ~2.5 segundos |
| 2.000 cadastros    | ~25 horas         | ~83 minutos   |
| Erros de digitação | Ocasionais        | Nenhum        |
| Disponibilidade    | Horário comercial | 24 horas      |

Com 2.000 registros, a diferença entre fazer manualmente e usar o bot é de quase um dia inteiro de trabalho. Fora o cansaço e os erros que naturalmente aparecem em tarefas repetitivas.

---

## Estrutura do projeto

```
Bot-RPA/
├── src/
│   └── main.py
├── data/
│   └── clientes_fake_2000_linhas.xlsx
├── .gitignore
├── requirements.txt
└── README.md
```

Os dados da planilha são inteiramente fictícios, gerados apenas para fins de teste. Nenhum dado real foi utilizado. A planilha está no repositório justamente por isso — não há nenhum problema em compartilhá-la.

---

## Como rodar

Antes de tudo, certifique-se de ter Python 3.12 e Google Chrome instalados.

Clone o repositório e entre na pasta:

```bash
git clone https://github.com/seu-usuario/Bot-RPA.git
cd Bot-RPA
```

Crie o ambiente virtual e ative:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o bot:

```bash
python src/main.py
```

---

## Exemplo de saída no terminal

2026-03-12 15:03:10 - INFO - Total de clientes: 2000
2026-03-12 15:03:11 - INFO - [1/2000] Processando: Ana Silva
2026-03-12 15:03:13 - INFO - Cadastrado: Ana Silva
2026-03-12 15:03:14 - INFO - [2/2000] Processando: Carlos Souza
...
2026-03-12 15:04:24 - INFO - Tempo total para cadastrar 49 clientes: 72.50 segundos
2026-03-12 15:04:24 - INFO - Concluido! Sucesso: 49 | Erros: 0

Concluído! Sucesso: 2000 | Erros: 0

2026-03-1219:35:31,875 - INFO - Tempo total para cadastrar 2000 clientes: 5098.94 segundos

Teste completo executado com 2000 registros.

Resultado:

Sucesso: 2000
Erros: 0
Tempo total: 5098 segundos (~1h25)

Tempo médio por cadastro: ~2.5 segundos

Comparação entre preenchimento manual e automação:

| Método | Tempo     |
| ------ | --------- |
| Humano | ~25 horas |
| Bot    | ~1h25     |

A automação executa aproximadamente

**18x mais rápido**

, eliminando erros humanos e permitindo execução contínua.

---

## Detalhes técnicos

O bot usa `WebDriverWait` para aguardar os elementos carregarem antes de interagir, o que o torna mais estável do que soluções baseadas em `time.sleep` fixo. Ainda há um pequeno delay de 1 segundo entre cadastros para não sobrecarregar o servidor durante os testes.

Em caso de erro em um cliente específico, o bot registra o problema no log e segue para o próximo sem interromper a execução. Ao final, ou ao cancelar com Ctrl+C, o tempo total e a quantidade real processada são exibidos.

---

## Tecnologias

- Python 3.12
- Selenium 4
- Pandas
- ChromeDriver (gerenciado automaticamente pelo Selenium)

---

## Observações finais

O projeto foi desenvolvido para fins educacionais. O formulário usado nos testes é um ambiente público criado especificamente para prática de automação, disponível em https://practice-automation.com/form-fields/.
