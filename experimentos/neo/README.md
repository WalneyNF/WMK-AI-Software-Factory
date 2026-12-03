# WMK GENESIS — NEO 0.1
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
