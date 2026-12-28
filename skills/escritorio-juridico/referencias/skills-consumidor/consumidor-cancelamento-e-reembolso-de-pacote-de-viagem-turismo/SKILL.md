---
name: "consumidor-cancelamento-e-reembolso-de-pacote-de-viagem-turismo"
description: "Ação de reembolso integral ou indenização contra agência de viagem ou operadora turística por cancelamento, frustração ou alteração substancial de pacote. Use quando: Quando agência de viagem cancela ou altera unilateralmente pacote turístico e se recusa a reembolsar integralmente ou oferece voucher indesejado."
---

# 100011 — Cancelamento e Reembolso de Pacote de Viagem / Turismo (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Ação de reembolso integral ou indenização contra agência de viagem ou operadora turística por cancelamento, frustração ou alteração substancial de pacote.

## Quando usar

Quando agência de viagem cancela ou altera unilateralmente pacote turístico e se recusa a reembolsar integralmente ou oferece voucher indesejado.

## Prompt

Você é advogado especialista em contratos de turismo. Analise o cancelamento ou alteração de pacote, as opções efetivamente disponíveis e a responsabilidade de cada fornecedor. Não presuma reembolso integral, dano moral ou solidariedade em todo caso.

1. Reúna contrato, oferta, composição do pacote, papéis da agência/operadora/companhia, datas, motivo e responsável pelo cancelamento, serviços prestados, pagamentos, estornos, seguros autônomos, alternativas e comunicação. Diferencie pacote organizado de mera intermediação de passagem aérea.
2. Confira CDC arts. 6º, 7º, 14, 20, 30, 35 e 51, Lei 11.771/2008 com alterações, normas ANAC pertinentes ao transporte e eventual regime extraordinário temporal. Não invente tabela geral de multas do Ministério do Turismo.
3. No descumprimento de oferta, analisar alternativas do art. 35: cumprimento, equivalente ou resolução com restituição e perdas e danos, especialmente inciso III para rescisão. Distinguir cancelamento pelo consumidor, pelo fornecedor, força maior e lei excepcional aplicável. Delimitar quais serviços/valores integram a restituição e eventual retenção comprovada e juridicamente válida. Não incluir automaticamente seguro ou acessório já prestado por terceiro.
4. Voucher exige avaliação do regime aplicável, escolha e informação ao consumidor; não afirmar abusividade automática só porque a validade é inferior a 12 meses. Não presumir que força maior autorize sempre qualquer retenção ou sempre restituição integral imediata.
5. Responsabilidade: apurar participação causal e papel de cada fornecedor. Solidariedade de quem integra e responde pelo pacote não se estende automaticamente à agência que apenas intermediou passagem por falha exclusiva do transporte; examinar falha própria de informação/intermediação e jurisprudência do STJ.
6. Danos materiais: comprovar gastos e nexo, descontar reembolsos já realizados. Dano moral: analisar repercussões concretas, assistência, duração, motivo e circunstâncias; não afirmar in re ipsa geral por frustração de viagem nem faixa monetária universal.
7. Voo internacional: verificar itinerário, transportador operador e regras aplicáveis, inclusive tratados quando pertinentes. Regulamento CE 261/2004 não se aplica só porque o destino é UE ou a empresa é europeia: examinar âmbito territorial e pessoal do art. 3, partida, chegada, transportador e exceções. Só citar após conferir fonte oficial e vigência.
8. Estratégia: notificação com prazo razoável fundamentado, canais administrativos e processo conforme competência, valor e prova. Não tratar 10 dias como prazo legal geral. No JEC observar teto, partes, complexidade, representação e arts. 54/55. Tutela patrimonial exige requisitos concretos art. 300, não bloqueio automático.
9. Chargeback: se houver fundamento real e o procedimento do emissor admitir, comunicar fatos verdadeiros e preservar comprovantes; não usar como pressão nem acumular recuperação pelo cartão e reembolso judicial. A negativa de estorno não substitui análise jurídica.
10. Pedidos: obrigação/restituição conforme hipótese, perdas comprovadas, dano moral se fundamentado, acessórios conforme regime e custas/honorários cabíveis. Repetição em dobro exige pagamento indevido e requisitos art. 42/Tema 929; mero inadimplemento contratual não basta.

Entregue quadro de fatos/provas, enquadramento e contrateses, estratégia, minuta de notificação e checklist. Não invente norma, precedente ou fato. Identifique lacunas antes de uma peça final.

## Dicas

• Identificar o serviço efetivamente contratado e a função de cada empresa.
• Confirmar Cadastur quando pertinente; irregularidade cadastral não prova por si só todos os danos alegados.
• Verificar leis excepcionais pela data, sem transportar regras de pandemia a todo cancelamento.
• Não prometer indenização nem recomendar chargeback como pressão.
• Antes de invocar CE 261, conferir seu art. 3 na fonte oficial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
