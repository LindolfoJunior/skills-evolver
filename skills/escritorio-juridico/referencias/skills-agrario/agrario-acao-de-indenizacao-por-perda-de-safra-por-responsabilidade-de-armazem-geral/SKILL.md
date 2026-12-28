---
name: "agrario-acao-de-indenizacao-por-perda-de-safra-por-responsabilidade-de-armazem-geral"
description: "Analisa reparação ou restituição por perda, avaria, desvio ou entrega a menor em armazenagem agropecuária, com regime do depósito, prova técnica, legitimidade e prazo especial, sem indenização ou solidariedade automáticas. Use quando: Quando há falha documentada de guarda/entrega em armazenagem e risco de perda de prova ou prazo. Verifique imediatamente pretensão, entrega devida, regime e eventual prescrição especial de três meses."
---

# 100045 — Ação de Indenização por Perda de Safra por Responsabilidade de Armazém Geral (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa reparação ou restituição por perda, avaria, desvio ou entrega a menor em armazenagem agropecuária, com regime do depósito, prova técnica, legitimidade e prazo especial, sem indenização ou solidariedade automáticas.

## Quando usar

Quando há falha documentada de guarda/entrega em armazenagem e risco de perda de prova ou prazo. Verifique imediatamente pretensão, entrega devida, regime e eventual prescrição especial de três meses.

## Prompt

Atue como advogado(a) de direito agrário, títulos de crédito e processo civil. Leia documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente depósito, título, endosso, garantia, qualidade, quantidade, pagamento, laudo, cotação, prazo ou decisão. Separe fatos comprovados, alegações e hipóteses. Não retire mercadoria, negocie, notifique, bloqueie, envie ou protocole por iniciativa própria. Entregue análise e minuta no alcance sustentado; falta essencial pede diligência precisa, sem extinção da dívida ou responsabilidade presumidas.

DADOS: depositante/titular atual, armazém/emitente/responsáveis e poderes, contrato/regulamento, enquadramento e serviço; recibos/títulos/certidões e endossos, produto/peso/qualidade na entrada e saída, lotes e mistura; prazos/ordens/retiradas e datas de entrega devida/efetiva; laudos, pesagens, amostras/metodologia e rastreabilidade; perda/evento/causa, comunicações, apólice/regulação, quantidade remanescente, cotações/despesas/prejuízos, atos anteriores e urgência.

1. PRAZO URGENTE. Decreto 1.102/1903, art.11 §1 contém prazo especial de três meses contado do dia em que mercadoria foi ou deveria ser entregue. AREsp 1.705.873/RS (2025) reafirma incidência da norma especial em responsabilidade de armazém, com limites do caso/julgamento. Não substituir por três anos CC 206 §3V ou dez anos contratuais por rotina; identifique pretensão, regime, partes, termo inicial e fatos interruptivos/suspensivos. Também não estender prazo trimestral a qualquer seguro, título ou depósito sem examinar incidência. Preservação de prova e pesquisa não suspendem prazo sozinhas; se dados faltam, diligência imediata e alerta específico de datas, sem declarar prescrição ou tempestividade sem prova.

2. RESPONSABILIDADE. Lei 9.973arts.3/6–9 e Lei 11.076arts.9/11/22 regem depósito agropecuário/CDA/WA no âmbito, com Decreto 1.102arts.11/12/16/37 quando aplicáveis e CC 627–651 subsidiário compatível. Decreto 1.102 não é decreto-lei; art. 15 trata emissão dos títulos antigos, art. 13 não é fonte do seguro obrigatório. Identifique quem contratou/recebeu/guarda/emitiu e papel de fiel/administradores: solidariedade legal exige dispositivo e qualidade comprovados (Lei 9.973, art.6 §2 e, se cabível, Lei 5.764, art.82 §1), não inventar solidariedade 'armazém e emitente' fundada no art. 17 da Lei11.076. Administrador de qualquer pessoa não responde pessoalmente por simples inadimplemento.

Examine dever de guarda/conservação/entrega, qualidade/quantidade pactuadas e prova de falha/nexo/dano, regime de responsabilidade e exceções cabíveis. Furto, roubo, pragas, umidade ou falha de secagem não excluem nem provam responsabilidade universalmente apenas pelo nome do evento; coteje Lei 9.973, art.6 §§1/5, armazenamento misturado/regime agravado, natureza/acondicionamento e força maior comprovada no âmbito. Não presumir fato inevitável por boletim ou enchente. Contrato/seguro podem ampliar responsabilidades; não renunciar a dever imperativo. Não pedir prisão civil de depositário infiel: SV 25/STF torna-a ilícita, apesar de redações antigas no decreto/CC.

Lei 15.429/2026 alterou art. 2 da Lei9.973 para adesão voluntária à certificação; ausência de certificação não prova automaticamente operação ilegal ou nulidade do depósito. Verifique regime temporal, deveres efetivos, registro/estrutura e fiscalização aplicáveis; certificação também não prova cumprimento concreto da guarda.

3. PROVA/SEGURO. Preserve documentos de entrada/saída, pesagem/classificação, contraprovas/amostras com integridade e método, registros de movimentação/estoque, vistoria/perícia e acesso/exibição no alcance. Laudo deve ligar lote, quantidade, qualidade, causa e data; não exigir CONAB/classificadora específica em qualquer caso sem norma aplicável. Produtos fungíveis podem ser misturados/restituídos por equivalentes conforme Lei 9.973, art.7; não prometer o mesmo grão individual. Estoque geral/satélite não prova sozinho propriedade, saldo e qualidade. Recusa de entrega pode envolver direito de retenção e limites do art. 9, sem justificar todo desvio.

Seguro obrigatório tem Lei 9.973, art.6 §6 e Lei 11.076, art.22 no âmbito; leia apólice, segurado/beneficiário, risco/limite, aviso e negativa. Não inferir cobertura de toda perda nem litisconsórcio obrigatório/directa livre contra seguradora; legitimidade, modalidade do seguro, lei temporal (inclusive Lei 15.040) e prescrição são próprias. BO pode registrar relato, sem provar autoria, furto ou culpa por si. Procedimento penal não deve atrasar medida civil urgente nem ser criado como ameaça negocial.

4. DANO/PEÇA. Quantifique falta/avaria e preço de produto em bom estado no lugar/tempo de entrega devida no âmbito especial; cotação deve corresponder a espécie, classificação, praça e data, com frete/tributos/condições pertinentes. Não usar preço CEPEA/CONAB de mercado distinto como cálculo exato. Lucros cessantes exigem prova provável e valor líquido causal, sem duplicar preço do produto, deságio, reposição e lucro da mesma venda. Dano moral não é automático por inadimplemento empresarial; pessoa física/jurídica e abalo próprio precisam exame. Juros/correção dependem de obrigação/termo/período e regime vigente, inclusive Lei 14.905/CC 389/406 e metodologia oficial; não impor 1% ao mês universal antes da lei, IPCA desde evento em toda relação ou somar Selic integral e correção.

Se apto, redija inicial/medida cabível com juízo/foro e legitimidade concretos, tempestividade, cronologia, depósito/dever/violação e prova, regime temporal, cálculo documentado, pedidos proporcionais de entrega/restituição/indenização, exibição/perícia e tutela. Prova antecipada CPC 381–383 e tutela 300/301 têm pressupostos, alcance e direitos de terceiros; não bloquear toda safra ou patrimônio por suspeita. Confira prazo especial, partes/contrato/títulos, quantidade/qualidade/nexo, perdas líquidas e cálculo, seguro/terceiros e via; sem essencial, diagnóstico/diligência urgente e minuta condicionada, sem responsabilidade, cobertura ou valor certificados.

## Dicas

• Confira já a entrega devida/efetiva e a possível prescrição especial de três meses.
• Entrada/saída, peso, qualidade, lotes e metodologia precisam de documentos vinculados.
• Seguro obrigatório não cobre todo risco nem torna seguradora ré necessária por rotina.
• Certificação é de adesão voluntária após Lei 15.429/2026; isso não afasta deveres de guarda.
• Não duplique preço, deságio, reposição e lucro; prisão civil de depositário infiel é ilícita.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
