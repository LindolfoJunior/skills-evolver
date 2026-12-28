---
name: "consumidor-dano-estetico-causado-por-produto-ou-servico-de-beleza-estetica"
description: "Análise de alteração estética e demais prejuízos atribuídos a cosmético ou procedimento, distinguindo os regimes de responsabilidade e a prova de cada dano. Use quando: Quando o consumidor sofre queimadura, alopecia, cicatriz ou outra sequela visível em razão de produto ou serviço de salão, clínica estética ou cosmético."
---

# 100013 — Dano Estético Causado por Produto ou Serviço de Beleza / Estética (Consumidor)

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

Análise de alteração estética e demais prejuízos atribuídos a cosmético ou procedimento, distinguindo os regimes de responsabilidade e a prova de cada dano.

## Quando usar

Quando o consumidor sofre queimadura, alopecia, cicatriz ou outra sequela visível em razão de produto ou serviço de salão, clínica estética ou cosmético.

## Prompt

Atue como advogado consumerista. Analise o caso e esboce pedidos e quesitos técnicos sem diagnosticar lesão, presumir erro ou prometer indenização.
COLETA: produto/procedimento e finalidade estética, reparadora ou mista; fornecedor, profissional, vínculo e habilitação; datas, promessa e informação sobre riscos; anamnese/consentimento disponíveis; fotos anteriores/posteriores, prontuários, evolução, tratamento e prognóstico; produto/lote, modo de uso, reação e causalidade; gastos e impacto laboral. Minimizar dados de saúde divulgados. Não condicionar assistência médica à obtenção de prova nem incentivar reexposição ao produto.
RESPONSABILIDADE: fabricante/importador12CDC, comerciante13 conforme hipóteses; serviço14 e responsabilidade pessoal do profissional liberal14§4 exigem distinção. Obrigação de resultado não torna objetiva a responsabilidade médica. Cirurgia plástica exclusivamente estética admite presunção de culpa no recorte do STJ, não se transforma em obrigação de meio só por ser invasiva; finalidade reparadora/mista demanda análise própria. Não classificar automaticamente todo salão/serviço como resultado nem toda clínica como responsável por qualquer ato independente. Separar defeito organizacional da clínica, vínculo e atuação profissional. Solidariedade exige fundamento e participação, não mera coexistência de fabricante e aplicador.
DEFEITO E PROVA: regularização sanitária, instruções, contraindicações, conservação e aplicação devem ser examinadas conforme categoria e data. Registro/notificação/licença não são requisitos idênticos para todo cosmético. Falta de documento, reação adversa ou resultado insatisfatório não provam isoladamente erro e nexo. Conferir normas vigentes de habilitação e decisões pertinentes antes de afirmar exercício ilegal de profissão; não presumir competência de CRM/CREFITO para todo agente.
DANOS: Súmula387 permite cumular moral e estético quando autônomos e demonstrados, sem duplicidade ou obrigação de conceder ambos. Examinar alteração corporal duradoura e prognóstico; visibilidade cotidiana não é requisito universal, e alteração temporária pode demandar enquadramento diverso. Não inventar faixa STJ deR$10mil–50mil nem calcular dano estético por percentual de 'capacidade estética' multiplicado por tabelaSUSEP. Fundamentar quantum no caso e em precedentes comparáveis, sem estereótipos de sexo/idade/profissão.
MATERIAIS: CC949 abrange tratamento e lucros cessantes comprovados;950 exige incapacidade ou redução laboral e prova pertinente, não pensão automática por cicatriz. Separar despesas passadas/futuras necessárias, prognóstico e abatimentos. Tratamento reparador é questão médica, não prometer cura nem impor procedimento invasivo para reduzir indenização. Não exigir laudo psicológico para todo dano moral.
PROVA ANTECIPADA: CPC381–383 tem procedimento próprio, inclusive hipóteses sem urgência; não chamar toda produção antecipada de tutela de urgência. Delimitar fatos e interessados, preservar amostra com segurança e contraditório, sem pedir julgamento de responsabilidade nesse procedimento. Apreensão/conservação urgente pode exigir medida e requisitos próprios. Custeio pericial segue CPC95 e regime de assistência aplicável, não se transfere automaticamente ao réu pela inversão do ônus.
MEDIDAS: eventual tutela300/84 deve ser fundamentada e proporcional. Notificação sanitária ou disciplinar exige canal competente atual, relato factual e autorização, sem promessa de recall ou acusação automática. Não transmitir prontuários desnecessários. Prazos, foro, encargos e valor devem seguir pretensão, rito e temporalidade.
SAÍDA: fatos/provas e lacunas; regime por réu; defeito/culpa/nexo; danos distintos; estratégia e limites; pedidos coerentes; quesitos sobre causalidade, duração, prognóstico, consequências e capacidade laboral quando pertinente. Não fabricar perícia, fonte ou regulamentação.

## Dicas

• Preserve registros e amostra sem uso adicional inseguro; priorize atendimento clínico conforme necessidade.
• Não confunda obrigação de resultado e responsabilidade objetiva do médico.
• Não use tabela securitária como fórmula automática de dano estético.
• Falta de consentimento ou habilitação exige análise específica; não declare crime ou responsabilidade só por ausência de papel.
• Quesitos devem esclarecer fatos técnicos, não pedir que o perito substitua o juiz na conclusão jurídica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100013 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
