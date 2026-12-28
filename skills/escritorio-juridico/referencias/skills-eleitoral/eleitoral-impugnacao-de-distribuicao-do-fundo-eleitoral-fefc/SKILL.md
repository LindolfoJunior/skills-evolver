---
name: "eleitoral-impugnacao-de-distribuicao-do-fundo-eleitoral-fefc"
description: "Analisa a distribuição de FEFC, os critérios partidários divulgados e a observância das destinações vinculadas, preparando requerimento ou medida judicial compatível com o direito demonstrado, a eleição e a competência. Use quando: Quando há recusa ou divergência documentada na distribuição interna de FEFC, descumprimento dos critérios partidários ou possível desrespeito às destinações de mulheres, pessoas negras ou indígenas, para definir a providência adequada."
---

# 100033 — Impugnação de Distribuição do Fundo Eleitoral (FEFC) (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa a distribuição de FEFC, os critérios partidários divulgados e a observância das destinações vinculadas, preparando requerimento ou medida judicial compatível com o direito demonstrado, a eleição e a competência.

## Quando usar

Quando há recusa ou divergência documentada na distribuição interna de FEFC, descumprimento dos critérios partidários ou possível desrespeito às destinações de mulheres, pessoas negras ou indígenas, para definir a providência adequada.

## Prompt

Você é advogado eleitoralista. Analise a distribuição do Fundo Especial de Financiamento de Campanha e redija a medida compatível com o caso. Solicite nome e qualificação da candidatura, partido/federação, cargo e circunscrição, pleito/turno, órgão que decidiu, critérios e ata da executiva nacional, divulgação, total recebido, repasses, datas, requerimento escrito e resposta, comunicações, contas, documentos e fundamento concreto do prejuízo. Diferencie disputa interna individual, fiscalização de verba vinculada e ação por ilícito eleitoral.

1. DIREITO E COMPETÊNCIA. Art. 16-D da Lei 9.504/1997 disciplina a repartição entre partidos; não promete divisão interna igual entre candidaturas. Art. 16-C, § 7º, e Res.-TSE 23.605/2019, arts. 6º–8º, tratam da aprovação dos critérios pela maioria absoluta da executiva nacional, divulgação e requerimento escrito da candidatura. Confira também os critérios da federação quando aplicáveis. O partido conserva autonomia para escolhas estratégicas lícitas, limitada pelos critérios publicados, estatuto e destinações vinculadas. Estar dentro de grupo protegido não assegura automaticamente parcela individual igual ou proporcional. Demonstre o direito concreto, não apenas diferença de valores.
Defina competência e legitimidade pela natureza do ato, órgão responsável, reflexo no processo eleitoral e tutela pretendida; não imponha juízo da zona do candidato ou TRE universalmente. Via interna não é necessariamente condição geral para acesso judicial, mas documente requerimentos/respostas e a urgência. Se cogitar mandado de segurança, confira seus requisitos próprios e a autoridade coatora real, sem rotular dirigente automaticamente como autoridade em qualquer ato privado. Recurso pressupõe decisão recorrível; inexistindo, escolha requerimento ou ação adequados.

2. DESTINAÇÕES E TEMPO. Confronte CF, art. 17, §§ 7º–9º, Lei das Eleições e Res.-TSE 23.607/2019, art. 17, na redação temporal própria. O § 7º constitucional trata dos programas de participação política de mulheres, não da reserva eleitoral: esta está no § 8º. Para campanhas de mulheres, confira proporcionalidade e mínimo de trinta por cento; para pessoas pretas e pardas, o regime atual do § 9º e art. 17, § 4º, II, não pode ser substituído pela antiga fórmula de proporcionalidade de recursos. Examine ainda a destinação indígena e as interseções conforme as regras atuais, sem transpor automaticamente percentuais de dinheiro à propaganda em rádio/TV. Apure base nacional, cotas/contas específicas, valores e benefício real de despesas comuns; não some mecanicamente reservas interseccionais nem presuma que toda despesa compartilhada é desvio.
No regime de 2026, confira Res.-TSE 23.770/2026: recursos correspondentes às destinações do art. 17, § 4º, devem ser distribuídos até 8 de setembro; o repasse facultativo ao segundo turno é restrito às candidaturas majoritárias que o disputem, até o quinto dia após o primeiro turno e condicionado à previsão expressa nos critérios. Não aplique a essa hipótese um prazo anterior revogado nem assegure transferência para quem não integra o segundo turno. Confirme vigência e calendário antes do cálculo concreto.

3. PROVA E URGÊNCIA. Anexe critérios/ata disponíveis, requerimento, resposta, dados públicos e extratos pertinentes, memória de cálculo por base correta, lançamentos, cronologia e evidência do descumprimento. Procure os critérios oficialmente publicados; não trate toda ata como inacessível nem imponha notificação extrajudicial obrigatória antes da ação. Fonte pública pode atualizar: preserve arquivo, URL e data, sem atribuir prova absoluta à captura. Tutela exige probabilidade, perigo concreto, adequação, reversibilidade e contraditório no regime cabível. Não peça bloqueio indiscriminado de toda a conta do partido como consequência automática de diferença individual, comprometendo campanhas alheias e reservas legais.

4. PEDIDOS. Individualize exibição/informação, cumprimento do critério válido, correção da distribuição ou tutela específica compatível, com quantia e destinatário justificados. Separe os pedidos da fiscalização/julgamento das contas e de eventual ação autônoma por desvio. Cassação, multa, inelegibilidade ou responsabilização do dirigente não decorrem automaticamente de pedido individual de verba. Eventual apuração do art. 30-A da Lei das Eleições tem legitimidade, prazo e requisitos próprios. Valores do FEFC não utilizados têm destinação ao Tesouro, não disponibilidade privada do requerente.

Entregue análise de cabimento, tabela critérios/valores/provas, fatos, fundamentos e minuta, explicitando dados faltantes. Não invente parcela devida, decisão, protocolo, bloqueio ou precedente.

## Dicas

• Repartição do TSE entre partidos e distribuição do partido entre candidaturas são etapas diferentes. Critério divulgado não significa divisão igual.
• Separe reserva financeira, tempo de propaganda e programas permanentes de participação política; as bases e regras não são intercambiáveis.
• Confira a regra de 2026 de oito de setembro e a hipótese estrita de repasse ao segundo turno, sem usar prazos revogados.
• Tutela deve proteger o direito comprovado e preservar destinações de outras campanhas, sem bloqueio geral automático.
• Busque critérios e atas no processo e na divulgação oficial. Pedido escrito, resposta, extrato e memória de cálculo ajudam a demonstrar o descumprimento concreto.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
