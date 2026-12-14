# Defesa Blue Team — detecção e mitigação de keyloggers

## 1. Risco

Um keylogger é uma categoria de software ou mecanismo capaz de registrar entradas de teclado. Dependendo do contexto, pode expor credenciais, informações pessoais, dados financeiros e conteúdo corporativo.

Este laboratório não reproduz técnicas de captura global ou ocultação. O objetivo é reconhecer o risco e discutir controles defensivos.

## 2. Prevenção

- Mantenha sistema operacional, navegador e aplicações atualizados.
- Utilize EDR/antivírus com proteção em tempo real e políticas contra comportamento suspeito.
- Aplique privilégio mínimo; evite executar aplicações desconhecidas como administrador/root.
- Instale software somente de fontes confiáveis e valide assinatura/origem.
- Utilize MFA resistente a phishing quando disponível.
- Restrinja execução de aplicações e scripts conforme política corporativa.
- Oriente usuários a não inserir credenciais em aplicações desconhecidas.

## 3. Detecção e investigação

Em um endpoint corporativo, a investigação deve correlacionar sinais, não depender de um único indicador:

- processo desconhecido ou execução fora do padrão;
- aplicação criando arquivos de log inesperados;
- alterações não autorizadas em inicialização automática ou agendamentos;
- comportamento de acesso a processos, entrada ou dispositivos incompatível com a função do software;
- conexões de rede inesperadas associadas ao processo;
- alertas do EDR/antivírus e eventos do sistema operacional.

A coleta deve respeitar políticas internas, cadeia de custódia e privacidade. Não encerre processos ou remova artefatos antes de preservar evidências quando houver investigação formal.

## 4. Resposta a incidente

1. Valide o alerta e identifique o ativo e o usuário afetado.
2. Siga o procedimento corporativo para contenção do endpoint.
3. Preserve logs, horários, hashes e evidências relevantes.
4. Determine escopo, persistência e possível exposição de credenciais.
5. Faça erradicação e recuperação por procedimento aprovado.
6. Se houver suspeita de exposição, redefina credenciais a partir de dispositivo confiável e revogue sessões/tokens conforme orientação da equipe responsável.
7. Documente causa raiz, impacto e ações preventivas.

## 5. Relação com o laboratório

Durante a execução, o estudante pode observar:

- criação do arquivo `output/key_events.txt`;
- escrita local realizada pelo processo Python;
- início e encerramento da sessão;
- ausência de comunicação de rede implementada pelo projeto.

A demonstração permite discutir monitoramento de criação de arquivos e comportamento de aplicações, sem executar coleta clandestina.

## 6. Conclusão

A defesa eficaz combina prevenção, telemetria, análise contextual, resposta estruturada e conscientização. Um único controle não garante proteção absoluta.
