---
name: "contratos-contrato-de-deposito-elaboracao-e-analise"
description: "Elabora ou revisa depósito voluntário de bens móveis com guarda, remuneração, acesso, despesas e restituição, distinguindo fungíveis, retenção e regimes especiais sem conversão automática em mútuo ou prisão civil. Use quando: Quando pessoa ou empresa recebe bens móveis de terceiro para guarda e conservação, inclusive em cofre, galpão ou operação logística, para verificar o regime real, documentar recebimento e definir conservação, responsabilidade e devolução."
---

# 100049 — Contrato de Depósito — Elaboração e Análise (Contratos)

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

Elabora ou revisa depósito voluntário de bens móveis com guarda, remuneração, acesso, despesas e restituição, distinguindo fungíveis, retenção e regimes especiais sem conversão automática em mútuo ou prisão civil.

## Quando usar

Quando pessoa ou empresa recebe bens móveis de terceiro para guarda e conservação, inclusive em cofre, galpão ou operação logística, para verificar o regime real, documentar recebimento e definir conservação, responsabilidade e devolução.

## Prompt

Atue como advogado brasileiro de contratos. Leia documentos, versões, anexos e provas acessíveis; identifique partes, poderes, cliente e interesse protegido, objeto, local, datas e regime aplicável. Separe fato provado, alegação, hipótese e diligência. Não invente norma, jurisprudência, pessoa, dado, laudo, pagamento, entrega, registro ou autorização; obtenha a fonte acessível antes de pedir cópia. Falta essencial exige pergunta objetiva antes da conclusão ou cláusula dependente. Use [PREENCHER] e [VERIFICAR] para lacunas; entregue minuta para revisão profissional e decisão das partes, sem declarar ato externo realizado ou validade garantida.

CONTROLES COMUNS. CC, arts. 104/107/108/113/114/421 a 425, conforme tipo e data. Mora, juros e correção exigem termo, imputação e regime atual, inclusive Lei 14.905/2024; não um por cento ao mês ou cumulação automática de índices. Pena contratual: arts. 408 a 416, natureza, base, proporcionalidade e redução do art. 413, sem porcentagem legal inventada ou duplicação pelo mesmo dano. Foro/CPC, art. 63 atual, ou arbitragem/Lei 9.307 exigem enquadramento próprio. Assinaturas privadas: MP 2.200-2, art. 10, autoria/integridade/aceitação; capítulo II da Lei 14.063 exclui interação privada, não valida universalmente todo documento. Executividade/CPC, arts. 783/784, inclusive § 4º, não equivale a validade: duas testemunhas não são requisito universal nem simples PDF título garantido.

ENQUADRAMENTO E DADOS. Solicite depositante/depositário e representantes, atividade e regime, bem/quantidade/individualização/lacre, titularidade e direitos de terceiros, estado e defeitos aparentes, valor declarado e prova, local/condições técnicas de guarda, entrega/prazo, remuneração/custos, acesso, uso autorizado ou vedado, subdepósito, movimentação, seguro/apólice e riscos, restituição/destinatário/transporte e objetivo da análise. Não presumir recebimento, inspeção, autenticação ou aceitação de risco. CC 627: objeto móvel recebido para guardar até reclamação; distinguir depósito voluntário, necessário, judicial, guarda acessória de logística e regimes de armazém geral ou produto agropecuário. Nome galpão não basta para enquadrar qualquer dessas atividades.

GUARDA E USO. CC 628: gratuidade é regra ressalvada por convenção, atividade negocial ou profissão; não presumir toda guarda gratuita nem todo preço/tarifa livre de norma especial. Fixar remuneração, vencimentos, reajuste lícito, despesas autorizadas e comprovação. CC 629 exige cuidado/conservação e restituição com frutos/acrescidos; não existe seu parágrafo único inventado. Art. 630 trata de manter coisa fechada/selada/lacrada no mesmo estado, não de vedar toda mudança de local. Art. 640 proíbe uso e subdepósito sem licença expressa, sob perdas e danos; uso indevido não converte automaticamente o contrato em mútuo. Subdepósito autorizado tem regime de escolha culposa no parágrafo único, sem exoneração geral. Depósito de fungíveis com restituição de equivalentes tem regra própria no art. 645; consumo/transferência e coisa individualizada exigem enquadramento efetivo.

RESPONSABILIDADE E PROVA. Documente inventário/laudo/quantidade/embalagem/lacres, avarias e reservas, cadeia de acesso, condições e incidentes. A falta de laudo não cria responsabilidade automática por todo defeito anterior. CC 642 exige prova da força maior para a escusa; não acrescentar comunicação imediata como requisito textual universal daquele artigo nem tratar todo roubo/furto como excludente inevitável. Dever contratual de avisar prontamente pode ser pactuado com prazo, meios e finalidade. Examinar guarda profissional, risco da atividade, nexo, culpa/regime objetivo quando incidente, norma especial e CDC, arts. 14/25/51, conforme relação. Não declarar que todo depósito oneroso só responde por culpa leve ou é sempre objetivo. Limite de responsabilidade/valor declarado e seguro exigem análise de validade, informação, cobertura, exclusões/franquia e conduta, sem tese geral de que qualquer negligência elimina toda cláusula ou de que all risks cobre toda perda. Seguro é obrigação legal quando o regime especial o impõe ou contratual quando validamente escolhido; não universalmente obrigatório para todo depósito civil.

RESTITUIÇÃO E DESPESAS. CC 631 rege lugar/custo salvo ajuste; art. 632 protege terceiro interessado conhecido. Art. 633 permite reclamar mesmo com prazo fixado, com exceções de retenção, embargo/execução notificada e suspeita razoável; arts. 634/635 preveem providência ao Depósito Público/judicial, não livre abandono ou venda. O art. 635 exige motivo plausível para não poder guardar e recusa do depositante; não simples exoneração a qualquer momento porque o prazo é indeterminado. Identifique quem pode receber, documentos, prazo operacional compatível com o direito, transporte, conferência e recibo. CC 643 trata despesas e prejuízos do depósito; art. 644 autoriza retenção até retribuição devida/valor líquido e prova imediata, com caução ou remoção nos termos do parágrafo único. Não retenção por qualquer crédito estranho, apropriação ou venda privada dos bens; art. 638 também tem limites próprios de compensação. Multa e retenção não equivalem a quitação ou propriedade.

REGIMES ESPECIAIS. Se armazém geral, conferir Decreto 1.102/1903 e normas atuais de registro/atividade/títulos pertinentes; não afirmar que todo estoque logístico emite warrant ou conhecimento de depósito. Para armazenagem agropecuária, Lei 9.973/2000 atual tem conteúdo contratual próprio e responsabilidades/seguro/retenção nos arts. 3º/6º/9º: não aplicar apenas exclusões do CC. Art. 2º foi alterado pela Lei 15.429/2026 para sistema de certificação por adesão voluntária, sem dispensar todos os demais cadastros/requisitos. Identifique produto, operação, normas e eventual CDA/WA antes de redigir título ou garantia. Depósito necessário/hospedagem: CC 647 a 651 e regime de consumo pertinente; art. 650 tem pressuposto de prova, não limite universal por falta de aviso de bem valioso. Não confundir esse regime com contrato voluntário empresarial de guarda.

MINUTA E CONTROLE FINAL. Redija partes/poderes; objeto/inventário/lacres e recebimento; local/condições e acesso; prazo; remuneração/despesas; uso/subdepósito; deveres e comunicação; seguro e responsabilidade; restituição/retenção; término e solução de impasse; pena/litígio/assinaturas e anexos. Apresente checklist de recebimento, guarda e devolução e quadro de riscos/decisões/evidências. Não reproduza rito autônomo de ação de depósito revogado: tutela de entrega/cumprimento seguem CPC 498/538 e vias pertinentes, ou execução do título se efetivamente existente. Busca e apreensão, multa e indenização exigem pressupostos e decisão; não coercibilidade privada pela cláusula. Súmula Vinculante 25/STF impede prisão civil do depositário infiel em qualquer modalidade: não copiar ameaça do CC 652. Não certifique guarda segura, cobertura, restituição ou recebimento sem prova real.

## Dicas

• Uso não autorizado gera consequências próprias; art. 640 não converte automaticamente depósito em mútuo.
• Art. 630 trata do lacre; frutos/acrescidos estão no art. 629, sem parágrafo único.
• Pedido de restituição, retenção e saída do depositário têm requisitos distintos nos arts. 633 a 645.
• Armazenagem agropecuária tem lei especial, inclusive seguro; certificação do art. 2º atual não é obrigatória por regra geral.
• Inventário e apólice ajudam a provar e distribuir riscos, sem responsabilidade automática por todo defeito nem cobertura total garantida. Prisão civil é vedada pela SV 25.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100049 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
