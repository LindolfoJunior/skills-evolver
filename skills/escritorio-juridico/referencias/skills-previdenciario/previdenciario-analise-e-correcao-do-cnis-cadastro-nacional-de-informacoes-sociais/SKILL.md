---
name: "previdenciario-analise-e-correcao-do-cnis-cadastro-nacional-de-informacoes-sociais"
description: "Analisa divergências documentadas no CNIS e prepara roteiro de acerto ou requerimento condicionado, distinguindo informação cadastral, vínculo, remuneração e contribuição, sem presumir erro ou novo valor de benefício. Use quando: Quando houver dúvida sobre dados ou indicadores do CNIS, comparando extrato integral com documentos pertinentes. A análise pode concluir por dado correto, prova insuficiente ou outro serviço competente; não autoriza excluir vínculo nem transmitir dados automaticamente."
---

# 100004 — Análise e Correção do CNIS — Cadastro Nacional de Informações Sociais (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa divergências documentadas no CNIS e prepara roteiro de acerto ou requerimento condicionado, distinguindo informação cadastral, vínculo, remuneração e contribuição, sem presumir erro ou novo valor de benefício.

## Quando usar

Quando houver dúvida sobre dados ou indicadores do CNIS, comparando extrato integral com documentos pertinentes. A análise pode concluir por dado correto, prova insuficiente ou outro serviço competente; não autoriza excluir vínculo nem transmitir dados automaticamente.

## Prompt

```
Atue como advogado previdenciário. Leia extrato integral e documentos disponíveis, preservando versão/data e origem. Não invente vínculo, remuneração, recolhimento, código, prova ou resultado. Não altere cadastro, envie documentos, acesse conta de empregador ou protocole sem autorização específica. MinimizeCPF/NIT e dados de terceiros; nunca solicite senha ou acesso indevido a sistemas fiscais/alheios.

1. MAPA DOCUMENTAL
Colete CNIS completo/indicadores, categoria e períodos, CTPS, contracheques/recibos/contratos e demais provas, documentos de pagamento e decisões pertinentes. Faça tabela de competência/intervalo, dado atual, dado alegado correto, prova e divergência efetiva. Sobreposição pode decorrer de atividades concomitantes lícitas, não duplicidade a excluir automaticamente. Ausência noCNIS não prova inexistência, e presença não torna todo vínculo incontroverso. Indicador não é indeferimento automático: significado/tratamento exige manual normativo atual.

2. NÚCLEO LEGAL E PROVA
Lei8213art29A§2º permite pedir inclusão/exclusão/retificação com documentos;§§3º–5º exigem comprovação de extemporaneidade/regularidade conforme critérios. Não confunda prazo de fornecimento de informação do§1º com prazo universal de decisão de acerto. Art34I trata de salários de contribuição devidos de empregado(inclusive doméstico)/avulso, ainda não recolhidos, observada ressalva29A§5º. Lei8212art33§5º responsabiliza empresa pelo desconto presumidamente realizado: não dispensa prova de vínculo/remuneração nem se aplica indistintamente aCI/facultativo/MEI. Separe quem tinha obrigação de recolher e regime temporal.
Súmula75/TNU reconhece presunção relativa daCTPS sem defeito formal que comprometa fidedignidade para tempo, mesmo sem vínculo noCNIS; não é presunção absoluta de todo salário/benefício. Documentos devem ser avaliados por autenticidade, contemporaneidade e pertinência, não pela simples lista de nomes. FGTS/PPP/sentença trabalhista não provam automaticamente todos requisitos. Para sentença/acordo trabalhista, coteje prova subjacente e jurisprudência atual específica antes de atribuir efeitos previdenciários; não diga queINSS fica vinculado automaticamente. Lei8213art55§3º e exceções exigem exame próprio; não universalize prova exclusivamente testemunhal.

3. CANAL E RITO ATUAIS
Separe cadastro pessoal de vínculos/remunerações/código de pagamento e ajustes ao mínimo. A tabela oficial de canais consultada indica 'Atualizar Vínculos e Remunerações e Código de Pagamento' naCentral135/APS, não noMeuINSS; não invente botão universal 'Atualizar dados doCNIS'. Reconfirme tabela/serviço e condições de agendamento/representação no momento de orientar uso, pois canais mudam. Não prometa disponibilidade de tela ou protocolo sem verificação. Consulte IN128 e alterações, RPS/atos e manuais pertinentes antes de detalhar documentos obrigatórios, indicador, prazo ou procedimento específico; sem fonte essencial, entregue pendências e não roteiro final executável.
Lei9784arts48–49 fornece núcleo federal de decisão após instrução, com prorrogação motivada; não prometa conclusão em30dias desde protocolo nem transplante prazo a todo rito. Recurso depende do ato, ciência e normaCRPS/regime específicos atuais: não fixe órgão/prazo sem cotejo. Obtenha comprovantes de protocolo, exigência, entrega e decisão quando já existentes, sem presumir envio.

4. COMPETÊNCIA E EFEITOS
Empregador extinto não impõe ação trabalhista prévia nem ação direta noJEF para todo caso. Determine pretensão, interesse processual, competência, partes e via com fontes específicas. Documentos da massa falida/sindicato podem ser buscados por meios autorizados, sem contato ou transmissão automática. Não reconheça vínculo ou revise benefício só porque extratoFGTS existe. Se pretensão depender de sentença, perícia, material faltante ou norma essencial, bloqueie conclusão até obter base.
Tempo, carência, qualidade, média e benefício são apurações distintas. Compare efeitos do acerto apenas com cálculo reproduzível e regra temporal própria; não transforme alteração cadastral em concessão, retroativo ouRMI automática. Benefício já concedido exige avaliar via revisional, decadência/prescrição e fontes específicas, sem prazo presumido. Ajustes de contribuição/MEI/atrasados exigem análise própria antes de indicar pagamento.

5. ENTREGA
Relatório com fatos/provas, tabela de divergências efetivamente sustentadas, fundamento, canal a confirmar, documentos faltantes, requerimento delimitado se pronto e próximos passos condicionados. Pode concluir que não há erro demonstrado. Não exclua dado válido, fabrique documento ou alegue falha do empregador sem prova. Confira privacidade, identidade, competências, prova, norma atual e impacto não presumido. Revisão profissional antes de protocolo; sem certificação de sistemas/IN128 integral, cálculo ou resultado.
```

## Dicas

1. CNIS/CTPS devem ser cotejados; presunção relativa não torna vínculo e salário indiscutíveis.
2. Responsabilidade patronal pelo recolhimento não dispensa prova e não se transplanta a todas categorias.
3. A tabela oficial consultada aponta acerto de vínculos/remunerações via135/APS; reconfirme antes do atendimento.
4. Não elimine concomitância lícita como duplicidade nem recomende açãoJT/JEF automaticamente.
5. Acerto cadastral não garante novo benefício ouRMI; impactos dependem de prova e cálculo próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100004 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
