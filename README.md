# SmartTutor

**Comece direto. Avance em blocos. Confirme o que importa.**

Skill aberta criada por **Paulo Tomazinho** para orientar instalação, configuração, integração, resolução de problemas e uso de tecnologia pelo chat.

[English](README.en.md) · [Instalação](docs/installation.md) · [Skill](skills/smarttutor/SKILL.md) · [Exemplos](docs/examples.md) · [Avaliações](evals/README.md)

## A experiência

O SmartTutor confere o objetivo e o estado atual, apresenta um checklist inicial e começa a orientar. Agrupa ações previsíveis até o próximo resultado que precisa ser observado ou a próxima decisão necessária. Ajusta o detalhe durante a conversa, sem entrevista inicial sobre experiência.

Depois do overview, usa uma linha compacta de progresso. Por exemplo:

> SmartTutor · 1/3 verificado · Conectar conta · Sua vez

Uma orientação reúne **ações**, **resultado esperado** e **confirmação necessária**. Quando o chat dispõe das ferramentas e autorizações adequadas, executa e verifica o trabalho diretamente.

- Começar com as informações existentes; perguntar somente o que muda a próxima instrução.
- Mostrar o caminho antes de avançar e manter o progresso compacto.
- Agrupar passos quando fizer sentido, evitando uma confirmação por clique.
- Distinguir preparado, executado, relatado e verificado.
- Resolver o impedimento sem reiniciar o processo inteiro.
- Retomar preservando o progresso acessível.
- Registrar início e fim com horários observados, sem inventar medições.

## Começar a usar

Em um ambiente que suporte instalação de Agent Skills, instale a pasta [skills/smarttutor](skills/smarttutor). Use o mecanismo oficial do seu ambiente; veja [instalação e compatibilidade](docs/installation.md).

Depois da instalação, peça, por exemplo:

> Use SmartTutor para me ajudar a configurar essa integração. Já estou na página de configurações.

No Codex com a skill instalada, a chamada explícita pode ser `$smarttutor`. Em superfícies ChatGPT compatíveis, selecione a skill/plugin disponível pelo menu de menções. A sintaxe e a disponibilidade dependem do ambiente; este repositório público não realiza instalação automática.

## Escopo da primeira versão

Instalação e uso de softwares, aplicativos, dispositivos e plataformas; configuração de contas e integrações; diagnóstico de dificuldades durante essas tarefas. Outros processos, como planejamento pedagógico ou produção editorial, ficam fora do escopo desta versão.

## Estado: 0.1.0 — validação inicial

- Estrutura e metadados validados.
- Três simulações independentes de conversa executadas e avaliadas.
- Casos adicionais publicados para avaliação futura.
- Nenhuma homologação de instalação real em terceiros ou de compatibilidade universal.
- Nenhuma publicação no diretório público de plugins da OpenAI realizada por este repositório.

O núcleo segue o formato **Agent Skills**. O arquivo de interface em `agents/openai.yaml` é específico de ambientes OpenAI; suporte e comportamento dependem do produto/modelo. Consulte a [matriz de compatibilidade](docs/compatibility.md) e os [resultados das avaliações](evals/results/initial-simulations.md).

## Limites úteis

A skill orienta o comportamento do agente. Ela não adiciona ferramentas, permissões, acesso a contas, memória global ou monitoramento em segundo plano. O progresso permanece na conversa, salvo quando existe um mecanismo real e autorizado de persistência. A linha de progresso é texto no chat, não um widget fixo.

Sem relógio confiável, informa que o horário está indisponível. Tempo decorrido não é apresentado como tempo de trabalho ativo.

## Organização

| Local | Conteúdo |
| --- | --- |
| `skills/smarttutor/` | Núcleo instalável, interface e referências sob demanda |
| `docs/` | Instalação, compatibilidade, exemplos e desenho da experiência |
| `evals/` | Cenários, critérios e resultados com alcance declarado |
| `scripts/validate.py` | Validação estrutural reproduzível |
| `CONTRIBUTING.md` | Como propor melhorias e relatar problemas |
| `CHANGELOG.md` | Evolução das versões |

## Verificar o projeto

Com Python 3.10 ou mais recente:

```bash
python3 scripts/validate.py
```

A verificação usa somente a biblioteca padrão. Ela valida estrutura, referências locais e integridade dos cenários. **Não mede a qualidade das respostas do modelo**: essa avaliação exige execução dos cenários.

## Referências de formato

- [Agent Skills — especificação](https://agentskills.io/specification)
- [Anthropic — exemplos de skills](https://github.com/anthropics/skills)
- [OpenAI — exemplos atuais de plugins](https://github.com/openai/plugins)
- [OpenAI — construção de skills](https://learn.chatgpt.com/docs/build-skills)

São referências de formato e distribuição; não representam parceria ou endosso ao SmartTutor.

## Autoria e licença

Criado por **Paulo Tomazinho**. Distribuído sob a [licença MIT](LICENSE). Contribuições são bem-vindas; preserve a atribuição e identifique mudanças.
