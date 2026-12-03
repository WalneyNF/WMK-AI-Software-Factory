# WMK AI Software Factory — Fundação 0.1.0-alpha

Desenvolvimento WMK: Walney Moreira Klein. Base: Pi Bot e seus colaboradores (Apache-2.0). Preserve LICENSE, NOTICE e THIRD_PARTY_NOTICES.

Esta etapa acrescenta um laboratório de configuração e planejamento, não altera o motor original nem instala agentes automaticamente. A interface original ainda está em inglês/chinês.

## Windows
Na raiz do clone, execute DIAGNOSTICO-WMK.bat. Execute TESTAR-LOCAL-WMK.bat: ele verifica e instala Node portátil quando necessário e pnpm 12.14.0 localmente em .wmk-tools, sincroniza dependências e inicia Electron. Não altera PATH permanente nem exige ferramentas globais. É necessário internet na primeira instalação e PowerShell disponível. O perfil WMK usa PIBOT_DATA_DIR separado em %LOCALAPPDATA%.

## Primeiro teste
1. Abra Settings > Models & API keys. Para Ollama, use o servidor local e escolha um modelo instalado. Para Groq, procure o provedor ou configure Custom com interface OpenAI-compatible e URL https://api.groq.com/openai/v1. Digite a chave somente na interface original. Save & test.
2. Crie os Bots e grupo segundo equipes.json. O JSON é um catálogo WMK, não um arquivo de importação nativo.
3. Selecione uma pasta de projeto descartável, confirme o plano, revise as permissões e envie uma missão de teste. Não use certificados fiscais, credenciais reais ou produção.
4. Execute TESTAR-WMK.bat para validar o catálogo. Para testar o motor original, execute pnpm check e pnpm verify após instalar dependências.

## Laboratório
Abra roadmap.html na raiz do repositório para ver os módulos e etapas. A próxima fase conecta o catálogo ao motor através dos contratos existentes; não contorna packages/policy nem packages/execution.

## Referências
Timon: orquestração (AGPL; não copiar núcleo). OmniRoute: gateway. Monaco: editor. Open Artifact: SDK. Safe Anything: auditoria. Lot Map: observabilidade. Songe: memória. Todas as integrações dependem de revisão de licença e testes.
