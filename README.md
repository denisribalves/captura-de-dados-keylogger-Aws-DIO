# Captura de Dados — Keylogger Lab | DIO

> Laboratório educacional de **simulação de captura de teclas em ambiente controlado**, com foco em análise de comportamento, riscos à privacidade e medidas de defesa.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Security](https://img.shields.io/badge/Focus-Blue%20Team%20%7C%20Awareness-informational)
![Scope](https://img.shields.io/badge/Scope-Local%20lab-only-success)
![License](https://img.shields.io/badge/License-MIT-green)

## Objetivo

Demonstrar, de forma observável e consentida, como um programa pode registrar eventos de teclado **dentro de uma aplicação que o próprio usuário abriu**. O exercício ajuda a compreender:

- por que a captura de entrada representa risco à confidencialidade;
- como reconhecer coleta de dados e geração de arquivos locais;
- quais controles reduzem a exposição;
- como documentar um teste de segurança de maneira ética.

## Limites de segurança

Este projeto é intencionalmente limitado:

- captura somente eventos recebidos pelo campo de texto da própria janela;
- exige que o usuário inicie a aplicação e digite voluntariamente dados fictícios;
- exibe aviso e indicador de execução;
- grava os eventos somente em `output/key_events.txt`;
- não instala hooks globais, não captura teclas de outros programas e não opera em segundo plano;
- não possui persistência, ocultação, evasão, coleta de credenciais ou envio por rede/e-mail.

**Use apenas dados fictícios. Não digite senhas, tokens, dados pessoais ou informações corporativas.** Não use este laboratório em dispositivos ou contas de terceiros.

## Arquitetura

```text
captura-de-dados-keylogger-Aws-DIO/
├── src/
│   └── keylogger_lab.py       # Interface e registro local limitado à janela
├── tests/
│   └── test_keylogger_lab.py # Testes unitários
├── docs/
│   ├── escopo-e-etica.md      # Regras do laboratório e metodologia
│   └── defesa-blue-team.md   # Detecção, prevenção e resposta
├── output/
│   └── .gitkeep               # Diretório para logs locais (não versionar logs)
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Requisitos

- Python 3.10 ou superior.
- Tkinter (normalmente incluído na instalação padrão do Python; em algumas distribuições Linux é um pacote separado).
- Nenhuma biblioteca Python de terceiros.

### Instalar Tkinter no Linux (se necessário)

Debian, Ubuntu, Kali e derivados:

```bash
sudo apt update
sudo apt install python3-tk
```

## Executar

Clone o repositório:

```bash
git clone https://github.com/denisribalves/captura-de-dados-keylogger-Aws-DIO.git
cd captura-de-dados-keylogger-Aws-DIO
```

Execute:

```bash
python3 src/keylogger_lab.py
```

1. Leia o aviso apresentado na janela.
2. Digite somente uma frase fictícia no campo de demonstração.
3. Clique em **Encerrar e salvar** para finalizar o registro.
4. Consulte `output/key_events.txt`.

O arquivo de saída é local e ignorado pelo Git. Ele pode conter o texto digitado no campo de teste; apague-o ao terminar.

## Testes

```bash
python3 -m unittest discover -s tests -v
```

## Roteiro de demonstração DIO

1. Apresente o escopo e as restrições éticas.
2. Inicie a aplicação e mostre o aviso de consentimento.
3. Digite uma mensagem fictícia, por exemplo: `TESTE DIO - entrada fictícia 123`.
4. Finalize pelo botão da interface.
5. Abra `output/key_events.txt` e explique os eventos registrados.
6. Discuta como controles de endpoint, menor privilégio, monitoramento de arquivos e conscientização reduzem o risco.
7. Execute os testes automatizados e registre evidências sem expor dados reais.

## Análise de segurança

Consulte [Escopo e ética](docs/escopo-e-etica.md) e [Defesa Blue Team](docs/defesa-blue-team.md).

## Resultado esperado

Ao concluir, o estudante deverá conseguir explicar o conceito de keylogger, reconhecer o risco de captura indevida de entrada, demonstrar uma simulação restrita e propor controles de prevenção e detecção.

## Autor

Projeto educacional desenvolvido para atividade prática da DIO — Segurança da Informação / Python.

---
**Aviso:** este repositório é para estudo em laboratório autorizado. A implementação não é uma ferramenta de monitoramento de usuários nem deve ser adaptada para coleta não consentida.
