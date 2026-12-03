<p align="center"><img src="docs/assets/wmk-logo.webp" alt="WMK AI Software Factory" width="192"></p>

# WMK AI Software Factory

**Uma fábrica de software com equipes de inteligência artificial, sob controle humano.**

Projeto WMK desenvolvido por Walney Moreira Klein a partir do [Pi Bot](https://github.com/w01fb0ss/PiBot), com créditos aos autores originais e licença Apache-2.0 preservada.

![Status](https://img.shields.io/badge/WMK-0.1.0--alpha-blue) ![Licença](https://img.shields.io/badge/licen%C3%A7a-Apache--2.0-blue)

## Objetivo

Unificar agentes, projetos, código, testes, Git, memória e ferramentas MCP para desenvolver aplicações empresariais, APIs, jogos e sistemas locais. O motor Pi Bot 0.1.2 permanece como base; os módulos WMK serão integrados progressivamente.

## O que já existe

- Motor multiagentes, chat, memória, provedores e permissões herdados do Pi Bot (ainda não homologados na distribuição WMK).
- Scripts Windows e perfil de desenvolvimento separado.
- Catálogo WMK e equipe de engenharia em formato nativo .pibot v2, preparada para importação manual (ainda não testada na interface).
- Documentação e roadmap em português.

## Instalação e teste Windows

Clone o repositório principal:

```powershell
git clone https://github.com/WalneyNF/WMK-AI-Software-Factory.git
cd WMK-AI-Software-Factory
.\TESTAR-LOCAL-WMK.bat
```

Pré-requisitos: Windows 64 bits, PowerShell, internet para a primeira instalação e espaço livre suficiente. O BAT prepara Node.js e pnpm automaticamente; se necessário, usa Node portátil de .nvmrc e pnpm 12.14.0 em .wmk-tools. Não use dados de produção nos testes.

Configure Ollama ou Groq em Settings > Models & API keys; veja o [manual WMK](wmk/README.md). Importe a [equipe WMK](wmk/equipe-engenharia.pibot) pela interface de importação de equipes e revise modelos e permissões.

## Teste local com um clique

Execute TESTAR-LOCAL-WMK.bat. Prepara Node e pnpm, sincroniza dependências com o lockfile (reutiliza o cache), valida o catálogo e inicia o servidor Vite/Electron em modo de desenvolvimento com perfil separado. Instala ferramentas ausentes localmente em .wmk-tools, sem alterar o PATH permanente nem exigir instalação global. Encerre com Ctrl+C.

## GitHub Actions

[Compilação Windows](https://github.com/WalneyNF/WMK-AI-Software-Factory/actions/workflows/wmk-windows.yml). O workflow valida o catálogo e compila Electron, sem publicar releases.

## Compilação experimental

Execute COMPILAR-WMK.bat para compilar o Electron em modo de desenvolvimento. O empacotamento Windows pode ser feito com pnpm package:win, mas ainda conserva a identidade interna Pi Bot. Não publique instaladores como WMK até concluir a separação de identificadores, atualizações e credenciais.

## Documentação

- [Roadmap](roadmap.html)
- [Manual inicial](wmk/README.md)
- [Tradução e identidade](wmk/TRADUCAO-E-IDENTIDADE.md)
- [Documentação original em inglês](https://github.com/w01fb0ss/PiBot/blob/main/README.md)

## Laboratórios experimentais

[WMK Vision Lab](experimentos/visao-digital/README.md): identificação visual com Ollama e comparação de duas imagens com mapa de diferenças, metadados e relatório JSON. Execute `experimentos/visao-digital/INICIAR.bat` para testar sem Electron.

## Próximos módulos

Monaco local, gerenciamento de projetos, Git worktrees, Kanban, editor de workflows, QA, segurança, Open Artifact e integrações MCP.

## Licença e créditos

Apache-2.0. Preserve [LICENSE](LICENSE), [NOTICE](NOTICE) e avisos de terceiros. Autores originais: Pi Bot e colaboradores. Desenvolvimento e identidade WMK: Walney Moreira Klein.

**Estado:** alpha experimental; compilação, importação nativa e provedores ainda precisam de homologação.

## Espaço em disco
Execute `ESPACO-WMK.bat` para visualizar unidades, espaço livre e caminhos utilizados. O inicializador direciona TEMP, cache npm e Electron para a pasta do projeto por padrão. Store pnpm e node_modules permanecem no projeto. Para personalizar, copie `WMK-LOCAL-exemplo.bat` para `WMK-LOCAL.bat` e ajuste os caminhos. Os dados WMK existentes continuam no LocalAppData por padrão; não há exclusão ou migração automática. Nenhum limite mínimo artificial é imposto pelo BAT, mas erros reais de gravação continuam sendo reportados.
