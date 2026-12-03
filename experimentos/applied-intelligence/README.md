# WMK Applied Intelligence Lab 0.1
Autor WMK: Walney Moreira Klein.

Execute INICIAR.bat. Python 3.11+, sem pip, sem GPU, sem webcam. O BAT tenta instalar Python via winget quando ausente. O servidor local abre o navegador. Não é um dispositivo de câmera virtual do Windows: gera dados sintéticos para testar algoritmos.

## Experimentos
1. Mão: arraste 21 pontos, aplique preset e analise. O Python mede ângulos de quatro dedos, sem polegar. A regra de 155 graus é didática, não um detector validado.
2. Corpo: 13 pontos didáticos (não correspondem ao esquema completo MediaPipe). Mova articulações e observe cotovelos e joelhos.
3. Esteira: ajuste velocidade e defeitos. O canvas gera pixels RGB, o Python segmenta vermelho/verde e usa componentes conexos para obter caixas delimitadoras. Não recebe coordenadas ou rótulos do gabarito. A classificação por cor funciona em ambiente controlado, não detecta defeitos reais. A contagem de produção vem do simulador, não da visão; uma futura versão fará contagem por cruzamento de linha e comparação com gabarito. As caixas aparecem no JSON, não sobrepostas ao vídeo.

## Matemática
Ângulo = acos((u·v)/(|u||v|)), em graus. Componentes conexos usam vizinhança de quatro pixels. Qualidade = aprovados/total; produtividade = peças/minuto. Não confundir qualidade com OEE, que exige disponibilidade, desempenho e qualidade.
## Exercícios
Mude ângulos, aumente defeitos, compare detecções e gabarito, teste iluminação/oclusão numa futura versão. Exporte JSON. Execute TESTAR.bat para testes unitários.
## Roadmap
Câmera por adaptadores, replay de quadros, OpenCV opcional, lousa virtual, timeline de poses, eventos esportivos, sensores simulados, paradas, lotes, refugo, OEE, SPC, SQLite, previsão de demanda e manutenção. Nenhum controle de máquina real nesta versão.
## Referência
https://github.com/WellingtonDev25/lousa-magica — inspiração didática, sem copiar código; licença não identificada.

## Referência de estudo 02 — Arraste Objetos na Tela com a Mão!
- Vídeo: [Arraste Objetos na Tela com a Mão! Visão Computacional com OpenCV + MediaPipe](https://www.youtube.com/watch?v=N_o5xFN6UvM)
- Código original: [GTL98/canal_mundo_python — Mover Objetos](https://github.com/GTL98/canal_mundo_python/tree/main/Mover%20Objetos)
- Crédito: canal Mundo Python / GTL98.

### Análise dos dois arquivos
main.py captura webcam 0, solicita 1280x720, espelha a imagem, usa DetectorMaos de mpvc com confiança 0,8, seleciona o ponto 8 como cursor e mede a distância entre os pontos 8 e 12. Se a distância for menor que 45 pixels, chama atualizar em cada um dos cinco quadrados. NumPy cria uma camada de desenho; OpenCV combina as regiões não nulas com alfa 0,5. criar_quadrado.py representa centro e tamanho e testa se o cursor está dentro dos limites antes de mover o centro.

### Matemática e exercícios
Distância euclidiana: d = sqrt((x12-x8)^2 + (y12-y8)^2). Testar limiares de 20, 45 e 80 pixels com a mão sintética; comparar com distância normalizada pela largura da palma. Testar colisão ponto-retângulo, sobreposição e seleção exclusiva. Implementar máquina de estados livre/selecionado/arrastando, preservar deslocamento inicial do cursor, usar histerese para evitar alternância rápida e liberar quando a mão desaparece. Exercício adicional: suavização exponencial e conversão de coordenadas entre câmera e canvas.

### Limitações observadas
O código não verifica sucesso de cap.read, não possui saída explícita do loop nem liberação explícita da câmera. O limiar fixo depende da escala da imagem; todos os quadrados são atualizados e podem se sobrepor. O tamanho padrão é uma lista mutável. Não há manifesto de dependências na pasta e mpvc não está nela; verificar sua origem antes de instalar. Não foi identificada licença na metadata do repositório. Não redistribuímos código de terceiros. A análise é estática dos dois arquivos, não execução com câmera nem transcrição integral do vídeo.

### Aplicação WMK planejada
Adaptador de landmarks sintéticos e posteriormente câmera real; objetos 2D, seleção/arraste, lousa virtual, manipulação 3D, interface industrial simulada e registro JSON. Usar apenas CPU no modo básico. A referência não adiciona dependências ao laboratório atual.
