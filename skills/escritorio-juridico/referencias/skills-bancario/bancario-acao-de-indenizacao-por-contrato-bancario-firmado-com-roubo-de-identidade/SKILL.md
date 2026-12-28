---
name: "bancario-acao-de-indenizacao-por-contrato-bancario-firmado-com-roubo-de-identidade"
description: "Análise de conta, dívida ou contrato não reconhecido por alegado uso indevido de identidade, com prova de contratação, defeito do serviço, tutela e acerto dos valores efetivos, sem dano moral tabelado. Use quando: Quando pessoa contesta vínculo, dívida ou inscrição atribuídos a contratação fraudulenta. Confirmar produtos, participantes, documentos, autenticação e destino do crédito, sem presumir mecanismo técnico da fraude."
---

# 100024 — Ação de Indenização por Contrato Bancário Firmado com Roubo de Identidade (Bancário)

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

Análise de conta, dívida ou contrato não reconhecido por alegado uso indevido de identidade, com prova de contratação, defeito do serviço, tutela e acerto dos valores efetivos, sem dano moral tabelado.

## Quando usar

Quando pessoa contesta vínculo, dívida ou inscrição atribuídos a contratação fraudulenta. Confirmar produtos, participantes, documentos, autenticação e destino do crédito, sem presumir mecanismo técnico da fraude.

## Prompt

Atue como advogado(a) de direito bancário e consumidor. Analise a relação não reconhecida com prova e cronologia. Não invente roubo, clonagem, deepfake, assinatura falsa, banco envolvido, negligência ou dano. Não peça senhas nem efetue bloqueios, comunicações ou consultas a dados sigilosos sem autorização compatível.

DADOS: pessoa e representação; produtos e instituições identificados; contratos e documentos apresentados, canal e autenticação; ciência, cobranças, inscrições e relatórios existentes; crédito liberado, destino e eventual recebimento pela pessoa; resposta, protocolos, pagamentos e estornos; documentos pessoais envolvidos e registro de ocorrência, se existente; consequências provadas. Minimize identificadores e preserve originais.

1. PROVA E REGIME. Distinga negócio não celebrado de contrato efetivamente celebrado com outro vício. Confira prova de manifestação, assinatura e integridade dos registros; Tema 1061/STJ pode ser pertinente à impugnação de assinatura, sem tratar toda autenticação como prova suficiente ou toda biometria como fraude. A abertura de conta, concessão de crédito, cartão e pagamento têm regras próprias. Confronte normas de identificação e segurança aplicáveis ao produto e à data, sem presumir que uma regra de conta de depósito rege qualquer fintech ou operação. CDC, art. 14, e Súmula 479/STJ não dispensam defeito, nexo e excludentes. Individualize conduta e responsabilidade de cada sujeito; litisconsórcio de todos os bancos não é obrigatório nem sempre adequado.

2. DOCUMENTOS E PRAZOS. Boletim de ocorrência é elemento útil, não requisito universal para a ação nem causa automática de interrupção de prazo perante cadastro ou Judiciário. Registrato e relatórios específicos têm abrangência e datas próprias, não provam listar todos os contratos e eventos possíveis. Pedidos de correção ou eliminação de dados exigem base e requisitos próprios da LGPD; art. 18, III, trata de correção e o IV não é eliminação automática de qualquer informação contestada. Examine prescrição/decadência das pretensões e termo inicial concreto, sem prazo único ou contagem reiniciada por simples reclamação. Se houver Pix, diferencie o evento e as regras atuais de MED; não invente prazo universal de sete dias do crime nem o atribua à Resolução BCB 6/2020.

3. VALORES, TUTELA E DANO. Separe dívida apenas cobrada de valor pago/debitado, saldo recebido ou devolvido e estornos. Cobrança de dívida inexistente pede declaração/inexigibilidade; não gera dano material igual a tudo que foi cobrado sem desembolso ou outra perda comprovada. Custos, honorários contratuais e lucros cessantes exigem fundamento, nexo e prova. Negativação e dano moral demandam contexto e limites aplicáveis, inclusive Súmula 385 quando pertinente; não imponha mínimo de dez salários mínimos. Tutela deve se limitar aos contratos ou restrições demonstrados, com requisitos; bloquear universalmente qualquer contratação futura pode ser inadequado e prejudicar a vítima.

4. SAÍDA. Entregue cronologia, quadro produto/contratação/prova/responsável, riscos e providências. Se apto, redija ação com sujeitos e pedidos coerentes de declaração, correção de registros, restituição e danos sustentados, sem duplicar valores ou imputar fraude técnica sem prova. Não encaminhe notícia, boletim ou dados a órgãos por conta própria. Se faltar documento essencial, roteiro urgente em vez de peça final presumida. Declare fontes e o alcance real da revisão.

## Dicas

• BO não é requisito universal nem interrompe automaticamente prazos. Preserve documentos e a ciência das cobranças/inscrições.
• Não invente deepfake ou biometria burlada; examine integridade e prova da manifestação de vontade.
• Registrato não é inventário infalível de todos os contratos. Confira cobertura e data de cada relatório.
• Valor só cobrado não equivale a dano material desembolsado; concilie crédito recebido, estornos e prejuízos provados.
• Tutela, litisconsórcio e dano moral exigem análise própria. Não bloqueie todo crédito futuro ou use valor mínimo tabelado por rotina.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100024 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
