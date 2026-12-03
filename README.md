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

Clone a branch WMK:

```powershell
git clone -b wmk/software-factory https://github.com/WalneyNF/WMK-AI-Software-Factory.git
cd WMK-AI-Software-Factory
.\DIAGNOSTICO-WMK.bat
.\INSTALAR-WMK.bat
.\TESTAR-WMK.bat
.\INICIAR-WMK.bat
```

Pré-requisitos: Node conforme package.json (a versão indicada em .nvmrc é 26.11.1), pnpm 12.14.0 e espaço livre suficiente. Não use dados de produção nos testes.

Configure Ollama ou Groq em Settings > Models & API keys; veja o [manual WMK](wmk/README.md). Importe a [equipe WMK](wmk/equipe-engenharia.pibot) pela interface de importação de equipes e revise modelos e permissões.

## Compilação experimental

Execute COMPILAR-WMK.bat para compilar o Electron em modo de desenvolvimento. O empacotamento Windows pode ser feito com pnpm package:win, mas ainda conserva a identidade interna Pi Bot. Não publique instaladores como WMK até concluir a separação de identificadores, atualizações e credenciais.

## Documentação

- [Roadmap](roadmap.html)
- [Manual inicial](wmk/README.md)
- [Tradução e identidade](wmk/TRADUCAO-E-IDENTIDADE.md)
- [Documentação original em inglês](https://github.com/WalneyNF/WMK-AI-Software-Factory/blob/main/README.md)

## Próximos módulos

Monaco local, gerenciamento de projetos, Git worktrees, Kanban, editor de workflows, QA, segurança, Open Artifact e integrações MCP.

## Licença e créditos

Apache-2.0. Preserve [LICENSE](LICENSE), [NOTICE](NOTICE) e avisos de terceiros. Autores originais: Pi Bot e colaboradores. Desenvolvimento e identidade WMK: Walney Moreira Klein.

**Estado:** alpha experimental; compilação, importação nativa e provedores ainda precisam de homologação.
