# WMK Football Commentator — 0.1
Autor WMK: Walney Moreira Klein.

## Como testar
Execute INICIAR.bat. Python 3.11+; sem pip ou Electron. Se faltar Python, tenta instalar 3.12 por winget. O servidor abre uma porta local aleatória e o navegador. Ollama é opcional; use qwen3-vl:2b para observação visual. Use um MP4 autorizado de 30 ou 60 segundos. Não incluímos vídeos de terceiros.

1. Carregue o vídeo, escolha trecho e início.
2. Cadastre os jogadores por equipe, camisa e nome fornecido por escalação.
3. Pause e selecione o jogador cuja camisa você confirmou. Marque a posição no quadro ou confirme um evento.
4. Analise um quadro com Ollama, revise a descrição e guarde como observação, separada dos eventos confirmados.
5. Reproduza o trecho com narração; as frases são disparadas quando o relógio alcança as anotações.
6. Exporte JSON, recarregue o mesmo vídeo e importe a sessão para continuar.

## O que funciona e o que não funciona
A marcação é manual, pontual e não biométrica. O modelo não recebe nomes, não identifica pessoas nem rastreia identidades. As contagens refletem somente eventos confirmados pelo operador. Não há detecção automática de bola, OCR de camisa, reconhecimento de eventos temporais, treinamento neural ou previsão nesta versão. A síntese de voz depende do navegador e pode atrasar em relação ao vídeo. O vídeo é aberto no navegador; somente quadros JPEG reduzidos são enviados ao Ollama local. Sessões são salvas via exportação explícita.

## Aula: supervisão e dados anotados
Uma anotação contém tempo em segundos, tipo de evento, equipe, referência de escalação opcional, texto e fonte. O gabarito humano permite avaliar futuras detecções. Precisão = TP/(TP+FP), revocação = TP/(TP+FN); defina tolerância temporal antes de avaliar. Não confunda observação de quadro com confirmação de movimento. Para aprender com exemplos, futuramente separar partidas de treinamento, validação e teste, evitando quadros da mesma partida em conjuntos diferentes.

## Roadmap
Detector de bola e jogadores anônimos, calibração de campo, OCR de números de camisa com validação humana, eventos temporais, amostragem de vídeo, importação de escalações oficiais, estatísticas com cobertura declarada, narração contextual e previsão baseada em placar/tempo confirmado. Não usar reconhecimento facial.

## Referências de estudo
- https://www.youtube.com/watch?v=NGd_ALCUNrM
- https://www.youtube.com/watch?v=7yB5GTUHAFc
- https://www.soccer-net.org/
- https://github.com/hudl/open-data
- https://docs.opencv.org/
