# WMK Virtual Companion Lab 0.1
Autor WMK: Walney Moreira Klein.

## Executar
INICIAR.bat abre servidor Python local e navegador. Python 3.11+, sem bibliotecas externas; tenta instalar Python via winget se ausente. O modo básico não exige Ollama. Selecione um modelo local para conversa livre. Modelos pequenos podem responder incorretamente ou lentamente.

## Experimentos
1. Personalize nome, cor, estilo e gostos; exporte e importe perfil JSON.
2. Teste hora, data, saudações e preferências. O Python usa regras verificáveis.
3. Selecione Ollama e converse. Últimos oito turnos são enviados ao modelo local.
4. Ouça a resposta via síntese do navegador. O avatar anima a boca durante eventos de fala, sem sincronização fonética.
5. Experimente microfone por clique. Revise a transcrição antes de enviar. Web Speech Recognition depende do navegador e pode enviar áudio a serviços remotos; não é reconhecimento offline. A síntese também depende das vozes disponíveis e pode usar serviços remotos. O botão Silenciar interrompe áudio, não cancela uma inferência já enviada.

## Arquitetura
Áudio -> ASR -> texto -> intenção/regras ou LLM -> resposta -> TTS -> avatar. Para conversa natural estudar VAD, streaming, interrupções e latência. O protótipo usa turnos discretos. Não há escuta contínua nem palavra de ativação, reconhecimento offline Vosk, tarefas em arquivos reais, memória SQLite ou aprendizagem neural. Histórico apenas em RAM da página; perfil salvo explicitamente em JSON. A entidade é software, não possui sentimentos ou consciência. Não substitui relações humanas.

## Próximos laboratórios
WAV PCM, FFT e espectrograma; Vosk português e comparação Whisper.cpp; Piper; áudio sintético de teste; Blueprints de ferramentas autorizadas; memória editável; corpo articulado; execução observável de tarefas com confirmação de escrita; miniambiente virtual e atividades opcionais sem punição por ausência.

## Referências
- https://developers.openai.com/api/docs/guides/realtime
- https://developers.openai.com/api/docs/guides/realtime-vad
- https://alphacephei.com/vosk/models
- https://github.com/ggml-org/whisper.cpp
- https://github.com/OHF-Voice/piper1-gpl
