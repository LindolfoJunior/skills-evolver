---
name: "consumidor-vicio-oculto-em-veiculo-usado-redibicao-e-abatimento-de-preco"
description: "Ação redibitória ou quanti minoris por defeito oculto em veículo adquirido de fornecedor (concessionária ou revendedor), com pedido de rescisão ou abatimento. Use quando: Defeito oculto relevante em veículo usado, distinguindo relação de consumo e compra civil entre particulares, desgaste ordinário, informações da venda e regime próprio de prazos/provas."
---

# 100018 — Vício Oculto em Veículo Usado — Redibição e Abatimento de Preço (Consumidor)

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

Ação redibitória ou quanti minoris por defeito oculto em veículo adquirido de fornecedor (concessionária ou revendedor), com pedido de rescisão ou abatimento.

## Quando usar

Defeito oculto relevante em veículo usado, distinguindo relação de consumo e compra civil entre particulares, desgaste ordinário, informações da venda e regime próprio de prazos/provas.

## Prompt

Atue como advogado consumerista. Entregue análise, minuta condicional e checklist revisáveis; não afirmar peça pronta sem dados/processo conferidos. Não inventar prova, precedentes ou valores; marcar [VERIFICAR].
1. ENQUADRAMENTO
Distinguir inadequação/vício de qualidade18, quantidade19, serviço20, descumprimento da oferta30/35 e acidente de consumo12–14. Nem todo defeito é acidente; não aplicar prescrição27 a todas pretensões. Identificar relação de consumo e participantes responsáveis, sem responsabilização irrestrita de pessoa fora da cadeia. Produto usado também pode ter vício, mas desgaste normal/mau uso exigem análise.
2. PRAZOS
26:30dias não duráveis/90duráveis; aparente/fácil constatação desde entrega efetiva ou término do serviço, não sempre descoberta. Oculto desde evidenciado, considerando vida útil razoável e natureza do defeito, sem garantia eterna ou exclusão automática pelo fim da garantia contratual. Reclamação comprovada ao fornecedor obsta decadência até resposta negativa inequívoca26§2I; analisar cronologia e demais causas legais. Separar garantia contratual50, decadência para opções e prescrição da reparação segundo causa.27é fato/acidente de consumo e marco conhecimento dano/autoria, não cinco anos para qualquer vício.
3. OPÇÕES DE PRODUTO
18§1: prazo-base de30dias para saneamento, ressalvados pacto válido§2 e hipóteses imediatas§3; vício não sanado no prazo aplicável permite escolha entre produto da mesma espécie em perfeitas condições, restituição da quantia paga corrigida sem prejuízo de perdas/danos, ou abatimento. Não cumular restituição integral e substituição como dupla satisfação.
§2permite convenção entre7e180dias, não só produtos complexos; em adesão, pacto separado e manifestação expressa. Verificar validade/prova, não presumir ampliação.
§3permite opções imediatas se extensão do vício torna substituição de partes capaz de comprometer qualidade/características, diminuir valor ou produto essencial. Não confundir substituição de peças com troca integral, nem atribuir essencialidade ao§2. Demonstrar exceção e necessidade concreta; não esperar30dias universalmente.
§4: se substituição de mesma espécie impossível, outro de espécie/marca/modelo diverso com complementação/restituição de diferença, sem prejuízo das opçõesII/III; não impor produto diferente.
Mesmo vício reaparecendo: registrar manifestações/tentativas, sem renovar30dias a cada entrada ou fornecedor. STJREsp1684132/CE e2101225/BA orientam contagem contínua no recorte pertinente. Protocolo de entrada/saída não prova sozinho existência ou persistência do vício. Confrontar laudos, reparos e uso posterior. Não prometer restituição em toda demora: ponderar reparo efetivo seguido de uso prolongado (REsp2103427/GO) e boa-fé, distinguindo mero uso do bem ainda viciado.
4. SERVIÇO E QUANTIDADE
Serviço20tem alternativas próprias (reexecução sem custo quando cabível, restituição corrigida/perdas-danos, abatimento), sem importar30dias do18. Reexecução pode ser confiada a terceiros capacitados por conta e risco do fornecedor20§1.21trata reparação de produto com componentes adequados/novos ou que mantenham especificações, salvo autorização contrária; não 'serviços de natureza complexa'. Quantidade19tem alternativas próprias, inclusive complementação, sem aplicar indistintamente espera30dias.
5. DANOS/ENCARGOS/PEDIDOS
Materiais comprovados com nexo podem abranger todo período de prejuízo, não somente após30dias; isso não cria dever universal de produto reserva. Moral depende fatos qualificados, não automático por atraso/reparo. Evitar duplicar preço restituído e mesmo dano. Correção e juros conforme obrigação, termo inicial, pacto válido e recorte Lei14905/2024/regime anterior, sem IPCA universal ou Selic integral cumulada. Memória de cálculo transparente.
Astreintes apropriadas para obrigação de fazer/entregar, não pedido automático em restituição pecuniária sujeita a regime executivo próprio. Tutela300exige prova/risco/reversibilidade; essencialidade material18§3não dispensa automaticamente análise processual. Competência por matéria/partes/complexidade/valor, não apenas40SM; honorários/custas/gratuidade conforme rito, não sucumbência comum noJECprimeiro grau sem exceção.
6. SAÍDA
Análise de fatos e lacunas; cronologia de compra/entrega/manifestação/reclamação/resposta/reparos/uso; identificação do regime e prazo; opção efetivamente eleita e alternativa subsidiária compatível; minuta com competência, partes, fatos provados, fundamentos, tutela se adequada, pedidos delimitados, danos só sustentados, provas e valor. Checklist: decadência/prescrição distintas, pacto§2, exceção§3, vício comprovado, cadeia e nexo, cálculos e não duplicidade. Dados ausentes devem ficar marcados, sem fabricar relato. Atualizar fontes oficiais antes de protocolo.

Foco: comparar regimes18/19/20 e adequar a via ao caso.
FOCO VEÍCULO USADO
Não presumir consumo só por nome do vendedor: verificar atividade do fornecedor e destinatário; venda ocasional particular segue CC441–446, sem exigir culpa como requisito universal de redibição/abatimento. CC443distingue conhecimento do vício para perdas/danos; ocultação dolosa não é requisito de toda garantia redibitória. Preexistência e gravidade do defeito, contrato comutativo e demais requisitos devem ser provados; não aplicar CDC90dias ao civil.
CC445: móvel30dias da entrega, regra de posse anterior com redução; para vício cognoscível só mais tarde, distinguir prazo para revelação no limite180dias e prazo de exercício desde ciência conforme jurisprudência, sem tratar180dias como janela universal para ajuizar depois da descoberta.446: garantia contratual impede fluência do prazo445durante vigência, mas reclamação/denúncia em30dias da descoberta exigida. Calcular cada regime, não misturar.
Inversão6VIII CDC não dispensa prova mínima nem é automática: pedir motivadamente por verossimilhança OU hipossuficiência, com oportunidade de cumprimento; laudo e cronologia devem esclarecer causa/preexistência/vida útil versus desgaste/mau uso. Não dizer que basta alegar defeito atual para impor toda prova ao vendedor.
Vício mecânico/estrutural exige prova técnica pertinente; questão documental pode ser descumprimento contratual, informação, evicção ou outra hipótese, não sempre vício18. Consultar dados oficiais DETRAN/gravames e laudos: tabelaFIPE é parâmetro de preço, não certifica sinistro de veículo individual. Não prescrever sistema comercial estrangeiro como fonte oficial brasileira.
Não chamar vendedor informal de 'laranja' sem prova. Suspeita de odômetro adulterado requer evidência e análise específica da tipificação; não afirmar automaticamente171/311CP nem recomendar BO para pressionar acordo. Eventual notícia de fato deve ser fiel, adequada e autorizada, não ameaça.
Pedidos: opção cabível após prazo/exceção seCDC, redibição/abatimento seCC, restituições recíprocas e destino do veículo/financiamento conforme contrato; sem enriquecimento ou manutenção simultânea do preço integral e bem. Encargos não IPCA-E universal. IPVA, seguro e revisões não são danos integralmente restituíveis em toda resolução; verificar nexo, utilidade/fruição, custo ordinário e evitar duplicidade. Dano moral não é punição automática por dolo ou perda de mobilidade; fundamentar consequências concretas.
Se inseguro, orientar não utilizar até avaliação técnica e propor providência proporcional300, sem pedido judicial genérico de 'suspensão de uso' como solução. Notificação e quesitos: origem provável, caráter oculto, desgaste compatível idade/km, reparabilidade, custo, datas, segurança e impacto no preço. Perito/qualificação técnica conforme atividade; não inventar conselho de mecânicos. Não informar preço fixo de laudo sem cotação.

## Dicas

Separar CDC deCC441–446. Redibição civil não depende sempre de culpa, mas exige requisitos/prova. Inversão de ônus não automática. FIPE não prova histórico individual. Sem BO como pressão, Súmula477 impertinente, IPCA-E ou ressarcimento de todos custos automáticos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100018 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
