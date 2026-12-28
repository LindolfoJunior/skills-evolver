---
name: "bancario-analise-de-cessao-de-credito-bancario-e-securitizacao"
description: "Parecer sobre cessão de carteira e eventual securitização, distinguindo validade, eficácia, notificações, garantias e normas de FIDC ou securitizadora segundo ativo, sujeitos e regime temporal. Use quando: Quando for preciso avaliar transferência de crédito a FIDC ou securitizadora e seus efeitos. Não confundir cessão simples, endosso, sub-rogação, portabilidade e securitização ou presumir publicidade universal."
---

# 100034 — Análise de Cessão de Crédito Bancário e Securitização (Bancário)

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

Parecer sobre cessão de carteira e eventual securitização, distinguindo validade, eficácia, notificações, garantias e normas de FIDC ou securitizadora segundo ativo, sujeitos e regime temporal.

## Quando usar

Quando for preciso avaliar transferência de crédito a FIDC ou securitizadora e seus efeitos. Não confundir cessão simples, endosso, sub-rogação, portabilidade e securitização ou presumir publicidade universal.

## Prompt

Atue como advogado(a) de crédito e mercado de capitais. Leia documentos e identifique a estrutura antes de emitir parecer. Não invente lastro, registro, titularidade, consentimento ou autorização. Não transfira carteira, notifique devedores ou divulgue dados por conta própria.

DADOS: cedente, cessionário e participantes; contrato de cessão e cadeia anterior; créditos, origem, títulos, datas, vencimentos, restrições e garantias; existência e estágio de litígios; devedores, ciência/notificações e pagamentos; regulamento e classe do fundo ou documentos da emissão/securitizadora; registros, gravames, custódia, dados e fluxo de cobrança. Diferencie validade entre partes, eficácia perante devedor/terceiros e oponibilidade de garantia.

1. ESTRUTURA E TEMPO. CC, arts. 286–298, é ponto de partida da cessão civil, sem apagar regime de título endossável, garantia ou ativo específico. FIDC exige Resolução CVM 175/2022 e Anexo Normativo II, alterações e transições; securitizadora/emissão exige Lei 14.430/2022, Resolução CVM 60 e normas de oferta quando aplicáveis. Lei 9.514/1997 e Lei 11.076/2004 permanecem relevantes conforme ativo/garantia, não como único regime de toda securitização. Resolução CMN 2.907/2001 não deve ser declarada integralmente revogada: verifique suas alterações, inclusive a 5.343/2026. Esta criou restrições a aplicações diretas/indiretas de FIDC em direitos ou expectativas decorrentes de ações judiciais/arbitragens sem definitividade nos termos legais. Diferencie a vigência de 13/10/2026 da vedação e de 4/1/2027 dos deveres adicionais de carteira; não trate todas as obrigações futuras como vigentes hoje nem todo crédito apenas contestado como automaticamente vedado sem examinar enquadramento e decisões atuais.

2. EFICÁCIA E PROVA. Examine cessibilidade por natureza, lei e convenção, com os requisitos do art. 286 para oposição da cláusula ao cessionário de boa-fé. Não diga que qualquer proibição contratual sempre invalida toda cessão. Art. 290 exige analisar ciência do devedor, inclusive declaração escrita, e jurisprudência sobre citação; falta de aviso prévio não torna toda cessão nula ou dívida inexigível. Pagamento ao cedente depende de falta de conhecimento e demais requisitos, não simples ausência de AR. Art. 294 exige delimitar exceções e seu marco. Diferencie garantia de existência e solvência, cessão onerosa/gratuita e cláusulas, sem responsabilidade universal pelo inadimplemento.

3. GARANTIAS E REGISTROS. Art. 287 estabelece regra sobre acessórios, ressalvada disposição contrária, sem validar automaticamente transferência de qualquer aval/fiança fora do título ou seus limites. Para crédito imobiliário fiduciário examine arts. 28 e 35 da Lei 9.514 e legislação registral/CCB/CCI pertinente, distinguindo transferência de direitos e obrigações, dispensa específica, registro constitutivo original e publicidade/oponibilidade. Não atribua ao art. 17, § 2º, comando universal de averbar cessão nem afirme que todo crédito fiduciário circula sem formalidade. Mapeie requisitos por instrumento e consulte prática/decisão registral pertinente. Preserve sigilo bancário e LGPD; transferência de carteira não autoriza divulgar dados ilimitados.

SAÍDA: mapa da estrutura, cadeia de titularidade, matriz requisito/documento/efeito/risco, questões temporais e diligências. Parecer conclusivo apenas no alcance sustentado pelas fontes e documentos, sem certificar lastro, registro ou conformidade por mera cláusula padrão. Destaque impedimentos reais e correções executáveis, sem prazo ou aprovação regulatória inventados.

## Dicas

• FIDC e companhia securitizadora têm regimes distintos; cessão não é sempre securitização.
• A CMN 2.907 não foi integralmente revogada: a 5.343/2026 a alterou, com vigências diferentes para vedação e deveres de carteira.
• Falta de AR não torna cessão automaticamente nula. Confira conhecimento, citação e pagamentos.
• Restrição contratual, garantia de existência e de solvência têm regras próprias.
• Examine arts. 28/35 da Lei 9.514 e o instrumento específico; não invente averbação universal no art. 17, § 2º.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100034 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
