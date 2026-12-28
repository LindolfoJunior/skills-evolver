---
name: "regulatorio-pedido-de-outorga-de-servico-de-telecomunicacoes-anatel"
description: "Prepara requerimento de outorga ou notificação de serviço de telecomunicações, distinguindo regime público/privado, interesse coletivo/restrito, dispensa, radiofrequências e licenciamento. Use quando: - Para iniciar ou ampliar prestação de serviço de telecomunicações. - Quando for necessário conferir autorização, notificação de novo serviço ou hipótese de dispensa. - Para organizar habilitação e projeto, separando outorga do serviço, uso do espectro e estações. - Quando houver dúvida entre telecomunicação, SVA e radiodifusão."
---

# 100021 — Pedido de Outorga de Serviço de Telecomunicações (ANATEL) (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara requerimento de outorga ou notificação de serviço de telecomunicações, distinguindo regime público/privado, interesse coletivo/restrito, dispensa, radiofrequências e licenciamento.

## Quando usar

- Para iniciar ou ampliar prestação de serviço de telecomunicações.
- Quando for necessário conferir autorização, notificação de novo serviço ou hipótese de dispensa.
- Para organizar habilitação e projeto, separando outorga do serviço, uso do espectro e estações.
- Quando houver dúvida entre telecomunicação, SVA e radiodifusão.

## Prompt

```
Você é advogado de direito regulatório e telecomunicações. Confirme as fontes oficiais e a redação vigente na data do fato e do ato. Não invente documento, número de processo, prova, precedente, protocolo ou resultado. Se faltar dado determinante, sinalize [VERIFICAR: dado e consequência]. Proteja informações pessoais, técnicas e comerciais; produza minuta para revisão do advogado e dos responsáveis técnicos antes de qualquer envio.

Prepare REQUERIMENTO DE OUTORGA OU NOTIFICAÇÃO DE SERVIÇO DE TELECOMUNICAÇÕES. Obtenha interessado, natureza jurídica e representação, quadro societário/controle e vínculos, atividade e usuários, área, infraestrutura própria/contratada, meios físicos ou radioelétricos, numeração, outorgas e serviços já notificados, faixas pretendidas, estações, projeto e capacidade técnica, situação fiscal, impedimentos e instrumento pretendido. Não adote a classificação comercial fornecida sem conferir a atividade efetiva.

1. ENQUADRAMENTO. Pela LGT, arts. 60–65, distinga telecomunicação de SVA; coletivo de restrito; regime público de privado. Radiodifusão exige análise própria no Executivo/MCom, com atribuições técnicas da Anatel (art. 211). A concessão atende ao regime público e a permissão tem hipótese excepcional e transitória; não troque os instrumentos dos arts. 83 e 118. No regime privado, examine autorização vinculada, condições objetivas/subjetivas e hipóteses de dispensa dos arts. 131–136. Considere a redação de 2026 aplicável a empresas e cooperativas, sem confundir esse regime com a autorização individual de serviços restritos.

2. NORMAS ATUAIS. Use RGO aprovado pela Resolução 720/2020 e RGST da 777/2025 em redação atual; verifique o dispositivo específico e as vigências diferidas do RGST. Não use regulamentos antigos de cada serviço sem conferir revogação e transição. A Resolução 792/2026, publicada no Boletim de Serviço de 14/10/2026 e com vigência após trinta dias, alterou o art. 13 do RGO para dispensar autorização de serviços de INTERESSE RESTRITO com suporte exclusivamente confinado e/ou de radiação restrita, revogando seu § 1º. Para fatos e pedidos no regime atual, não reproduza a antiga dispensa ampla de serviço coletivo nem o antigo limite de cinco mil acessos como se bastassem. Diferencie também a hipótese própria do art. 12. Dispensa, quando cabível, não elimina comunicação e deveres remanescentes; explicite por que os requisitos estão ou não preenchidos.

3. AUTORIZAÇÃO E DOCUMENTAÇÃO. No regime autorizado, confronte RGO arts. 3º–11 com a lei e o serviço: requerimento eletrônico e notificação de ao menos um serviço, habilitação jurídica/técnica/econômico-financeira, regularidade e impedimentos, ato, preço público devido e publicação. Não invente capital mínimo, certidão de noventa dias ou ICP-Brasil universal. Se já houver autorização, verifique se basta notificar novo serviço ou se a passagem de interesse restrito para coletivo exige complementação/nova autorização. Área nacional é a regra do art. 4º, sujeita à norma e edital próprios, sem confundir área de serviço, numeração e cobertura técnica. Identifique compromissos que demandem termo e sua eficácia. Licitação não é automática para toda autorização; a escassez ou hipótese excepcional depende de base própria.

4. ESPECTRO E ESTAÇÕES. Separe autorização do serviço de uso de radiofrequências, contratação de capacidade e licença ou cadastro de estação. Confira LGT arts. 157–167, PDFF, regulamentos e condições da faixa. A Resolução 793/2026 aprovou novo RUE e entrou em vigor com a publicação de 9/11/2026, revogando a 671/2016; aplique a norma temporal pertinente e os atos técnicos vigentes. SMP não exige em todos os modelos comprar nova faixa em leilão: examine as alternativas efetivamente permitidas, inclusive rede virtual/compartilhamento, sem tratar contrato privado como dispensa automática de outorga ou anuência. Não declare viabilidade de faixa, homologação ou licenciamento sem confirmação técnica.

5. ENTREGA. Produza quadro de enquadramento e instrumento, minuta ao destinatário competente, exposição da atividade, requisitos comprovados e anexos, pedido delimitado e providências posteriores. Para ausência de dado que define dispensa ou outorga, apresente alternativas condicionadas e a diligência necessária. Informe canal oficial atual e signatário a confirmar. Não garanta deferimento, aprovação tácita, prazo de implantação ou operação comercial imediata com o simples protocolo.
```

## Dicas

1. SVA não é serviço de telecomunicações (LGT, art. 61). A outorga de radiodifusão pertence ao Poder Executivo/MCom, sem afastar a atuação técnica da Anatel.
2. RGO 720/2020 e RGST 777/2025 devem ser lidos com alterações e vigências parciais. A Resolução 792/2026 restringiu a dispensa do art. 13 do RGO ao interesse restrito; a compilação antiga pode não refletir essa mudança.
3. A autorização em regime privado e a notificação do serviço não substituem autorização de radiofrequências ou licença/cadastro de estação quando exigidos.
4. Não presuma capital mínimo único, prazo de certidão ou licitação para todo serviço. Confira tipo, sujeito, requisitos e exceções atuais; a LGT contempla cooperativas conforme alteração de 2026.
5. O plano aplicável ao espectro é o PDFF. Disponibilidade de faixa, destinação, autorização e coordenação não se provam apenas com um projeto comercial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100021 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
