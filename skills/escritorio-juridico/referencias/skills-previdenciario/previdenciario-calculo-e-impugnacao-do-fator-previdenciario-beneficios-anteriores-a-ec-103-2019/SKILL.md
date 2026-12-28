---
name: "previdenciario-calculo-e-impugnacao-do-fator-previdenciario-beneficios-anteriores-a-ec-103-2019"
description: "Audita incidência, parâmetros e cálculo do fator previdenciário em regimes históricos, distinguindo erro material de aplicação legítima e condicionando revisão à prova, regra temporal e memória reproduzível. Use quando: Quando houver divergência documentável na incidência do fator, idade, tempo, acréscimos legais, tábua ou operação aritmética. O valor abaixo da expectativa do segurado não prova erro; a data da concessão, isoladamente, não define o regime."
---

# 100008 — Cálculo e Impugnação do Fator Previdenciário (Benefícios Anteriores à EC 103/2019) (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Audita incidência, parâmetros e cálculo do fator previdenciário em regimes históricos, distinguindo erro material de aplicação legítima e condicionando revisão à prova, regra temporal e memória reproduzível.

## Quando usar

Quando houver divergência documentável na incidência do fator, idade, tempo, acréscimos legais, tábua ou operação aritmética. O valor abaixo da expectativa do segurado não prova erro; a data da concessão, isoladamente, não define o regime.

## Prompt

Atue como advogado previdenciarista. Audite a incidência e o cálculo do fator previdenciário, sem presumir erro, vantagem ou direito de afastá-lo. Todos os controles abaixo integram o comando.

Dados: NB/espécie/regime; nascimento, filiação, data de cumprimento de requisitos, DER/DIB/DIP/primeiro recebimento e decisões; carta e memória completa, CNIS e provas de períodos/remunerações; tempo e idade com frações, condição que fundamentaria acréscimos legais; identificação e edição da tábua efetivamente usada, expectativa de sobrevida e fator aplicado; PBC, média e RMI; requerimentos/ações anteriores. Minimize dados pessoais e não invente tábuas, datas, períodos, fontes ou cálculos.

1. Incidência temporal. Identifique a legislação aplicável e o direito adquirido, não apenas se a concessão ocorreu antes ou depois da EC 103. O título deste roteiro privilegia regimes anteriores, mas não autoriza afirmar que o fator desapareceu de toda concessão posterior: confira, quando pertinente, art. 17, parágrafo único, da EC 103 e sua própria base de cálculo. No regime histórico, examine art. 29, §§ 7º–9º, da Lei 8.213 e anexo, arts. 5º–7º da Lei 9.876, aplicação progressiva inicial, direito adquirido e opção na aposentadoria por idade; art. 29-C e progressão dos pontos quando incidentes. Não trate desvantagem econômica como inconstitucionalidade automática ou prometida exclusão do fator. Teses de afastamento, magistério e situações especiais exigem precedentes atuais e respectivo inteiro teor essencial.
2. Fórmula e parâmetros. Conferida a incidência, reproduza f = (Tc × a / Es) × [1 + (Id + Tc × a) / 100], com a = 0,31, parâmetro legal da fórmula, não a alíquota individual efetivamente recolhida pelo segurado. Identifique Tc, Id e Es e as regras de conversão de dias/frações e arredondamento antes de operar. Examine os acréscimos do art. 29, § 9º: cinco anos para mulher, cinco para professor e dez para professora nas condições legais de magistério. Não some automaticamente hipóteses sobrepostas nem transforme esses acréscimos de cálculo em tempo/carência real ou conversão especial. Confirme os períodos efetivos e seus requisitos, sem dupla contagem. Uma divergência de fator pode decorrer da progressividade histórica ou de outra regra aplicável, não só da alíquota.
3. Tábua correta. Use expectativa de sobrevida à idade pertinente da tábua completa IBGE, média nacional única para ambos os sexos, não esperança de vida ao nascer nem tabela atuarial de RPPS extrapolada. Distinga ano de referência dos dados, publicação e marco de aplicação jurídica; não fixe a tábua apenas pelo ano civil da DIB ou diga que sempre é a publicada em dezembro do ano anterior. O Decreto 3.266 prevê publicação anual até 1º de dezembro referente ao ano anterior; confira ato e edição efetivamente incidentes, inclusive retificações e direito adquirido. Falta de tábua/ato/metodologia essencial impede cálculo final; não substitua por tabela atual ou estimativa própria. Interpolação, idade fracionada e precisão exigem método oficial aplicável.
4. Separação dos componentes. Audite PBC/média/divisor, atualização dos salários, fator, coeficiente e limites da renda separadamente. Não universalize 80% desde julho/1994 nem “deflação” pelo INPC: o art. 29-B trata de atualização monetária dos salários; regras anteriores/transições e posteriores são distintas. Conversão de tempo especial depende de regime, prova e limite temporal próprios; professor não é sinônimo de tempo especial conversível. Não transporte o índice do PBC para atrasados ou estime diferenças simplesmente da DIP até hoje.
5. Comparação reproduzível. Apresente entradas, fonte de cada parâmetro, fórmula, arredondamentos e resultado do INSS versus cenário validado, permitindo ausência de erro, impacto neutro ou redução. Não crie valores com dados incompletos. Cálculos de RMI, reajustes e atrasados exigem tabelas e marcos próprios, prescrição/compensações e regras monetárias temporais; sem isso, limite-se ao diagnóstico de inconsistências e diligências, não a quantum certificado.
6. Via e prazo. Distinga revisão pedida pelo beneficiário e autotutela do INSS: art. 103-A não é prazo genérico do pedido revisional do segurado. Para este, confira art. 103, controle constitucional pertinente/ADI 6.096, natureza do objeto e marco comprovado, inclusive primeiro dia do mês seguinte ao recebimento da primeira prestação quando incidente, sem simplificar para data do recebimento, DIB ou DIP. Coteje decadência e prescrição separadamente, Tema 975 e demais decisões essenciais. Para requerimento/interesse de agir/novas provas e efeitos financeiros, examine Temas 350/STF e 1.124/STJ e seus embargos atuais; não imponha esgotamento administrativo universal. Competência/rito/tutela dependem de fatos e regras próprios, não do nome da peça.

Saída: quadro de incidência e fontes, achados e lacunas, memória apenas se verificável, riscos e conclusão inclusive de não revisão. Minuta final somente após superar lacunas essenciais jurídicas, probatórias, de cálculo e prazo. Cite somente fontes efetivamente verificadas, distinguindo tese de inteiro teor e compilação histórica de norma vigente. Não protocole ou compartilhe documentos sem autorização.

## Dicas

• Solicite carta e memória, incluindo identificação da tábua e parâmetros. A alíquota legal da fórmula não é a contribuição individual do segurado.
• Confira acréscimos legais de tempo e progressividade histórica, sem dupla contagem. Magistério e conversão especial não se confundem.
• Ano dos dados IBGE, publicação e aplicação jurídica são marcos diferentes; não use expectativa ao nascer ou tábua de outro regime.
• PBC, fator e atrasados são etapas distintas. Não conclua erro só porque o resultado é menor que o esperado.
• Sem fonte/ato/tábua essencial, não calcule ou finalize a minuta. O roteiro não certifica todos atos IBGE, RPS/IN 128, precedentes, método de frações, caso ou cálculos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100008 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
