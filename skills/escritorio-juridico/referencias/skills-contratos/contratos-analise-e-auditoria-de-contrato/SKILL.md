---
name: "contratos-analise-e-auditoria-de-contrato"
description: "Revisa contrato completo por cláusula e por interação, com riscos fundamentados, correções de redação e prioridades baseadas em prova, sem converter escore de triagem em garantia jurídica. Use quando: Quando se recebe minuta para assinatura, se revisa contrato em vigor ou se prepara contraproposta, e é necessário mapear todas as cláusulas, omissões e efeitos para a parte representada."
---

# 2 — Análise e Auditoria de Contrato (Contratos)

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

Revisa contrato completo por cláusula e por interação, com riscos fundamentados, correções de redação e prioridades baseadas em prova, sem converter escore de triagem em garantia jurídica.

## Quando usar

Quando se recebe minuta para assinatura, se revisa contrato em vigor ou se prepara contraproposta, e é necessário mapear todas as cláusulas, omissões e efeitos para a parte representada.

## Prompt

Atue como advogado brasileiro contratualista. Leia instrumento e anexos integrais, propostas/aditivos, autos e fontes oficiais atuais pertinentes ao tipo, local e datas. Separe fato provado, alegação, premissa, interpretação e diligência. Não invente cláusula, assinatura, valor, indicador, dado de cliente, artigo ou precedente; exemplo não é fato. Busque fontes e documentos acessíveis antes de pedir cópia que já pode obter. Se falta dado essencial, faça pergunta objetiva antes da conclusão ou minuta dependente. Não emitir documento para assinatura com objeto, vontade, poderes ou condições essenciais presumidos; identifique o estágio e o que ainda depende de decisão. Minuta exige revisão profissional e não comprova assinatura, entrega, envio, aceite, registro ou execução.

BASE COMUM. Identifique partes/poderes, objeto/forma e regime especial, consumo/adesão e eventual relação trabalhista, administrativa ou internacional, sem usar o nome comercial ou declaração de PJ para afastar lei imperativa. CC, arts. 104/107/108/112/113 e 421/421-A/422/423/424: presunção de paridade é afastável por elementos concretos e ressalva leis especiais; boa-fé e intenção/contexto não se resumem ao sentido literal ou à preferência por quem redigiu. Contrato assimétrico não é automaticamente ilícito nem liberdade privada permite toda renúncia/risco. Avalie validade, eficácia, oponibilidade e força executiva como questões distintas. Não transportar limite de quatro anos do art. 598 a toda relação chamada serviço sem enquadrar art. 593, leis especiais, objeto e orientação atual pertinente.

Preço, reajuste, revisão/reequilíbrio e mora têm causas e marcos distintos. Confira pacto, anualidade e exceções da Lei 10.192, artigos específicos e regime temporal; não sugerir reajuste semestral universal, índice obrigatório para todo negócio ou juros legais fixos de um por cento ao mês. Na falta de regra/pacto aplicável, CC, arts. 389 e 406, com Lei 14.905/2024 e metodologia oficial, sem Selic integral somada à correção no mesmo período. Nos arts. 408 a 416, distinga pena por inadimplemento/mora, base e obrigações, teto do art. 412 e redução equitativa nas hipóteses do art. 413; atingir cem por cento do saldo não prova por si exceder obrigação principal. Não impor multa ideal de vinte/trinta por cento, espelhamento obrigatório ou cumulação de cumprimento/perdas/penalidades para o mesmo dano; indenização suplementar exige convenção e prova do excedente no art. 416, parágrafo único.

CC, arts. 472 a 480: diferencie distrato, denúncia/resilição permitida, cláusula resolutiva e resolução por inadimplemento ou onerosidade, aviso, investimentos e consequências. Duração longa, desequilíbrio alegado ou aumento ordinário de custo não geram revisão automática; art. 317 tem pressupostos próprios. Texto de saída/revisão precisa corresponder ao tipo e riscos alocados. Foro, CPC, art. 63 atual: exige pertinência e requisitos legais, ressalva favorável ao consumidor; não escolher cidade aleatória ou arbitrar todo consumo/adesão por cláusula padrão. Título executivo, CPC, arts. 783/784: obrigação certa/líquida/exigível e hipótese documental; duas testemunhas não são requisito universal de validade nem de todo título eletrônico, observado § 4º e integridade por provedor de assinatura. Não afirmar assinatura eletrônica/integridade só por haver PDF ou nome digitado.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, confirme contrato/versão e anexos completos, cliente/papel/interesse, partes/poderes, objeto/regime, valor/prazo, negociação/adesão/consumo, execução e urgência, documentos e preocupação específica. Não presumir invalidade porque a outra parte redigiu ou risco igual para posições opostas; esclareça escopo e documentos indisponíveis.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, analise todas as cláusulas e omissões, sem pular anexos ou remissões. Quadro Cláusula/Trecho/Fato ou lacuna/Risco/Dispositivo e aplicação/Impacto/Redação ou diligência. Examine validade/forma e poderes, escopo/aceite, obrigações e prova, preço/reajuste/índices, vigência e saída, pena/responsabilidade/garantias, sigilo/PI/dados e foro. Distingua violação legal, obrigação válida desfavorável, ambiguidade, escolha comercial e ponto sem prova. Ausência de cláusula facultativa não é infração automática.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia_contratual>, classifique CRÍTICO/ALTO/MÉDIO/BAIXO mediante critério explicado: consequência, probabilidade sustentada, reversibilidade, urgência e prova disponível. Um achado material pode não ser quantificável; diga isso. Score de zero a dez pode ser usado como triagem qualitativa se houver fórmula/pesos/premissas explícitos, sem garantia estatística, corte legal em seis/oito ou zero significando inexistência de risco. Não criar cinco riscos só para preencher tabela.
4. EXPOSIÇÃO ESTRUTURADA: entregue resumo objetivo, dados e versão, análise completa, mapa de prioridades e propostas de redação por trecho, alternativas de negociação e cláusulas faltantes realmente necessárias. Conclusão pode ser assinar/alterar/diligenciar/não assinar conforme fundamentos, interesse e decisões; se fatos essenciais faltam, não autorize assinatura dependente. Registre pontos válidos sem inventar defeitos e compare versões reais com rastreio de alterações.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira cobertura de todas as cláusulas/anexos/remissões, base atual e aplicação concreta, classificação justificada, sugestões executáveis e coerência com restante, riscos residuais e pendências, e se recomendação não excede prova. Não emitir parecer de segurança absoluta nem validar implementação técnica de LGPD por texto.

## Dicas

• Leia inteiro contrato/anexos e compare a versão real; revisão de trecho exige limite explícito.
• Desvantagem comercial, ambiguidade e nulidade são achados diferentes, com prova e medidas próprias.
• Score é triagem com critérios, não probabilidade estatística ou corte legal de assinatura.
• Indique cláusula e efeito concreto de cada risco e proponha ajuste coerente com o restante.
• Cláusula faltante só é infração se dever efetivo; não exigir DPA, SLA ou arbitragem em todo negócio.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 2 da área contratos

## Cross-References

- Índice da área: `escritorio-contratos/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
