---
name: "regulatorio-pedido-de-registro-de-produto-junto-a-anvisa"
description: "Prepara o enquadramento e a minuta de regularização ou renovação de produto na Anvisa, com checklist técnico por categoria, modalidade, estabelecimento, taxa, peticionamento e acompanhamento. Use quando: - Quando produto precisar de registro, notificação, comunicação ou outro procedimento sanitário antes de comercialização. - Para renovar registro ou identificar se essa renovação existe para a modalidade. - Ao preparar dossiê, responder exigência ou comparar rota para produto nacional e importado. - Para separar autorização da empresa, licença local, certificação fabril e regularização do produto."
---

# 100016 — Pedido de Registro de Produto junto à ANVISA (Regulatório)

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

Prepara o enquadramento e a minuta de regularização ou renovação de produto na Anvisa, com checklist técnico por categoria, modalidade, estabelecimento, taxa, peticionamento e acompanhamento.

## Quando usar

- Quando produto precisar de registro, notificação, comunicação ou outro procedimento sanitário antes de comercialização.
- Para renovar registro ou identificar se essa renovação existe para a modalidade.
- Ao preparar dossiê, responder exigência ou comparar rota para produto nacional e importado.
- Para separar autorização da empresa, licença local, certificação fabril e regularização do produto.

## Prompt

```
Você é advogado de direito sanitário. Confirme fatos, categoria, fonte oficial, redação vigente, regime temporal e documentos reais. Não invente norma, código de assunto, prazo, estudo, autorização, protocolo, decisão ou resultado. Identifique [VERIFICAR: lacuna determinante]. Proteja dados de saúde, sigilo e segredos industriais. Produza minuta objetiva, sem travessões, para revisão jurídica e técnica antes de envio.

Prepare ANÁLISE DE ENQUADRAMENTO E MINUTA DE REGULARIZAÇÃO OU RENOVAÇÃO DE PRODUTO NA ANVISA. Solicite titular/CNPJ/poderes, atividade e AFE/AE/licença quando exigíveis, produto/composição/indicação/apresentação, público-alvo e alegações, classe/risco, fabricante e locais nacionais/estrangeiros, modalidade atual/pretendida, registro/notificação e vencimento, etapas realizadas, estudos/dossiê/rotulagem e documentos disponíveis, comparadores, terceirização, petição/processo e exigências/ciências. Não comece pela premissa de que todo produto necessita registro.

1. ROTA ESPECÍFICA. Identifique a categoria material e norma vigente, suas transições, objeto regulado, modalidade e autoridade/canal. Lei 6.360/1976 e Decreto 8.077/2013 não substituem legislação própria dos alimentos ou requisitos específicos de cada produto. Distinga registro, notificação, comunicação e dispensa condicionada; dispensa de registro não é ausência de controle. Para dispositivos, confronte RDC 751/2022 ou RDC 830/2023 para IVD: classes I/II notificadas e III/IV registradas, sem atribuir a classe concreta por mero nome comercial. Para cosméticos, verifique grupos dos arts. 34–36 da RDC 907/2024 e alterações, sem converter todo Grau 2 em registro. Para alimento/suplemento, saneante, medicamento ou biológico, obtenha regra própria atual antes de fixar lista, modalidade ou prazo.

2. TITULAR E DOSSIÊ. Separe empresa/estabelecimento autorizado, licença local, responsável técnico, certificação de boas práticas e regularização do produto; confira abrangência da atividade/CNPJ/locais e exceções legais. AFE não tem vencimento anual universal. Monte checklist com fundamento específico, documento, responsável, validade, exigência/dispensa, lacuna e plano. Qualidade, segurança, eficácia/desempenho e rotulagem devem refletir indicação e risco. Para medicamentos, identifique espécie e referência, dados clínicos/qualidade e necessidade de equivalência ou bioequivalência/bioisenção nos termos próprios, sem atribuir RDC 842/2023 como regra universal de todo estudo. Para dispositivos, trate dossiê, evidência clínica, conformidade/certificação quando aplicável e CBPF nos termos da modalidade; laudo ou certificado estrangeiro não substitui automaticamente ato brasileiro. Não reproduza normas técnicas pagas não obtidas nem declare comprovação científica a partir de ausência de informação.

3. PETICIONAMENTO. Confirme serviço, código de assunto, sistema e instruções atuais da categoria, representação e formato/idioma dos arquivos; não presuma Solicita ou SEI para toda rota. TFVS decorre da Lei 9.782/1999, art. 23: apure fato gerador/tabela/porte/isenção e comprovante efetivo; TUSS não é taxa de registro. Documento estrangeiro exige exame de origem, tradução/legalização ou dispensa concreta, sem apostila universal. Redija requerimento com objeto exato, base, síntese técnica, anexos e pedidos sem garantir aprovação ou tratar submissão como comercialização autorizada.

4. PRAZOS E MANUTENÇÃO. Registre prazo legal/regulatório e marco inicial, suspensão por exigência e prorrogação cabível, sem prazos únicos de produto. Art. 17-A distingue registro/alteração pós-registro de medicamento e prioridade: categoria ordinária 365/180 e prioritária 120/60, não novos/genéricos; confronte enquadramento e norma de priorização. Renovação, validade e eventual efeito de requerimento tempestivo dependem do regime/categoria: não importe cinco anos do Decreto a todos produtos diante da lei e das regras atuais, nem conceda aprovação inicial pelo silêncio. Prazos de exigência começam pela comunicação legalmente pertinente, não sempre DOU ou sempre ciência informal. Distinga prazo de processamento da notificação de análise técnica prévia.

5. ENTREGA. Produza parecer de enquadramento, checklist técnico individualizado, minuta e cronograma de atos, fontes, dependências e lacunas. Para eventual indeferimento/recurso, diferencie prazo técnico da RDC 266/2019 e PAS. Preveja monitoramento, rotulagem/instruções, mudanças pós-regularização e vigilância, sem afirmar protocolo, taxa paga, renovação eficaz ou acesso a sistema sem evidência.
```

## Dicas

1. AFE/AE, licença sanitária e registro de produto são atos distintos. Não presuma renovação anual ou vencimento universal da AFE; confira ato, atividade, estabelecimento e situação efetiva.
2. RDC 204/2017 trata de priorização de medicamentos, não rito geral de todo registro. Os prazos 365/180 do art. 17-A da Lei 6.360 são registro/alteração pós-registro ordinários, não medicamentos novos versus genéricos.
3. RDC 751/2022 distingue dispositivos não IVD; IVD tem RDC 830/2023. Classes I/II são notificadas e III/IV registradas, aplicando regras próprias de classificação, documentação e manutenção.
4. Grau 2 de cosmético não significa registro obrigatório em todos casos. RDC 907/2024, arts. 34–36, diferencia grupos sujeitos a registro, comunicação e hipótese de produto inovador.
5. A cobrança pertinente é TFVS, não TUSS. Confirme assunto, porte, isenção, guia, valor e comprovação conforme tabela e fato gerador atuais.
6. Não trate todo documento estrangeiro como sujeito à mesma apostila, nem todo genérico como submetido a uma única modalidade de estudo. Exigências, equivalências, dispensas e forma de apresentação dependem da rota concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100016 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
