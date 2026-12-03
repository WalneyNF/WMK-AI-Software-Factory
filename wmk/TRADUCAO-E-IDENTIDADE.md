# Tradução e identidade WMK

## Tradução
O pacote packages/i18n/src/index.ts limita Language a zh/en. Não basta acrescentar um JSON: localizar todos os contratos Zod e seletores de idioma, persistência, menus nativos, Android e templates de equipes; adicionar pt-BR, fallback en, pluralização Intl e testes. Manter idiomas originais. Traduzir por módulos sem alterar chaves ou placeholders. O README e a equipe WMK já estão em português; a interface ainda não está traduzida.

## Marca e compilação
O electron-builder.yml define appId, productName, artifactName, protocolo pibot e servidor de atualizações upstream. Antes de distribuir a marca WMK, separar esses identificadores, armazenamento, keychain, registro de protocolo, instalador, assinatura e atualizador (desabilitar atualização upstream para o fork). Auditar scripts/package, nomes em runtime e referências de ícones. Não executar publicação upstream.

A logo e capa aprovadas serão armazenadas em docs/assets/wmk-logo.png e docs/assets/wmk-facebook.png. Usar PNG originais e gerar ICO/ICNS a partir deles; não substituir o gerador original sem validar os seus consumidores. A inclusão binária ainda está pendente.

## Aceite
Build e smoke test Windows, iniciar com perfil separado, importar equipe, validar provedor, verificar aprovações e conferir ausência de conexões inesperadas. Não confundir build com instalador homologado.
