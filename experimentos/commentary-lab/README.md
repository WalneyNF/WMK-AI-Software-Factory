# WMK Commentary Lab — pesquisa e arquitetura

## Dois caminhos
1. Motor de jogo publica eventos estruturados: passe, gol, recarga, captura de area, fim da partida. Um seletor de frases usa contexto, prioridade, intervalo minimo e variantes. TTS ou gravacoes autorizadas produzem audio.
2. Video externo: extracao de quadros, deteccao de eventos, OCR, alinhamento temporal, descricao multimodal, revisao e TTS. Nao inferir acontecimentos invisiveis nem inventar placar.

## Referencias
- BBC Sport, bastidores de EA FC 26: https://www.bbc.co.uk/sport/football/articles/c4g40828ngjo
- SoccerNet: https://www.soccer-net.org/
- MatchTime: https://aclanthology.org/2024.emnlp-main.99/
- Pesquisa sobre eventos e LLM em jogos: https://www.mdpi.com/2227-7390/13/17/2738
- Pipeline aberto: https://github.com/AntoineBohin/soccer-ai-commentator

A reportagem sobre FC 26 descreve gravacoes humanas com variantes e uso de IA para alguns nomes, com consentimento. Nao temos acesso ao motor proprietario e nao afirmamos reproduzir sua implementacao.

## Exercicio
Abra index.html diretamente no navegador ou execute INICIAR.bat. Escolha um perfil de jogo, reproduza eventos simulados e observe o texto e a fila de narracao. O sintetizador nativo do navegador depende das vozes instaladas. Nao ha analise de video nesta versao.

## Evolucao
Eventos JSON reais dos jogos WMK; OCR de HUD; quadros amostrados com Qwen3-VL; associacao temporal; analise PGN com motor de xadrez; voz local; benchmark de latencia, fidelidade e repeticao. Utilizar apenas videos autorizados e nao identificar pessoas reais.
