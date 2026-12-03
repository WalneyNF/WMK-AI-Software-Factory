# WMK Sports Intelligence — laboratório 01

Autor WMK: Walney Moreira Klein.

## Referências de estudo fornecidas pelo usuário

- [Criei um modelo em Python que prevê o campeão da Copa 2026](https://www.youtube.com/watch?v=NGd_ALCUNrM)
- [Python e futebol: Análise de Dados do Brasileirão (passo a passo)!](https://www.youtube.com/watch?v=7yB5GTUHAFc)

Os links são referências fornecidas pelo usuário; não reproduzimos os códigos, transcrições ou arquivos dos autores. Não foi verificada a licença de redistribuição do CSV. Use sua própria cópia obtida na fonte.

## Executar com um clique
Execute `INICIAR.bat`. Ele verifica Python 3.11+, tenta instalar Python 3.12 via winget se ausente, abre uma janela para escolher o CSV e gera/abre relatorio.json no Bloco de Notas. Nenhuma biblioteca externa é necessária. Se winget estiver indisponível, instale Python pelo site oficial. Cancelar a seleção encerra sem erro.

## Executar manualmente
Python 3.11 ou superior, sem dependências externas. Arraste brasileirao.csv sobre ANALISAR.bat ou execute o BAT e informe o caminho. Gera relatorio.json. TESTAR.bat executa testes unitários. 

## Resultado da inspeção do CSV fornecido
450 linhas, 11 colunas, 22 temporadas (2003–2024), 44 nomes de clubes, sem campos ausentes ou duplicidades clube/temporada. 11 linhas divergem de 3*won+draw; preservar pontos originais até investigar. Todas as linhas satisfazem played=won+draw+loss e goals_diff=goals-goals_taken. O número de clubes varia: 24 em 2003/2004, 22 em 2005 e 20 a partir de 2006.

## Aula 1: dados agregados versus dados de partidas
Cada linha representa um clube em uma temporada completa. Pontos por jogo = points/played; gols por jogo = goals/played. Use taxas para comparar temporadas com diferentes números de rodadas. O relatório agrega taxas ponderadas por partidas. Nomes dos clubes precisam de normalização validada caso existam aliases.

Não use a pontuação final da temporada que deseja prever como entrada do modelo. Isso seria vazamento temporal. Para prever uma temporada, usar apenas informações anteriores ao início da temporada e avaliar em anos posteriores. O CSV não tem data de partida, mandante/visitante, adversário ou placar individual. Elo sequencial, Dixon-Coles e previsão calibrada em tempo real exigem dados adicionais.

## Aula 2: Poisson
A função prediction recebe taxas de gols em 90 minutos, minuto e placar confirmado. Assume independência e intensidade constante no tempo restante. P(k)=exp(-lambda)*lambda^k/k!. Soma a matriz de probabilidades para vitória, empate e derrota. Trunca em 30 gols por equipe e normaliza. Não é um modelo treinado neste CSV.

## Próximas aulas
Pandas, gráficos, backtesting temporal, dados partida a partida, Elo, Dixon-Coles, Monte Carlo, Brier score, log-loss, calibração, análise de trechos de vídeo com Qwen3-VL, OCR do placar, narração e integração de eventos. Não inferir o resultado de uma partida a partir de 30 segundos de vídeo sem contexto confirmado. 
