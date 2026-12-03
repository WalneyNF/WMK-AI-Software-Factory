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
