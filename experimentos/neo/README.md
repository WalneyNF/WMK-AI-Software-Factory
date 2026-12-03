# WMK GENESIS — NEO 0.3
Créditos WMK: Walney Moreira Klein.

Execute INICIAR.bat. Python 3.11+, biblioteca padrão; sem GPU, sem Electron. Opcionalmente selecione Ollama local. O servidor escuta apenas 127.0.0.1 em porta aleatória.

## Experimentos
1. Ensine "engrenagem" e sua definição. Pergunte "O que é uma engrenagem?". Feche e reabra: a memória permanece em data/memory.sqlite3. Corrija ou exclua pelo painel. Exporte JSON. WMK_NEO_DATA permite mudar o diretório.
2. Personalize nome e cor durante a sessão. Use voz do navegador se disponível; microfone por clique e revisão antes de envio. Serviços de voz do navegador podem ser remotos; não há escuta contínua.
3. Treine Q-learning em grade 5x5. Compare 1, 20, 200 e 1000 episódios. Observe sucessos e rota final. O treinamento recomeça do zero a cada clique. Q(s,a) recebe atualização alpha*(r+gamma*max Q(s',a')-Q(s,a)), sem valor futuro em estado terminal. Exploração epsilon-greedy, sementes fixas para repetibilidade. Não é aprendizado de linguagem.
4. Ollama opcional responde perguntas livres sem histórico nem ferramentas nesta versão; consultas de memória exatas têm precedência. Não salva respostas geradas automaticamente.

## Roadmap
Corpo 3D articulado, Vosk/Piper offline, openWakeWord opcional com modelo em português validado, microfone sintético, editor de Blueprints, ferramentas de arquivos com aprovação, memória contextual, ambiente virtual e aprendizado por demonstração. A biblioteca openWakeWord fornece detecção de palavra de ativação, não transcrição; modelos pré-treinados não garantem reconhecer NEO em português. Não instalar automaticamente.

## Referências
- https://github.com/WalneyNF/openWakeWord
- https://github.com/WalneyNF/vosk-api
- https://github.com/WalneyNF/piper1-gpl
- https://github.com/WalneyNF/whisper.cpp

NEO é software, não possui consciência ou sentimentos reais. Não exige atenção diária e não substitui relações humanas. Sem acesso arbitrário ao computador.

## Research Browser 0.2
Pesquise por assunto na Wikipédia em português ou inglês, usando a API Action MediaWiki. Até cinco introduções em texto simples, com link original e data UTC. Use Revisar para ensinar e clique Ensinar / corrigir para aprovar. A migração SQLite preserva registros existentes e acrescenta fonte e data. O robô recupera a informação por assunto; não verifica sua verdade nem treina pesos. Ao corrigir texto, mantenha a fonte apenas se pertinente ou limpe o vínculo. Trechos Wikipedia sujeitos às condições de atribuição e CC BY-SA aplicáveis; consulte o artigo original e histórico de autores antes de redistribuir. Google abre em aba externa, sem automação. Não há navegador arbitrário embutido, login, execução JavaScript remoto ou envio de páginas ao LLM. A busca precisa de internet; dados da consulta são enviados à Wikimedia. Pesquisa somente após clique explícito. Referência: https://www.mediawiki.org/wiki/API:Search e https://www.mediawiki.org/wiki/Extension:TextExtracts#API .

## Learning Studio 0.3
Catálogo de fontes públicas com links externos; download manual de CSV UTF-8 com cabeçalho, vírgula, ponto e vírgula ou tabulação. Limites: 2 MB, 20 mil linhas, 100 colunas. Dados sintéticos de produção disponíveis sem internet. Análise de médias, mínimos, máximos, valores ausentes e contagem numérica. Regressão linear simples por mínimos quadrados, treino/teste aleatório 80/20 com semente 42, MAE e baseline de média do treino. Pontos reais e previstos no gráfico. Exporte coeficientes, métricas e hash do CSV. Não há importação de modelo nem treinamento persistente automático; o CSV permanece na sessão. Para séries temporais use divisão cronológica em futura versão; não utilize previsões para decisões críticas sem validação. Verifique licenças e dados pessoais antes de importar. A Wikipedia continua com revisão explícita de trechos e memória SQLite. Catálogo não implica download automático ou licença irrestrita.

## EVA Genesis 0.4 — Escola
Acesse /school para ensinar, estudar 12 lições, avaliar recuperação e executar práticas. Manual HTML em /manual. Não integra pesos da EVA original; mantém memória NEO e progresso separado. Consulte o manual para limites.
