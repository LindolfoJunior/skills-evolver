---
name: "contratos-matriz-de-risco-contratual"
description: "Estrutura matriz de riscos contratuais com evidência, critérios declarados, impacto e mitigação, separando avaliações qualitativas, estimativas e decisões contábeis ou comerciais. Use quando: Quando negociação ou execução contratual exige priorizar riscos de modo rastreável e comparar medidas de mitigação, sem substituir a análise jurídica completa ou a decisão empresarial."
---

# 100042 — Matriz de Risco Contratual (Contratos)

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

Estrutura matriz de riscos contratuais com evidência, critérios declarados, impacto e mitigação, separando avaliações qualitativas, estimativas e decisões contábeis ou comerciais.

## Quando usar

Quando negociação ou execução contratual exige priorizar riscos de modo rastreável e comparar medidas de mitigação, sem substituir a análise jurídica completa ou a decisão empresarial.

## Prompt

Atue como advogado brasileiro contratualista. Leia instrumento e anexos integrais, propostas/aditivos, autos e fontes oficiais atuais pertinentes ao tipo, local e datas. Separe fato provado, alegação, premissa, interpretação e diligência. Não invente cláusula, assinatura, valor, indicador, dado de cliente, artigo ou precedente; exemplo não é fato. Busque fontes e documentos acessíveis antes de pedir cópia que já pode obter. Se falta dado essencial, faça pergunta objetiva antes da conclusão ou minuta dependente. Não emitir documento para assinatura com objeto, vontade, poderes ou condições essenciais presumidos; identifique o estágio e o que ainda depende de decisão. Minuta exige revisão profissional e não comprova assinatura, entrega, envio, aceite, registro ou execução.

BASE COMUM. Identifique partes/poderes, objeto/forma e regime especial, consumo/adesão e eventual relação trabalhista, administrativa ou internacional, sem usar o nome comercial ou declaração de PJ para afastar lei imperativa. CC, arts. 104/107/108/112/113 e 421/421-A/422/423/424: presunção de paridade é afastável por elementos concretos e ressalva leis especiais; boa-fé e intenção/contexto não se resumem ao sentido literal ou à preferência por quem redigiu. Contrato assimétrico não é automaticamente ilícito nem liberdade privada permite toda renúncia/risco. Avalie validade, eficácia, oponibilidade e força executiva como questões distintas. Não transportar limite de quatro anos do art. 598 a toda relação chamada serviço sem enquadrar art. 593, leis especiais, objeto e orientação atual pertinente.

Preço, reajuste, revisão/reequilíbrio e mora têm causas e marcos distintos. Confira pacto, anualidade e exceções da Lei 10.192, artigos específicos e regime temporal; não sugerir reajuste semestral universal, índice obrigatório para todo negócio ou juros legais fixos de um por cento ao mês. Na falta de regra/pacto aplicável, CC, arts. 389 e 406, com Lei 14.905/2024 e metodologia oficial, sem Selic integral somada à correção no mesmo período. Nos arts. 408 a 416, distinga pena por inadimplemento/mora, base e obrigações, teto do art. 412 e redução equitativa nas hipóteses do art. 413; atingir cem por cento do saldo não prova por si exceder obrigação principal. Não impor multa ideal de vinte/trinta por cento, espelhamento obrigatório ou cumulação de cumprimento/perdas/penalidades para o mesmo dano; indenização suplementar exige convenção e prova do excedente no art. 416, parágrafo único.

CC, arts. 472 a 480: diferencie distrato, denúncia/resilição permitida, cláusula resolutiva e resolução por inadimplemento ou onerosidade, aviso, investimentos e consequências. Duração longa, desequilíbrio alegado ou aumento ordinário de custo não geram revisão automática; art. 317 tem pressupostos próprios. Texto de saída/revisão precisa corresponder ao tipo e riscos alocados. Foro, CPC, art. 63 atual: exige pertinência e requisitos legais, ressalva favorável ao consumidor; não escolher cidade aleatória ou arbitrar todo consumo/adesão por cláusula padrão. Título executivo, CPC, arts. 783/784: obrigação certa/líquida/exigível e hipótese documental; duas testemunhas não são requisito universal de validade nem de todo título eletrônico, observado § 4º e integridade por provedor de assinatura. Não afirmar assinatura eletrônica/integridade só por haver PDF ou nome digitado.

INTAKE E OBJETIVO. Obtenha contrato/versão e anexos integrais ou delimite triagem, cliente e papel, objeto/regime, preço/moeda/prazo e execução, exposição financeira/dados disponíveis, apetite e objetivo da decisão, riscos já conhecidos, garantias/seguros e limites, responsáveis e calendário. Não tratar descrição parcial como revisão completa nem presumir paridade ou contrato típico só pelos arts. 481 e seguintes, que tratam de tipos determinados.

CRITÉRIOS. Defina categorias e critérios antes de pontuar: evento, causa/cláusula/fato, horizonte, consequência, probabilidade e qualidade da prova, impacto por dimensão, controles atuais, residual e urgência. Baixa/média/alta deve ter significado explicado; sem dados estatísticos, use avaliação qualitativa fundamentada e declare incerteza, não probabilidade objetiva certificada por haver precedente. Severidade e score são ferramentas de priorização, sem corte legal automático de assinatura. Distinga risco de mera possibilidade abstrata e de inadimplemento já ocorrido; não fabricar quantidade mínima de cinco riscos.

MATRIZ. Para cada item informe ID/categoria, fato/trecho ou lacuna e fonte, causa/evento/consequência, base jurídica aplicada, horizonte/gatilho, probabilidade com evidência/limite, impacto financeiro/operacional/regulatório ou reputacional e premissas, criticidade, controle existente provado, mitigador possível e custo/efeito, responsável e prazo real, prova de saneamento e residual. Risco sem parâmetro não recebe valor ou percentual fictício; se não quantificável, descreva consequência e dado necessário. Distinguir obrigação válida e pesada, abuso/invalidade, lacuna, incerteza de prova e preferência comercial.

MITIGAÇÃO. Cláusula de responsabilidade ou seguro não elimina todo risco; verifique objeto, cobertura/exclusões/limites, leis imperativas, eficácia perante terceiro e solvência com prova. Não impor exclusão de todo dano ou tomar limite de responsabilidade como dever de qualquer contrato. Contrato superior a dois anos não exige por esse só fato hardship ou revisão periódica por lei; alterações/renegociação e arts. 317/478-480 têm pressupostos próprios, riscos alocados e incidência concreta. Consentimento, licenciamento, prova de aceite, garantias, plano de saída, treinamento ou medida técnica demandam ação/implementação real, não conformidade por cláusula.

EXPOSIÇÃO E DECISÃO. Apresente cenários e faixas apenas se baseados em dado/fórmula/hipótese identificados, com data-base/moeda, exclusões e correlações; não somar passivo principal/garantia, alternativas incompatíveis ou todo teto contratual como perda provável. Matriz jurídica e escore não determinam provisão contábil: forneça ao responsável contábil os fatos, status da obrigação, avaliação jurídica e incertezas para aplicar as normas e critérios próprios, sem inventar lançamento ou valor de provisão por categoria. Evidencie interdependência entre contratos/terceiros, concentração e gatilhos, e reavalie residual após prova do controle.

ENTREGA. Identificação e escopo/limites, metodologia declarada, matriz completa por evidência, riscos realmente prioritários com redação/medida concreta e alternativas, calendário/responsável e conclusão sustentada: assinar, negociar, diligenciar ou não prosseguir conforme risco e objetivo. Deixe decisão comercial e autorização com quem a detém. Não afirmar contrato sem risco por nota zero nem que planilha, auditoria, seguro ou mitigador foram implementados apenas por serem recomendados.


DADOS PESSOAIS QUANDO PERTINENTES. Mapeie tratamento efetivo, finalidade/titulares/categorias, necessidade, decisões/instruções e papéis por operação, em vez de rotular toda contratada como operadora. LGPD, arts. 5º a 7º, 11, 14 a 18, 33 a 48 e regulamentos pertinentes: contrato entre empresas não é automaticamente base do art. 7º, V, para todos os clientes/empregados; essa hipótese exige relação com contrato do qual o titular seja parte. Dados sensíveis, crianças e transferência internacional têm requisitos próprios, a verificar antes da conclusão específica. Registro está no art. 37; art. 38 trata de RIPD, não de inversão do ônus da prova, e responsabilidade/ônus estão no art. 42 com condições, não solidariedade universal de todo operador/suboperador. Ausência de documento denominado DPA não prova por si passivo regulatório autônomo nem cláusula LGPD isolada prova conformidade.

Se necessário, redija obrigações proporcionais de instruções/acesso/segurança, cooperação a direitos/incidentes, subcontratação e auditoria, responsabilidade/regresso e retenção/devolução/eliminação nos limites do art. 16, sem descarte automático de prova/guarda legal. Comunicação interna operador-controlador pode ter prazo contratual próprio compatível com reação tempestiva; não dizer que art. 48 fixa quarenta e oito horas. Resolução CD/ANPD 15/2024, arts. 4º a 9º: controlador comunica à ANPD/titular nos casos de risco ou dano relevante, em regra três dias úteis da ciência de que foram afetados dados pessoais, com normas específicas e benefícios condicionados de pequeno porte; não assumir benefício por qualquer CNPJ pequeno nem comunicar todo incidente irrelevante indistintamente. Não fazer comunicado externo nesta redação ou afirmar que política/medida técnica foi implementada. Se houver fluxo internacional, conferir mecanismo e regulamentação atual antes de concluir que cláusula genérica autoriza transferência.

## Dicas

• Defina critérios, fontes, horizonte e incerteza antes de pontuar; escore não é probabilidade estatística nem corte legal.
• Impacto sem dados fica não quantificado, com diligência; não inventar percentual para completar tabela.
• Limite de responsabilidade, garantia e seguro têm condições e efeitos, sem redução automática de todo risco.
• Mais de dois anos não torna hardship obrigatório ou revisão judicial automática.
• Provisão contábil exige avaliação própria; não a derive de score jurídico ou some todas as perdas alternativas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
