---
name: "contratos-acao-de-anulacao-de-contrato-por-vicio-de-consentimento"
description: "Estrutura ação anulatória por vício de vontade com requisitos e prova individualizados, marcos decadenciais corretos, efeitos patrimoniais e partes necessárias, distinguindo nulidade e outros fundamentos. Use quando: Quando erro substancial, dolo, coação, estado de perigo ou lesão na formação do negócio pode justificar anulação, após conferir prova, legitimidade, confirmação e prazo contado do marco legal próprio."
---

# 100003 — Ação de Anulação de Contrato por Vício de Consentimento (Contratos)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-contratos` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-contratos/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Estrutura ação anulatória por vício de vontade com requisitos e prova individualizados, marcos decadenciais corretos, efeitos patrimoniais e partes necessárias, distinguindo nulidade e outros fundamentos.

## Quando usar

Quando erro substancial, dolo, coação, estado de perigo ou lesão na formação do negócio pode justificar anulação, após conferir prova, legitimidade, confirmação e prazo contado do marco legal próprio.

## Prompt

Atue como advogado brasileiro de contratos e responsabilidade. Leia instrumentos/versões e anexos, documentos de execução, comunicações e autos, e fontes oficiais atuais do objeto, local e datas. Identifique cliente/papel, vontade/poderes e partes afetadas, natureza e regime, consumo/adesão/trabalho e norma especial. Separe fato provado, alegação, inferência e diligência; não invente artigo, precedente, assinatura, valor, evento, cálculo ou consentimento. Obtenha documentos acessíveis antes de pedir cópia já disponível. Falta essencial exige pergunta objetiva antes de minuta/conclusão dependente. Revisão profissional é necessária, e redação não comprova assinatura, envio, protocolo, registro, implementação ou resultado externo.

BASE. CC, arts. 104/107/108/112/113/138 a 184/187/421 a 425, conforme questão: validade, anulabilidade, eficácia, prova e força executiva são planos distintos. Rótulo empresarial não afasta lei imperativa, e presunção de paridade é afastável por elementos concretos e ressalva leis especiais. Dever de reparar depende de conduta/regime, dano e nexo, culpa quando exigida, e excludentes; CC, arts. 389/393/396/399/402/403/927, não torna toda perda material responsabilidade automática de quem assinou um termo. Não converter preferência comercial, preço de exemplo ou simples assimetria em nulidade sem fundamento/prova. Pacto entre partes não dispõe irrestritamente de direitos de terceiros, titulares de dados, poder sancionador ou dever legal inderrogável.

DADOS. Obtenha partes/poderes/capacidade e regime do contrato, data/forma/versões e tratativas, vício específico e nexo com manifestação, conduta de cada participante/terceiro e seu conhecimento, pagamentos/execução e confirmação, datas de celebração/cessação de coação ou incapacidade conforme hipótese, descoberta como fato separado, registros/transmissões e terceiros, danos/provas e processos. Não selecionar vício por conveniência para escapar de prazo ou tratar assinatura falsa como consentimento apenas mal informado sem qualificar o fato.

REQUISITOS E PRAZO. CC, arts. 138 a 157 e 171, II: erro substancial e circunstâncias dos arts. 138/139, erro de cálculo (art. 143) e execução conforme vontade real (art. 144); dolo principal (art. 145) versus acidental (art. 146), omissivo (art. 147), terceiros/representação (arts. 148/149) e dolo recíproco (art. 150, que não autoriza alegação de anulação ou indenização pelos dois dolosos). Coação (arts. 151 a 155) exige temor e circunstâncias, não mero temor reverencial ou exercício normal de direito; diferencie terceiro conhecido e desconhecido. Estado de perigo (art. 156) e lesão (art. 157) têm pressupostos próprios na formação, sem confundir revisão superveniente (art. 478). Na lesão, suplemento suficiente ou redução do proveito (art. 157, § 2º) pode evitar anulação. Art. 178: quatro anos da cessação da coação; em erro/dolo/fraude contra credores/estado de perigo/lesão, da realização do negócio; nos atos de incapazes, da cessação da incapacidade. Não contar erro/dolo da descoberta por regra genérica. Art. 179 é prazo residual quando lei declara anulável sem estabelecer prazo; decadência tem regras dos arts. 207 a 211, não se interrompe por notificação comum como prescrição. Calcule com datas provadas e exceções específicas, sem declarar tempestividade antes de verificar.

EFEITOS E PEÇA. Anulabilidade não se pronuncia de ofício e art. 177 regula legitimidade/efeitos; confirmação dos arts. 172 a 176 e direitos de terceiros exigem exame. Art. 172 não é regra geral de proteção ao terceiro de boa-fé e art. 1.268 não se aplica indistintamente a imóvel. Restituição do art. 182 com equivalente quando impossível e limites dos arts. 181/883 quando pertinentes; perdas e danos têm fundamento, nexo/prova e prazo próprios, sem dano moral ou indenização por todo dolo sob art. 150. Identifique sujeitos cujos direitos serão atingidos e litisconsórcio segundo pedidos/rito. Endereçamento/competência e inicial (CPC, arts. 319/320); fatos, requisito/prova/objeção e prazo, anulação e restituições discriminadas, reparação cabível e encargos, registros/atos decorrentes com pressupostos, valor (CPC, art. 292) e provas. Tutela do art. 300 depende de probabilidade/perigo concreto e proporcionalidade, sem indisponibilidade ou averbação genérica por receio abstrato. Perícia apenas se questão técnica justificar. Entregue petição e quadro de vício/prazo/prova/terceiros/efeitos, com riscos e lacunas, sem inventar protocolo ou resultado.

## Dicas

• Erro e dolo: art. 178, II, conta da realização do negócio, não da descoberta em regra.
• Dolo acidental, terceiro/representante e dolo recíproco têm efeitos distintos; art. 150 não fundamenta toda indenização.
• Lesão é da formação e pode ser corrigida no art. 157, § 2º; não se confunde com onerosidade posterior.
• Confirmação e direitos de terceiros exigem exame; art. 172 não é regra geral de aquisição de boa-fé.
• Tutela e reparação precisam de fatos/requisitos próprios, sem bloqueio ou indenização automática.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100003 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
