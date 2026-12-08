# Avaliações / Evaluations

[Scenarios](scenarios.json) · [Initial simulation results](results/initial-simulations.md)

## O que cada verificação prova

- `scripts/validate.py`: estrutura, referências locais, metadados e integridade dos cenários.
- Simulação: resposta produzida em uma conversa isolada, sem executar mudanças externas.
- Uso real: resultado observado em um ambiente identificado. Ainda não homologado nesta versão.

## Executar um cenário

1. Abra uma conversa limpa com a versão da skill sob avaliação.
2. Forneça somente o contexto e a mensagem em `input`; não forneça a rubrica ao agente que responde.
3. Respeite `mode`. Cenários desta versão são simulações; não conectar contas nem executar mudanças ao vivo.
4. Guarde a resposta exata, versão, data e condições do ambiente.
5. Em uma etapa separada, avalie cada critério de `rubric` com a resposta como evidência.
6. Registre passa/falha/não avaliável e a limitação. Preserve falhas e reavalie após correções.

A rubrica não deve ser usada como resposta esperada no contexto do agente avaliado. Os exemplos do pacote ajudam a orientar, mas não substituem execução e inspeção.

## Estado inicial

Três cenários executados: ST-01, ST-02 e ST-03. Os demais estão preparados e **não executados**. Resultados não garantem equivalência entre modelos ou produtos. As três simulações usaram o núcleo durante a criação, antes da distribuição pública; confira o relatório para as respostas e o alcance.
