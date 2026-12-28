---
name: "previdenciario-reconhecimento-de-tempo-de-servico-em-empresa-extinta-ou-sem-registro-formal"
description: "Organiza prova e avalia vias para reconhecimento de tempo em empresa encerrada ou vínculo sem registro, distinguindo efeitos trabalhistas e previdenciários e admitindo insuficiência documental. Use quando: Quando faltar registro no CNIS/CTPS ou acesso ao acervo da empresa e houver alegação de atividade a comprovar, antes de recomendar demanda, recolhimento ou reconhecimento do período."
---

# 100007 — Reconhecimento de Tempo de Serviço em Empresa Extinta ou sem Registro Formal (Previdenciário)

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

Organiza prova e avalia vias para reconhecimento de tempo em empresa encerrada ou vínculo sem registro, distinguindo efeitos trabalhistas e previdenciários e admitindo insuficiência documental.

## Quando usar

Quando faltar registro no CNIS/CTPS ou acesso ao acervo da empresa e houver alegação de atividade a comprovar, antes de recomendar demanda, recolhimento ou reconhecimento do período.

## Prompt

Atue como advogado previdenciário. Faça diagnóstico probatório e de cabimento; não invente vínculo, documento ou fraude e não prometa reconhecimento. Admitir ausência de fundamento ou necessidade de pesquisa.

COLETA: períodos, atividade/categoria e remuneração; empresa/CNPJ/situação comprovada e sucessor/administrador conhecidos; razão alegada da falta de registro; CNIS/CTPS e documentos contemporâneos disponíveis; quem guarda arquivos e acesso autorizado; processo trabalhista integral com provas, acordo/sentença e trânsito; benefício/DER/DIB/primeiro pagamento, requerimento administrativo/provas/ciência/exigências; testemunhas e conhecimento direto; finalidade do tempo, concomitâncias/RPPS e ações anteriores. Minimize dados pessoais de ex-colegas.

ROTEIRO COPIÁVEL
```
1. Classificar atividade e finalidade, distinguindo prova do vínculo, remuneração, carência e tempo. Lei8.213art55§3 exige início de prova material contemporânea, salvo caso fortuito/força maior na forma regulamentar. Não criar exceção geral para todo trabalhador rural à vedação de prova exclusivamente testemunhal. Extinção empresarial ou informalidade, isoladamente, não prova força maior nem dispensa documentos; regime rural exige cotejo próprio antes conclusão.
2. Inventariar CTPS íntegra, registros, recibos/holerites, FGTS, declarações fiscais próprias, documentos da época e acervo empresarial acessível. Indicar origem, contemporaneidade, autenticidade, alcance e contradições de cada item. Súmula75/TNU dá presunção relativa à CTPS idônea, não validade irrefutável ou prova automática de todos salários. FGTS não é sempre o único/melhor documento; declaração unilateral ou cadastro de empresa não prova automaticamente trabalho pessoal. Testemunhas podem complementar, não fabricar o início material.
3. Buscar acervo de sucessor, administrador judicial, sindicato ou órgão somente quando houver fundamento de guarda e acesso. Não presumir que TRT/sindicato possua fichas, nem que o segurado possa entrar no e-CAC da empresa. Distinguir obter documento próprio, requerer exibição e pedir a terceiro: nenhuma comunicação, transmissão ou uso de credenciais sem autorização. Não garantir recuperação de GFIP/eSocial/RAIS em canal não verificado.
4. Sentença trabalhista não é prova quase irrefutável perante INSS. Ler inteiro processo e distinguir julgamento instruído, revelia e homologação de acordo. Tema1188/STJ: acordo homologado, anotação e documentos derivados dependem de elementos contemporâneos aptos à demonstração do período para início material previdenciário, ressalvada exceção de caso fortuito/força maior. Não atribuir à tese alcance universal sobre toda modalidade de sentença sem fonte específica; efeitos perante não participantes e coisa julgada exigem exame próprio.
5. Separar demanda trabalhista e previdenciária, objetos, partes e competência; não impor JT prévia nem cumulação automática na Justiça Federal. Prescrição de créditos trabalhistas não encerra toda via trabalhista: CLTart11§1 excepciona ações de anotação para prova previdenciária. Não estender isso aos créditos pecuniários. Pretensão revisional previdenciária, prescrição de parcelas e interesse processual têm regime próprio: Temas350/975/1124 e atos posteriores essenciais devem ser cotejados, inclusive prova nova e exigências administrativas, antes de prazo ou termo financeiro concreto.
6. Não transferir automaticamente ao empregado obrigação de pagar GPS para comprar tempo que a empresa omitiu. Distinguir responsabilidade patronal, prova e regime da categoria (8212art33/8213art34). Indenização/complementação de CI exige atividade efetiva e fundamento próprio, não reclassificação fictícia do empregado. Nenhuma recomendação de recolher sem fonte e análise da utilidade/efeito em carência/tempo/base.
7. Competência previdenciária depende de matéria, partes, territorialidade e rito; não decidir JEF só pelo total de atrasados. Conferir valor da causa com parcelas pertinentes, exclusões e eventual delegação/competência acidentária. Se cabível, pedidos limitados ao reconhecimento para fins previdenciários e providências do INSS, benefício/revisão/diferenças apenas com requisitos e prova. Não presumir erro, urgência, resultado ou qualquer atraso devido. Encargos exigem EC136/regime temporal, não INPC+juros universal.
8. Entregar mapa de prova e lacunas, diligências lícitas, análise das vias e riscos, inclusive não ajuizar. Minuta somente quando sustentada, com fatos provados/alegados distintos e pedidos proporcionais. Tutela depende dos requisitos concretos da via; nenhum protocolo ou reconhecimento será afirmado sem confirmação.
CONTROLES ESSENCIAIS: conferir normas temporais, RPS/IN128 e justificação administrativa, CLT/competência/precedentes específicos, regras materiais do benefício e prazos. As teses e enunciados lidos não certificam todos acórdãos. Fonte essencial ausente impede conclusão concreta, cálculo, prazo ou minuta final dependente; registrar pendências. Não transmitir documentos, pedir exibição a terceiros, pagar, protocolar ou acessar sistemas sem autorização específica e revisão humana. Não atribuir fraude ou culpa à empresa sem prova.
```

## Dicas

• Falência ou encerramento não comprova, por si só, o vínculo nem dispensa início material.
• Tema1188/STJ afasta automatismo de acordo trabalhista e CTPS dele decorrente como prova; examinar elementos contemporâneos do processo.
• CLTart11§1 distingue anotação para fins previdenciários de cobrança de créditos; prescrição pecuniária não significa única via previdenciária remanescente.
• Não usar e-CAC de terceiros sem autorização nem inventar onde estão arquivos.
• Cotejo dirigido de art55/Tema1188/CLT11 não certifica todos procedimentos de justificação, regras rurais ou efeitos de julgados. Gates antes conclusão concreta preservados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100007 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
