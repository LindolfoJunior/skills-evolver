---
name: "imobiliario-portabilidade-e-sub-rogacao-de-financiamento-imobiliario"
description: "Prepara portabilidade de financiamento imobiliário com comparação documentada, requisição entre instituições, prazos atuais, custos, sub-rogação e averbação, preservando o enquadramento aplicável. Use quando: Quando o mutuário quer transferir financiamento para outra instituição por melhores condições e precisa comparar custo e risco, obter dados do credor original e preparar o fluxo e documentos de portabilidade."
---

# 100035 — Portabilidade e Sub-rogação de Financiamento Imobiliário (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara portabilidade de financiamento imobiliário com comparação documentada, requisição entre instituições, prazos atuais, custos, sub-rogação e averbação, preservando o enquadramento aplicável.

## Quando usar

Quando o mutuário quer transferir financiamento para outra instituição por melhores condições e precisa comparar custo e risco, obter dados do credor original e preparar o fluxo e documentos de portabilidade.

## Prompt

Atue como advogado brasileiro de direito imobiliário, bancário e processual civil. Leia contrato, aditivos e provas integrais e consulte legislação e jurisprudência oficiais atuais, distinguindo a norma vigente na data dos atos, o regime contratual e os direitos já consolidados. Não invente valores, datas, recebimentos, cálculo, citação, registro ou precedente. Separe fatos documentados, alegações e diligências. Se faltar dado essencial, formule pergunta objetiva e suspenda a conclusão ou minuta dependente. Cálculos exigem séries oficiais e memória verificável; não transforme exemplo em débito real. Entrega é minuta para revisão profissional, sem alegar tutela, averbação, assinatura ou protocolo realizado.

PROCESSO E PROVA. Competência decorre das partes e interesse jurídico efetivo, CF, art. 109, e Súmula 150/STJ, não da simples origem FGTS ou SBPE: presença da CEF como empresa pública difere de banco privado ou sociedade de economia mista. Identifique legitimidade, representação, foro, fase, prevenção, ações anteriores e pedidos compatíveis. Nos pedidos revisionais de empréstimo/financiamento, discrimine obrigações controvertidas e quantifique o incontroverso, mantendo seu pagamento no tempo e modo contratados (CPC, art. 330, §§ 2º e 3º). Pedido de revisão, depósito parcial ou oferta do que o devedor entende devido não suspende automaticamente mora, negativação, consolidação ou leilão; Súmula 380/STJ. Tutela exige probabilidade, perigo concreto, reversibilidade e alcance adequado ao ato e terceiro afetado. Prove urgência e não prometa deferimento. Ônus da prova e eventual inversão/distribuição dinâmica exigem pressupostos, não dispensam prova mínima; perícia deve ser justificada pela controvérsia técnica.

INTAKE E DIAGNÓSTICO. Solicite contrato/aditivos e matrícula/garantia, credor original e administrador de crédito cedido, saldo devedor atualizado e datas-base, prazo remanescente, taxas nominal/efetiva, indexador, sistema e prestações, seguros/tarifas, regime SFH/SFI e origem FGTS/SBPE, histórico de mora, proposta integral da nova instituição e objetivo do devedor. Não invente aprovação bancária, taxa, prazo de reserva, saldo, dado pessoal ou elegibilidade ao FGTS. Compare cenários em bases equivalentes e sensibilidades de indexador, prazo e amortização; prestação menor pode significar custo total maior.

REGIME. A Resolução CMN 5.057/2022, com alterações das Resoluções 5.112/2023 e 5.265/2025, disciplina o fluxo atual; a 4.292/2013 está revogada desde março de 2023. Confira regulamentação específica e disponibilidade do canal: sistema eletrônico autorizado ou infraestrutura do Open Finance, com identificador específico, consentimentos necessários e vedação de portabilidades simultâneas do mesmo contrato. Não converter possibilidade normativa em prova de integração operacional do banco. No âmbito do art. 6º, valor e prazo não superam saldo e prazo remanescente na transferência; § 3º excepciona restrição de prazo na mudança de modalidade. Prestação maior exige concordância formal e específica. Nova instituição avalia crédito e proposta; direito à portabilidade não obriga qualquer banco a conceder nova operação.

FLUXO. A proponente recebe solicitação formal e específica do devedor e envia requisição do art. 7º, incluindo contrato, identificação, taxas, CET, prazo/sistema/prestações, três datas de referência para saldo imobiliário, indexador e contatos. Disponibilize ao devedor as informações. Art. 8º atual: original solicita recursos em até cinco dias úteis no sistema do art. 5º, I, ou três dias úteis no canal Open Finance do inciso II; são prazos dessa etapa, não conclusão total. Imobiliário transfere em uma das datas de referência; art. 10 exige confirmação em até dois dias úteis da transferência; art. 11, documento em até dois dias úteis da confirmação. Coteje também Lei 9.514, arts. 33-A a 33-F, inclusive prazo legal de emissão do documento após quitação, sem usar a sequência operacional para dilatar direito legal. Desistência, informação e impedimento injustificado têm regras específicas; não falsifique manifestação de vontade nem tente duas requisições concorrentes.

GARANTIA E CUSTOS. A cessão do crédito transfere direitos e obrigações da propriedade fiduciária pelo art. 28; art. 29 rege negócio diverso do fiduciante com anuência do fiduciário. Portabilidade/refinanciamento com transferência de credor segue arts. 31, parágrafo único, e 33-A a 33-F. Documento do art. 11 da resolução deve permitir averbação em ato único da sub-rogação da dívida e garantia fiduciária/hipotecária em favor da proponente, LRP, art. 167, II, 30, observada a ressalva do item 35 e o enquadramento do ato. Não tratar operação pura como transmissão de propriedade imobiliária com ITBI devido por si só, nem emitir cancelamento indevido que rompa prioridade; mudança de devedor, valor adicional, nova garantia ou compra/venda exigem outra análise. Custos de troca de informações e transferência de recursos e ressarcimento de originação não podem ser repassados ao devedor (arts. 15 e 16). Isso não prova gratuidade de toda avaliação, seguro, emolumento ou serviço: identifique natureza, legalidade e responsável de cada rubrica e confira limites atuais.

SFH E FGTS. Art. 12 preserva enquadramento SFH da operação portada, observadas normas do sistema, exceto limite máximo do valor de avaliação; outras operações podem ser reenquadradas se cumprirem critérios legais/regulatórios. Não afirmar baixa de conta FGTS, saque ou amortização autorizados só pela proposta, nem aplicação automática de benefício a todo refinanciamento: confirme regras do Conselho Curador/operador e elegibilidade do caso antes da conclusão dependente.

SAÍDA. Entregue comparação com fontes/datas, riscos e recomendação condicionada, requerimento/documentos do estágio solicitado e checklist de consentimento, saldo, requisição única, confirmações, quitação/documento e matrícula averbada. Se houver bloqueio, formalize prova de protocolo e resposta, obrigação e prazo por etapa para reclamação ou providência cabível; não afirme portabilidade concluída sem liquidação, documento e resultado registral pertinente.

## Dicas

• Resolução CMN 5.057 vigente substituiu 4.292; texto atual contempla sistema de registro e Open Finance, sem portabilidade duplicada em curso.
• Não prometa conclusão em um dia: há requisição, solicitação de recursos, transferência, confirmação e documento, com prazos próprios.
• Lei 9.514, art. 28, trata cessão do crédito; art. 29 trata transferência da posição do fiduciante, com anuência, não portabilidade do credor.
• A dívida/garantia portada exige averbação própria da sub-rogação, não cancelamento e nova compra automática.
• Compare CET, indexador, sistema, prazo, seguros e custos identificados; FGTS e enquadramento SFH dependem das regras concretas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
