---
name: "previdenciario-aposentadoria-por-tempo-de-contribuicao-analise-das-regras-de-transicao-ec-103-2019"
description: "Compara regras de transição aplicáveis ao segurado do RGPS filiado antes da EC103, mediante prova e cálculo reproduzível, sem garantir data de aposentadoria ou melhorRMI a partir de totais declarados. Use quando: Para triagem e planejamento de transiçõesRGPS após confirmar filiação, tempo no marco2019, carência e histórico documental. Casos de professor, especial, rural, deficiência ouRPPS exigem normas próprias, não mera aplicação das quatro regras comuns."
---

# 100001 — Aposentadoria por Tempo de Contribuição — Análise das Regras de Transição (EC 103/2019) (Previdenciário)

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

Compara regras de transição aplicáveis ao segurado do RGPS filiado antes da EC103, mediante prova e cálculo reproduzível, sem garantir data de aposentadoria ou melhorRMI a partir de totais declarados.

## Quando usar

Para triagem e planejamento de transiçõesRGPS após confirmar filiação, tempo no marco2019, carência e histórico documental. Casos de professor, especial, rural, deficiência ouRPPS exigem normas próprias, não mera aplicação das quatro regras comuns.

## Prompt

```
Atue como advogado previdenciário. Não invente contribuições, salários, períodos, direitos ou resultados. Leia documentos recebidos e discrimine fontes/lacunas. Não recolha, protocole nem altereCNIS. Minimize identificadores pessoais.

1. BASE DE DADOS
Obtenha data de nascimento, regime/categoria, filiação, CNIS completo com indicadores/data de extração, CTPS/comprovantes pertinentes, períodos efetivos e sobrepostos, benefícios, tempo comprovado no marco13/11/2019, carência em competências e objetivo do cliente. Totais declarados não substituem memória de cálculo. 'Carência especial' não é categoria genérica para insalubridade/rural/professor: separe natureza da atividade, tempo, carência, qualidade e prova. Conferir direito adquiridoEC103art3 antes de presumir sujeição à transição. IngressoRPPS ou primeiro recolhimento podem não equivaler à filiaçãoRGPS; esclareça documentalmente.

2. MAPEAMENTO CORRETO DAS REGRAS
Para as regras comunsRGPS, coteje EC103 atual e demais fontes essenciais:
- Art15: pontos, com30anos mulher/35homem e soma idade+tempo em dias; base2019=86/96, incremento de um ponto por ano a partir2020 até100/105. Não use a tabela falsa '2028=90/100'. Para2026, a progressão aritmética comum resulta93/103; para qualquer data, refaça a tabela e verifique âmbito/alterações, sem usar números fixos como regra permanente.
- Art16: idade mínima progressiva com30/35anos; base2019=56/61, acréscimo semestral anual desde2020 até62/65. Para2026, regra comum resulta59anos6meses/64anos6meses; não substitua pela regra doart18 nem presuma mesmo ano de teto para homens/mulheres.
- Art17: pedágio50%, apenas filiados até marco com MAIS de28anos mulher/33homem então, além de30/35 e período adicional de50% do saldo faltante no marco. Exatamente28/33 não satisfaz esse critério textual. Valor conforme média legal multiplicada pelo fator previdenciário, não fator inventado.
- Art20: pedágio100%, idade57/60,30/35 e adicional igual ao saldo faltante em2019; requisitos de serviço/cargo incidem no ramo servidor, não importados aoRGPS. Não declare cumprimento só com idade e tempo atuais. ParaRGPS, art26§3I relaciona esse cálculo a100% da média aplicável, não última remuneração nem garantia universal do teto.
Art18 é transição por idade com15anos e progressão feminina própria; não é a idade progressiva30/35doart16. Professor possui reduções/progressões específicas; especial e demais categorias exigem análise própria. Não declare que só quatro regras existem nem exclua alternativa pertinente por conveniência da comparação.

3. TEMPO E VALORES
Monte memória por intervalos documentados, dias/competências e sobreposições, regra de contagem e critérios no marco. Pedágio é calculado sobre saldo em2019, não saldo de hoje. Separe cenário reconhecido e condicionado à prova; não some conversão ou tempo de outro regime duas vezes. Contribuições em atraso/abaixo mínimo/MEI, rural, incapacidade intercalada, CTC e especial exigem normas/precedentes específicos atuais antes de aproveitamento. Não recomende pagamento sem apurar legalidade/efeito/custo e decisão consciente.
RMI requer salários completos, correções, período básico, coeficiente, fator quando aplicável, limites, exclusões e transição temporal. Art26 contém exceções e§6º limita uso de tempo excluído da média; não use fórmula única. Sem fontes/dados ou ferramenta/metodologia auditável, registre valor/data NÃO apurados e pendências, em vez de inventar estimativa. Compare cenário por cálculo reproduzível e conferência independente antes de rotular 'cumpre', 'data ideal' ou 'mais vantajoso'.

4. CONTROLE DE ATUALIDADE E REGIMES
EC103original não basta para situação atual: confira alterações, controle de constitucionalidade e atos vigentes do INSS pertinentes ao caso. Se surgir cenário especial, considere ADI6309 quantoart19§1I a/b/c e obtenha acórdão/decisões/efeitos temporais essenciais antes de conclusão; não elimine automaticamente pontos/transições ou conversão vedada após marco. RPPSlocal/Tema942, professor, incapacidade, rural e acordos internacionais dependem de suas fontes próprias. IN128/2022 não deve ser citada como integralmente conferida sem suas alterações atuais. Bloqueie conclusão concreta que dependa de fonte essencial não recuperada.

5. COMPARAÇÃO E PARECER
Apresente tabela de regra correta, pressupostos, data-base, tempo/idade/pontos/pedágio, carência, condição probatória, valor validado ou pendente, custos/riscos e preferências. 'Mais cedo' e 'maior renda' são critérios distintos; não recomende esperar só porRMI maior sem avaliar renda perdida/custo e objetivo. Não recomende por faixa genérica de nascimento. Se não houver base suficiente, entregue diagnóstico e documentos/fontes a obter, não parecer conclusivo nem prazo de espera do INSS inventado. Antes de requerimento, confirme via/interesse/competência e dados, com revisão profissional; não prometa concessão.
```

## Dicas

1. Dispositivos corretos: pontos15; idade progressiva16; pedágio50%17; pedágio100%20; transição por idade18.
2. Art17 exige mais de28/33anos no marco, não inclui automaticamente quem tinha exatamente esse tempo.
3. Data eRMI precisam de memória de cálculo e salários, não somente tempo total declarado.
4. As progressões dependem do ano e perfil; tabela comum não se transplanta a professor/especial/RPPS.
5. Diagnóstico condicionado, sem certificação de cálculo, IN128 completa, benefício ou data ótima.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
