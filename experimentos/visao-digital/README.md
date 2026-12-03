# WMK Vision Lab — experimentos 01 e 02

Autor WMK: Walney Moreira Klein. Dois laboratórios locais independentes do Electron, compartilhando um servidor Python e uma interface.

## Instalação no Windows
Execute INICIAR.bat (Python 3.12 ou 3.11 com launcher py). O BAT cria .venv, instala Pillow e NumPy, abre o navegador e inicia o servidor em 127.0.0.1:8765. Se a página abrir antes do servidor, atualize. Ctrl+C encerra. TESTAR.bat executa os testes depois da instalação.

## 01 — Identificação visual
Acesse http://127.0.0.1:8765/identificar. Selecione uma foto. Sem IA, retorna formato, dimensões, tamanho e SHA-256 dos bytes originais. Com IA, exige Ollama em http://127.0.0.1:11434 e um modelo multimodal instalado. Consulte ollama list e informe o nome exato; não há download automático de modelos. Modelos somente de texto não funcionam. A descrição separa observações e hipóteses.

## 02 — Comparação visual
Acesse http://127.0.0.1:8765/comparar. Escolha A e B, ajuste o limiar RGB e analise. Desmarque IA para usar apenas o algoritmo. A porcentagem é a fração de pixels cujo maior delta de canal RGB atinge o limiar; não é probabilidade de fraude nem índice de identidade. A imagem B é redimensionada para A, ambas limitadas a 900 px na maior dimensão. A grade 8×8 indica células com pelo menos 10% de pixels alterados. O mapa vermelho é sobre B. A IA opcional descreve cada imagem e compara diferenças sem usar o mapa como entrada.

## Limitações e privacidade
A análise não identifica pessoas reais, não comprova manipulação, autenticidade, autoria ou culpa. Não há alinhamento geométrico automático, OCR especializado, detector de objetos dedicado ou cadeia de custódia certificada. O hash identifica bytes, não autenticidade. Arquivos até 10 MB e 24 MP, PNG/JPEG/WebP/BMP. O servidor não grava imagens, mas o Ollama tem seu próprio comportamento de logs; exportação JSON é voluntária. Não exponha o servidor à rede. O JSON contém metadados e, na comparação, o mapa visual em base64. Não use dados confidenciais sem validar o ambiente.

## Próximos passos
Alinhamento ORB/RANSAC, SSIM, OCR local, detector de objetos, regiões anotáveis, zoom sincronizado, relatório HTML/PDF e integração com agentes WMK.

## Biblioteca de testes
Sete pares PNG determinísticos são gerados em exemplos/ no início do servidor (14 imagens). Os seis primeiros são cenas esquemáticas com sete alterações; o último contém desenhos de personagens fictícios com três alterações gráficas. Cada pasta contém gabarito.json. Execute python gerar_exemplos.py para gerar os arquivos sem iniciar o servidor. Selecione um par ou escolha A e B independentemente, inclusive arquivos próprios; inverta os lados e consulte o gabarito do par selecionado. Não é reconhecimento facial nem comparação de identidade entre pessoas reais e retratos falados.
