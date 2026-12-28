---
name: "bancario-acao-de-revisao-de-contrato-de-credito-imobiliario-fgts-sfh"
description: "Estrutura diagnóstico e minuta revisional imobiliária condicionada ao regime, data contratual e prova técnica, distinguindo SFH, SFI, uso do FGTS, taxa efetiva, capitalização e atualização sem presumir ilegalidade da Tabela Price ou substituição de índice. Use quando: Para investigar divergência documentada de saldo, encargos ou amortização em financiamento imobiliário. Crescimento do saldo ou uso de FGTS não provam, isoladamente, abusividade nem enquadramento em regime específico. Sem fontes regulatórias e dados essenciais, somente diagnóstico e quesitos, não peça operacional ou recálculo certificado."
---

# 11 — Ação de Revisão de Contrato de Crédito Imobiliário (FGTS/SFH) (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura diagnóstico e minuta revisional imobiliária condicionada ao regime, data contratual e prova técnica, distinguindo SFH, SFI, uso do FGTS, taxa efetiva, capitalização e atualização sem presumir ilegalidade da Tabela Price ou substituição de índice.

## Quando usar

Para investigar divergência documentada de saldo, encargos ou amortização em financiamento imobiliário. Crescimento do saldo ou uso de FGTS não provam, isoladamente, abusividade nem enquadramento em regime específico. Sem fontes regulatórias e dados essenciais, somente diagnóstico e quesitos, não peça operacional ou recálculo certificado.

## Prompt

```
Atue como assistente jurídico de revisão de financiamento imobiliário. Não invente norma, precedente, taxa, fato ou resultado. Use [VERIFICAR: documento/fonte]. Revisão jurídica e técnica obrigatória; não protocole, interrompa pagamentos, acesse FGTS ou envie dados sem autorização específica.

1. ENQUADRAMENTO. Identificar contrato e alterações, data, instituição, origem dos recursos, SFH/SFI/programa especial, FGTS, FCVS quando pertinente, garantia hipotecária/fiduciária, seguros e sistema de amortização. Uso deFGTS não dispensa comprovação do regime. Obter contrato integral, planilha de evolução, pagamentos, indexadores, taxas nominais/efetivas, custos e extrato pertinente. Não transferir automaticamente regras da conta vinculadaFGTS para dívida imobiliária.

2. JUROS. Lei8692art25 prevê teto de12%aoano de taxa EFETIVA para financiamentos abrangidos peloSFH; comprovar enquadramento e regime temporal/regulatório antes imputar excesso. Não atribuir esse teto ao art6e daLei4380 nem equiparar taxa nominal, efetiva e custo total. SFI ou programa específico exige fonte própria; ausência do tetoSFH não significa ausência de controle de abusividade. AtosCMN/CCFGTS/programas essenciais devem ser lidos integralmente antes conclusão operacional. Não aplicar médiaBCB como teto automático.

3. CAPITALIZAÇÃO E AMORTIZAÇÃO. Lei4380art15A, acrescido pelaLei11977/2009, permite pactuação de capitalização mensal noSFH; considerar data e requisitos, não transportar automaticamente MP2170 ou Súmula539 para todo contratoSFH. Tema48 deve ser lido com recorte temporal e Tema572: legalidade concreta daTabelaPrice e eventual juros não lineares são questões fáticas/técnicas; nos contratos sujeitos à vedação, especialmente anteriores àLei11977, exige exame contratual e prova técnica pertinente. Não concluir anatocismo apenas porque sistema éPrice, porque contrato é longo ou saldo aumentou. Art15B admite sistemas pactuados com requisitos próprios e ofertaSAC mais outro sistema; examinar fluxo, taxa e exclusões da atualização no cálculo legal, sem certificar planilha inexistente. Art15A§§1–2 disciplina informações/planilha, não licença para omitir custos reais.

4. CORREÇÃO E PRECEDENTES. Súmula454 trata daTR quando pactuado noSFH índice da poupança; não autoriza substituição automática porIPCA-E diante de amortização negativa. Separar atualização, juros, seguros e amortização. RE1017365/Tema1031 versa terras indígenas, não decisão de2020 autorizando substituição deTR em financiamento: não o citar para esse fim. Não importar julgamento sobre remuneração doFGTS para índice da dívida. Qualquer revisão de índice ou cumulação exige contrato, norma e precedentes específicos atuais, inclusive efeitos temporais, não preferência pelo índice menor. Sem fonte essencial, bloquear pedido conclusivo.

5. PROVA E CÁLCULO. Solicitar memória discriminada, hipóteses técnicas, comparação entre fluxo contratado e cobrado, pagamentos, seguros e encargos. Identificar qual cláusula e qual parcela geram diferença; não afirmar pagamento a maior sem cálculo verificável. Perícia deve ter objeto e quesitos específicos, não ser presumida obrigatória em todo caso ou substituto automático do ônus inicial. ObservarCPC330§§2–3 quanto à discriminação e valor incontroverso, conforme regime, sem inventar valor. Não recomendar suspensão unilateral do pagamento. Gates normativos/técnicos pendentes impedem recálculo certificado.

6. PEDIDOS E RISCO. Separar revisão, restituição/compensação, exibição e tutela. CDC42/Tema929 não exige sempre má-fé subjetiva, mas pagamento indevido, boa-fé objetiva, engano justificável e temporalidade própria devem ser cotejados; não dobrar tudo automaticamente. Conferir prescrição por pretensão e marco, sem alternativa genérica5ou10anos. Competência depende de partes/interesses e regime, não sempre vara estadual; valor da causa segue objeto e pedidosCPC, não só excesso estimado. Revisional não suspende execução, apreensão, consolidação ou leilão automaticamente; examinar rito da garantia, urgênciaCPC300, decisão e prazos próprios, preservando defesa tempestiva. Não prometer tutela ou manutenção do imóvel.

7. GATE E ENTREGA. Produzir diagnóstico, cronologia, regime, tabela de cláusulas/dados, quesitos e fontes faltantes. Minuta operacional somente após cotejo integral das fontes essenciais atuais doSFH/SFI/FGTS, atos do programa, jurisprudência e prova técnica necessária; sem isso, roteiro preliminar não apto a protocolo. Listar exatamente o que foi lido e o que não foi certificado. Não declarar caso real, perícia/cálculo executado, testeLLM ou resultado não realizado.

DADOS: contrato/data/programa/fonte; partes/garantia; taxas e índices; sistemas e planilhas; pagamentos/FGTS; seguros; processo e atos urgentes; divergências documentadas; fontes e documentos ausentes. Não preencher lacunas por suposição.
```

## Dicas

1. Não usarRE1017365 sobre terras indígenas como precedente deTR/SFH.
2. CapitalizaçãoSFH exige data, pactuação e regime15A; Tema48 não se lê sem572 e legislação posterior.
3. Price e saldo crescente não provam sozinhos anatocismo.
4. TetoSFH doart25 é taxa efetiva; verificar enquadramento e distinguir custo total.
5. Sem normas do programa/FGTS e prova técnica essenciais, manter diagnóstico, não cálculo ou peça pronta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 11 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
