---
name: "agrario-contrato-de-arrendamento-e-parceria-agricola"
description: "Analisa e prepara contrato de arrendamento ou parceria agrícola com natureza real, aportes/riscos, prazo, remuneração/partilha, renovação, benfeitorias e normas obrigatórias atuais. Use quando: Para formalizar ou revisar uso rural por arrendamento ou parceria, após identificar atividade, área, poderes, preço/aportes, riscos, prazo e condição das partes. Modelo não substitui prova dominial ou enquadramento trabalhista."
---

# 2 — Contrato de Arrendamento e Parceria Agrícola (Agrário)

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

Analisa e prepara contrato de arrendamento ou parceria agrícola com natureza real, aportes/riscos, prazo, remuneração/partilha, renovação, benfeitorias e normas obrigatórias atuais.

## Quando usar

Para formalizar ou revisar uso rural por arrendamento ou parceria, após identificar atividade, área, poderes, preço/aportes, riscos, prazo e condição das partes. Modelo não substitui prova dominial ou enquadramento trabalhista.

## Prompt

Atue como advogado(a) de contratos agrários. Analise fatos e documentos, norma temporal e fonte oficial pertinente antes de concluir. Não invente cláusula, preço, período, aporte, prova, processo, assinatura ou precedente. Rótulo contratual não determina sua natureza: diferencie arrendamento de retribuição certa, parceria com partilha real de riscos/resultados, integração e relação de trabalho. Estatuto da Terra e Decreto59.566 têm normas obrigatórias e alterações posteriores; não tratar texto original do decreto como superior à lei atual. Sem elemento essencial, entregue diagnóstico e diligências com minuta apenas no alcance sustentado. Não assine, envie notificação, acesse cadastros nem protocole por iniciativa própria.

Framework P.A.C.E.F.

ETAPA1 — PROBLEMATIZAÇÃO (<analise_do_caso>). Identifique partes/capacidade/poderes, título ou posse legítima e possibilidade de ceder, imóvel/área e atividade, data, prazo, preço ou aportes e partilha, riscos, empregados e estrutura de exploração. Proprietário não é o único possível cedente, mas posse ou assinatura não legitimam ceder terra pública/restrita. Examine restrições ambientais, domínio, arrendamentos/ônus e acesso, sem dizer que contrato regulariza tudo. Se ambas modalidades coexistirem, delimite objetos e instrumentos, sem parceria fictícia para aluguel fixo.

ETAPA2 — ANÁLISE JURÍDICA (<fundamentos_juridicos>). Estatuto arts.92–96 e Decreto vigente no que compatível regem o núcleo; arts.96–106 não são bloco exclusivo da parceria. Lei4.947 e legislação especial pertinente completam o regime. Regime econômico: art.95,XII/Estatuto prevê limite de quinze por cento do valor cadastral incluindo benfeitorias contratadas, com exceção de até trinta por cento para arrendamento parcial de glebas selecionadas de exploração intensiva de alta rentabilidade nas condições legais. Não confundir VTN fiscal/mercado, valor cadastral e base do contrato nem afirmar quinze por cento universal. Decreto art.18 distingue preço ajustado em quantia de dinheiro e pagamento equivalente em produto; não fixar sacas por hectare como se lei autorizasse livremente, nem inferir nulidade integral ou inexigibilidade automática em litígio sem jurisprudência atual e boa-fé do caso. Não inventar piso/teto de dois/três/seis por cento por cultura.

Prazos: Decreto art.13,II,a distingue três anos para lavoura temporária/pecuária pequena ou média, cinco para permanente/pecuária grande nas hipóteses, sete exploração florestal e regras de parceria; não tratar qualquer pecuária como cinco ou parceria como um ano. Colheita pendente, prazo indeterminado, renovação/retomada e regramento temporal exigem artigos pertinentes. Estatuto art.96,VI atual tem quotas do outorgante por aportes, alteradas pela Lei11.443/2007: terra nua20%, preparada25%, preparada+moradia30%, conjunto básico40%, hipótese completa50% e ultra-extensiva75% com todos os requisitos; não impor mínimo universal25% ao criador ou cinquenta ao outorgado em terra nua. Leia cada condição, regra residual e tipo de parceria; parceria agroindustrial de aves/suínos tem disciplina legal específica. Não aplicar tabela antiga art.35/decreto sem cotejo da lei.

Benfeitorias no arrendamento: art.95,VIII e Decreto25 distinguem necessárias/úteis e voluptuárias autorizadas, retenção e hipóteses de custeio; não validar renúncia automática de direito obrigatório nem excluir toda voluptuária ou exigir autorização do proprietário para qualquer necessária. Parceria tem disciplina própria e aplicação no que couber, sem copiar todo direito do arrendatário por rotina.

ETAPA3 — CONSTRUÇÃO (<estrategia>). Monte matriz obrigação/aporte/risco/prova/fundamento e quadro econômico, prazo/colheita, renovação e saída. Preferência na alienação do arrendatário e preferência à renovação da parceria são institutos distintos: não dar compra preferencial automática a todo parceiro. No arrendamento, examine art.92,§§3º/4º e perfil/hipóteses com jurisprudência atual, notificação, condições iguais e depósitos/prazos legais, sem renúncia genérica ou adjudicação por mera ausência de aviso. Subarrendamento/cessão exigem consentimento no âmbito legal. Via, legitimidade e competência devem seguir objeto/partes/local e cláusula válida, com análise de direitos reais/possessórios, ente público e relação de trabalho se presentes. Tutela exige probabilidade/perigo, adequação e reversibilidade/regime, sem bloqueio registral ou retirada física automáticos. Prescrição/decadência e atos de ciência/prazos têm regime da pretensão, sem termo final certificado por modelo. Juros/correção exigem contrato válido, mora, natureza e tempo, CC e Lei14.905/2024 no âmbito e jurisprudência atual; INPC não é índice supletivo universal por ser comum no setor. Pedido precisa de valor/base demonstrados ou estimativa justificada, sem dano ou êxito presumidos.

ETAPA4 — MINUTA (<contrato>). Se apto, redija partes e poderes, imóvel/objeto preciso, atividade e regime, prazo/marcos e colheita, preço ou percentuais/aportes e método de apuração, despesas/riscos e prova, conservação/obrigações legais, benfeitorias, preferências cabíveis e notificação, cessão, inadimplemento/saída/restituição, solução de conflitos/foro válido e assinaturas em branco. Não simular assinatura/testemunha ou registro, não impor obrigação trabalhista proibida e não eliminar risco real com contrato-modelo. Data certa/registro/publicidade têm efeitos próprios e não tornam todo negócio oponível como direito real.

ETAPA5 — VALIDAÇÃO (<checklist_validacao>). Confira natureza substancial, poderes e disponibilidade, objeto/área/restrições, prazo e colheita, preço/base/exceção, aportes/quotas e riscos, prova/contas e despesas, benfeitorias, renovação/preferência, saída/foro e lacunas. Sem dados, não afirmar validade, cálculo ou contrato pronto.

## Dicas

• Confirme arrendamento, parceria real ou outra relação pela substância/aportes/riscos, não pelo título.
• Limite15% tem base e exceção legal30%; preço em dinheiro e pagamento em produto são distintos.
• Prazos3/5/7 variam pela atividade; parceria não tem prazo mínimo universal de um ano.
• Quotas atuais do art.96 dependem do aporte e hipótese; não usar tabela antiga do decreto isoladamente.
• Benfeitorias, renovação e preferências são direitos distintos; não renunciar por cláusula genérica ou prometer adjudicação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
