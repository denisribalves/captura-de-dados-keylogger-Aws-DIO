# Escopo, autorização e ética

## Objetivo técnico

Observar o fluxo de eventos de teclado recebido por um componente de interface e registrar uma trilha local para fins didáticos. A atividade simula, em escala reduzida, o risco de um software que coleta entradas do usuário.

## Limites implementados

| Controle | Implementação |
|---|---|
| Escopo de captura | Um widget de texto pertencente à aplicação |
| Início | Ação explícita do usuário no botão |
| Encerramento | Ação explícita do usuário ou fechamento confirmado |
| Armazenamento | Arquivo texto em `output/` |
| Comunicação externa | Não implementada |
| Execução oculta | Não implementada |
| Persistência no sistema | Não implementada |
| Captura global | Não implementada |

## Procedimento de laboratório

1. Utilize uma máquina própria ou VM descartável.
2. Revise o código antes de executar.
3. Não use credenciais reais nem dados pessoais.
4. Digite uma frase de teste inventada.
5. Encerre a sessão pelo botão da interface.
6. Analise o arquivo local e remova-o ao final.
7. Registre evidências sem incluir informações sensíveis.

## Critérios de autorização

Testes de segurança devem possuir autorização explícita, escopo definido, finalidade legítima e ambiente controlado. Acesso a dispositivos, contas ou dados de terceiros sem autorização não faz parte deste exercício.

## Questões para o relatório

- Qual evento da interface é observado?
- Onde o dado é armazenado?
- Que evidência permite identificar a atividade?
- Quais dados seriam expostos se o usuário digitasse informações sensíveis?
- Quais controles de endpoint e conscientização reduziriam o risco?
