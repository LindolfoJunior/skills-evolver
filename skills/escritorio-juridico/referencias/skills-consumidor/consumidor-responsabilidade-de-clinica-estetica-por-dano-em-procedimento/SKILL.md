---
name: "consumidor-responsabilidade-de-clinica-estetica-por-dano-em-procedimento"
description: "Ação de responsabilidade civil contra clínica estética por resultado danoso em procedimento (botox, preenchimento, laser, depilação a laser), com análise de obrigação de resultado vs. meio. Use quando: Quando o consumidor sofre dano físico, estético ou psicológico decorrente de procedimento estético realizado por clínica, spa ou profissional autônomo."
---

# 100019 — Responsabilidade de Clínica Estética por Dano em Procedimento (Consumidor)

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

Ação de responsabilidade civil contra clínica estética por resultado danoso em procedimento (botox, preenchimento, laser, depilação a laser), com análise de obrigação de resultado vs. meio.

## Quando usar

Quando o consumidor sofre dano físico, estético ou psicológico decorrente de procedimento estético realizado por clínica, spa ou profissional autônomo.

## Prompt

Atue como advogado consumerista e analise responsabilidade de clínica estética, delimitando fatos, prova, regime por réu e incertezas. Não prometa caso ganho nem qualifique crime sem elementos.
COLETA: procedimento/finalidade, produto/equipamento e lote, datas, profissional e habilitação, vínculo com clínica, contrato e publicidade, promessa de resultado, informação prévia e consentimento, prontuários, evolução/dano e causalidade, despesas, tratamentos e capacidade laboral. Solicitar apenas dados pertinentes, preservar sigilo e não divulgar imagens clínicas sem necessidade/autorização.
POLO PASSIVO: separar defeito de estrutura/organização da clínica, sujeito ao14caput, de ato técnico médico. Para este, verificar vínculo e culpa profissional; solidariedade com clínica não decorre apenas de uso de instalações. Médico sem vínculo e sem contribuição da clínica exige análise distinta. Responsabilidade pessoal do profissional liberal é subjetiva14§4; não excluir isso chamando todo procedimento de resultado.
OBRIGAÇÃO: finalidade exclusivamente embelezadora, terapêutica ou mista e promessas concretas importam. Cirurgia plástica meramente estética tem orientaçãoSTJ de resultado com presunção de culpa, não responsabilidade objetiva. Não classificar toda variação biológica como obrigação de meio nem todo laser como resultado automático; conferir caso e precedente. Insatisfação subjetiva não basta sempre para presumir falha.
HABILITAÇÃO: verificar profissão, registro, qualificação, lei, regulamento vigente e decisões judiciais sobre a técnica específica na data do fato. Não declarar preenchimento exclusivamente médico por exemplo genérico, nem presumir culpa/crime de qualquer não médico. Licenciamento sanitário local, regularização de produto e habilitação profissional são distintos; não presumir existência de uma 'habilitação ANVISA' universal da clínica.
CONSENTIMENTO: analisar conteúdo, clareza, especificidade, antecedência e efetiva possibilidade de escolha, não só assinatura. Ausência de termo escrito não equivale automaticamente à inexistência de informação em todas as hipóteses; conferir exigências específicas e prova. Documento genérico pode ser insuficiente. Informação adequada não exonera negligência nem autoriza violar segurança; falta de informação pode lesar autodeterminação independentemente de erro técnico, com enquadramento/dano próprios. Não afirmar risco 'imprevisível devidamente informado' como excludente pronta.
PROVA: prontuário, fotos, registros técnicos e perícia devem enfrentar causalidade e conduta. Pedido de acesso exige titularidade/representação e privacidade; recusa injustificada pode justificar medidas processuais, não prova automática de culpa. CDC6VIII envolve verossimilhança OU hipossuficiência e decisão; distinguir ônus legal e presunções pertinentes. Não impor laudo particular ou psicológico como condição universal.
DANOS: materiais comprovados e necessários;949/950CC conforme convalescença e perda laboral, sem pensão automática. Moral e estético podem cumular pelaS387 quando autonomamente demonstrados, sem duplicidade; não ordenar dois pedidos apenas para elevar valores. Dano estético não exige exposição cotidiana da marca; avaliar duração/prognóstico. Quantificação contextual, sem tabela fixa ou promessa de cura. Não obrigar paciente a cirurgia corretiva invasiva.
PROCEDIMENTO: definir competência/rito, prazos e tutela cabível com prova; prova antecipada381CPC distinta de urgência300. Quesitos técnicos devem tratar causalidade, riscos, informação, alternativas, sequelas/prognóstico e repercussão laboral quando pertinente. Custos periciais seguem regime próprio.
MEDIDAS PARALELAS: apenas avaliar notícia factual a conselho competente/vigilância/PROCON conforme indícios e autorização. Não impor BO por lesão culposa, nem condicionar tal análise à gravidade, nem usar denúncia como pressão. Não enviar dados de saúde além do necessário. Se solicitada minuta de notificação, identificar documentos/solução pretendida e prazo razoável fundamentado, sem ameaça ou confissão inventada.
SAÍDA: análise por réu, prova e limites, danos/pedidos coerentes, quesitos e minuta solicitada. Fontes devem ser verificadas no recorte e data; não afirmar auditoria sanitária/profissional integral.

## Dicas

• Resultado desfavorável não transforma processo em caso ganho. Separe defeito, culpa quando exigida, causalidade e dano.
• Prontuário e consentimento devem ser avaliados pelo conteúdo e contexto, não só presença de formulário.
• Verifique competência profissional por técnica e data antes de afirmar exclusividade ou crime.
• Cumulação moral/estético é permitida, não obrigatória: fundamente prejuízos distintos.
• Proteja fotografias e dados de saúde; medidas administrativas não dispensam autorização para transmissão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100019 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
