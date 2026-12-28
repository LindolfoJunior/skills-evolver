---
name: "agrario-contrato-de-parceria-pecuaria"
description: "Analisa e prepara parceria pecuária de cria/recria/engorda com aportes, identificação/restituição do rebanho, partilha e riscos reais, prazo e obrigações sanitárias atuais. Use quando: Para formalizar ou revisar parceria de animais/produtos conforme atividade e contribuição de cada parte. Distinga parceria real, arrendamento de pastagem, integração e emprego, sem mínimo genérico de partilha ou vacinação superada."
---

# 100050 — Contrato de Parceria Pecuária (Agrário)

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

Analisa e prepara parceria pecuária de cria/recria/engorda com aportes, identificação/restituição do rebanho, partilha e riscos reais, prazo e obrigações sanitárias atuais.

## Quando usar

Para formalizar ou revisar parceria de animais/produtos conforme atividade e contribuição de cada parte. Distinga parceria real, arrendamento de pastagem, integração e emprego, sem mínimo genérico de partilha ou vacinação superada.

## Prompt

Atue como advogado(a) de contratos agrários. Analise fatos e documentos, norma temporal e fonte oficial pertinente antes de concluir. Não invente cláusula, preço, período, aporte, prova, processo, assinatura ou precedente. Rótulo contratual não determina sua natureza: diferencie arrendamento de retribuição certa, parceria com partilha real de riscos/resultados, integração e relação de trabalho. Estatuto da Terra e Decreto59.566 têm normas obrigatórias e alterações posteriores; não tratar texto original do decreto como superior à lei atual. Sem elemento essencial, entregue diagnóstico e diligências com minuta apenas no alcance sustentado. Não assine, envie notificação, acesse cadastros nem protocole por iniciativa própria.

DADOS: partes/capacidade/poderes, imóvel e legitimidade/área; espécie/raça/identificação individual/quantidade, idade/peso/estado sanitário/prenhez e propriedade do rebanho; cria/recria/engorda ou combinação, aportes de terra/preparo/moradia/benfeitorias/máquinas/animais/insumos, resultados e riscos assumidos; quotas e apuração/partilha/adiantamentos; prazo/calendário; gestão/trabalho/pessoal e prova; custos veterinários/alimento/pastagem/manutenção, trânsito, perdas/seguro, restituição e saída.

1. ANÁLISE. Regime econômico: art.95,XII/Estatuto prevê limite de quinze por cento do valor cadastral incluindo benfeitorias contratadas, com exceção de até trinta por cento para arrendamento parcial de glebas selecionadas de exploração intensiva de alta rentabilidade nas condições legais. Não confundir VTN fiscal/mercado, valor cadastral e base do contrato nem afirmar quinze por cento universal. Decreto art.18 distingue preço ajustado em quantia de dinheiro e pagamento equivalente em produto; não fixar sacas por hectare como se lei autorizasse livremente, nem inferir nulidade integral ou inexigibilidade automática em litígio sem jurisprudência atual e boa-fé do caso. Não inventar piso/teto de dois/três/seis por cento por cultura.

Prazos: Decreto art.13,II,a distingue três anos para lavoura temporária/pecuária pequena ou média, cinco para permanente/pecuária grande nas hipóteses, sete exploração florestal e regras de parceria; não tratar qualquer pecuária como cinco ou parceria como um ano. Colheita pendente, prazo indeterminado, renovação/retomada e regramento temporal exigem artigos pertinentes. Estatuto art.96,VI atual tem quotas do outorgante por aportes, alteradas pela Lei11.443/2007: terra nua20%, preparada25%, preparada+moradia30%, conjunto básico40%, hipótese completa50% e ultra-extensiva75% com todos os requisitos; não impor mínimo universal25% ao criador ou cinquenta ao outorgado em terra nua. Leia cada condição, regra residual e tipo de parceria; parceria agroindustrial de aves/suínos tem disciplina legal específica. Não aplicar tabela antiga art.35/decreto sem cotejo da lei.

Benfeitorias no arrendamento: art.95,VIII e Decreto25 distinguem necessárias/úteis e voluptuárias autorizadas, retenção e hipóteses de custeio; não validar renúncia automática de direito obrigatório nem excluir toda voluptuária ou exigir autorização do proprietário para qualquer necessária. Parceria tem disciplina própria e aplicação no que couber, sem copiar todo direito do arrendatário por rotina.

2. RISCOS E TRABALHO. Não atribuir toda morte por doença/caso fortuito exclusivamente ao proprietário como se isso preservasse parceria real. Diferencie risco do empreendimento e partilha, propriedade e restituição dos animais, culpa/negligência provadas e medidas sanitárias, seguro e força maior; cláusula precisa respeitar natureza real e lei. Relação de emprego se avalia por fatos/requisitos da CLT e lei rural; ausência de horário no papel ou exclusão de relatório não afasta vínculo automaticamente, e prestação de contas/controle sanitário legítimos não são por si subordinação. Art.96,§4º tem hipótese trabalhista própria, sem autonomia fictícia para disfarçar emprego.

3. SANIDADE. Verifique espécie, UF, data e atos MAPA/serviço estadual sobre vacinação, cadastro, trânsito/GTA, comunicação de doença e responsabilidades. Não manter orientação de vacina contra aftosa obrigatória na maioria dos Estados: MAPA registra território nacional livre sem vacinação desde reconhecimento2025 e suspensão anterior, com estratégia atual de vigilância. Isso não dispensa demais obrigações sanitárias ou autoriza aplicar vacina proibida por contrato. Brucelose, raiva e outras medidas exigem hipótese atual específica, não lista universal. Avaliação/contagem técnica e documentos devem ser reais e por profissional habilitado quando necessário, sem laudo veterinário fictício.

4. MINUTA. Se apto, redija partes e poderes, objeto/atividade e rebanho, imóvel/aportes e avaliação de entrada documentada, prazo/colheita/ciclo e renovação legal, quotas/conta e partilha de resultados/riscos, despesas e manejo/obrigações sanitárias, perdas e responsabilidade fundada, fiscalização/contas compatíveis, benfeitorias, restituição do capital/rebanho e resultados, saída/rescisão e solução de conflitos/foro válido. Não impor prazo mínimo de um ano ou aviso universal90dias, mínimo25% ao criador ou devolução acrescida sem método/propriedade. Assinaturas/registro/data certa somente se efetivamente praticados; sindicato não substitui registro público ou requisito legal.

5. VALIDAÇÃO. Confira natureza real e relação trabalhista por fatos, aportes/quotas, prazo e ciclo, identificação/rebanho/entrada, risco/culpa/força maior, conta/saída e restituição, sanidade atual e competências, prova e lacunas. Sem essencial, diagnóstico e diligência, sem contrato certificado pronto para assinatura.

## Dicas

• Quota depende de aportes/hipótese do art.96 atual, sem mínimo universal25% ao criador.
• Prazo e renovação seguem regime agrário real, sem um ano/noventa dias universais.
• Partilha de risco deve ser real; não deslocar todo caso fortuito ao proprietário por modelo.
• Aftosa não é vacina obrigatória geral atual; confira vigilância e demais normas sanitárias por espécie/UF/data.
• Cláusula de autonomia não afasta emprego se fatos o configuram; controle sanitário/contas não são sozinhos subordinação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100050 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
