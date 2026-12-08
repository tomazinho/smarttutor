# Instalação / Installation

## O que você está instalando

O pacote instalável está em [skills/smarttutor](../skills/smarttutor). Inclui `SKILL.md`, dois arquivos de referência e metadados opcionais de interface OpenAI.

Clonar o repositório ou abrir um link não ativa a skill. A instalação precisa usar o mecanismo suportado pelo seu ambiente. Não copie as pastas de documentação e avaliações para dentro da skill.

## Codex com instalador de skills disponível

Solicite ao instalador do ambiente a instalação desta pasta:

https://github.com/tomazinho/smarttutor/tree/main/skills/smarttutor

Exemplo de pedido:

> Instale a skill SmartTutor a partir da pasta skills/smarttutor do repositório tomazinho/smarttutor.

Após a instalação, use `$smarttutor` em uma conversa nova. Se não aparecer, confira o catálogo de skills e a instalação antes de repetir o procedimento. Caminhos e interface variam entre produtos; siga a documentação atual do seu ambiente.

## Instalação pessoal do autor

A instalação da versão 0.1.0 foi verificada na conta do autor, com o mesmo núcleo publicado neste repositório. No celular, a navegação indicada é barra lateral → Plugins → Skills. Uma atualização da página ou nova conversa pode ser necessária para refletir o catálogo. Essa verificação não equivale a teste de instalação em outras contas nem publicação de plugin público.

## ChatGPT / Work

Quando a conta oferece criação/instalação de skills, utilize o fluxo disponível em Plugins/Skills. Uma skill pessoal e um plugin público são formas distintas de distribuição. A compatibilidade do arquivo não garante que toda conta possa importá-lo diretamente.

Para distribuição ampla em Chat e Work, o núcleo pode ser empacotado em um plugin com skills. Essa publicação requer preparação e validação próprias. **Esta versão é uma skill e um repositório de código-fonte; não é um plugin aprovado no diretório público.**

Este projeto não adiciona conexões de terceiros. As ferramentas e permissões usadas são as já disponibilizadas ao chat.

## Outros agentes compatíveis com Agent Skills

Importe a pasta pelo mecanismo oficial do produto. O núcleo usa instruções Markdown e não exige scripts de execução. O produto pode ignorar `agents/openai.yaml`; confirme seu próprio suporte antes de usar.

A estrutura segue a especificação aberta; ainda não há certificação de comportamento equivalente entre produtos.

## Uso por instrução manual

Quando não existe importação de skills, o usuário pode fornecer as instruções de `SKILL.md` como contexto da conversa. Isso é uma adaptação manual, não uma instalação persistente ou garantia de funcionamento.

## English quick guide

Install only `skills/smarttutor` through your host's supported skill mechanism. With a Codex skill installer, point it at the GitHub directory URL above; after installation, invoke `$smarttutor`. On ChatGPT, use the available Skills/Plugins workflow and verify account support. This repository is not an approved public plugin. Other Agent Skills hosts may ignore the OpenAI-specific interface file.

## Referências oficiais

- https://agentskills.io/specification
- https://learn.chatgpt.com/docs/build-skills
- https://learn.chatgpt.com/docs/plugins
- https://developers.openai.com/plugins/deploy/submission

Recursos de produtos mudam; confira essas fontes para a interface atual. Não extrapole a disponibilidade em uma conta para todas as outras.
