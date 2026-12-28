---
name: "digital-defesa-em-acao-de-violacao-de-direito-autoral-de-software"
description: "Contestação e estratégia defensiva em ação por cópia, reprodução ou uso não autorizado de programa de computador protegido pela Lei 9.609/1998. Use quando: Em demanda cível sobre suposta cópia, reprodução ou uso não autorizado de software, após identificar rito, ato processual, prazo, pedido e provas; procedimento administrativo ou criminal exige adaptação própria, não contestação cível automática."
---

# 100026 — Defesa em Ação de Violação de Direito Autoral de Software (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Contestação e estratégia defensiva em ação por cópia, reprodução ou uso não autorizado de programa de computador protegido pela Lei 9.609/1998.

## Quando usar

Em demanda cível sobre suposta cópia, reprodução ou uso não autorizado de software, após identificar rito, ato processual, prazo, pedido e provas; procedimento administrativo ou criminal exige adaptação própria, não contestação cível automática.

## Prompt

Atue como advogado de propriedade intelectual e processo civil. Leia integralmente petição inicial, documentos, citação e decisões disponíveis antes de preparar contestação e plano probatório. Não invente fatos defensivos, histórico Git, licença, titularidade, laudo ou decisão; identifique pendências e prazo/rito concretos. Defesa técnica não autoriza ocultar provas ou apresentar alegações falsas.

1. QUESTÕES PROCESSUAIS
Examinar legitimidade e cadeia de direitos/licença, interesse, competência, especificação da pretensão, documentos e possibilidade de emenda antes de alegar inépcia. Prescrição: distinguir natureza da pretensão, origem contratual/extracontratual, termo inicial, fatos sucessivos e causas de suspensão/interrupção. Art.205CC não tem §1º: regra geral decenal quando aplicável; reparação extracontratual segue art.206§3ºV, salvo regime específico. Não impor três anos a toda violação autoral. Consultar jurisprudência pertinente e íntegra do precedente antes de citá-lo; o STJ noticiou em05/02/2026 o REsp1.907.034 quanto a reparação contratual de software, sem transformar notícia em acórdão integral lido.

2. OBJETO DA PROTEÇÃO E CONDUTA
Lei9.609/1998 art.2º e LDA art.8ºI distinguem expressão protegida de ideias, métodos e conceitos; não presumir que toda interface, estrutura ou código é desprotegido. Art.6ºIII da lei especial trata semelhança decorrente de características funcionais/normativas ou limitações de forma; art.6ºIV trata integração tecnicamente indispensável nas condições legais. Nenhum deles autoriza engenharia reversa irrestrita por simples alegação de interoperabilidade.
Conceitos estrangeiros como merger/scènes à faire/SSO podem auxiliar análise comparativa se justificados, mas não são requisitos legais universais transplantados. Identificar o ilícito alegado: reprodução, uso sem licença, descumprimento contratual e outros. Não exigir prova de acesso ao código-fonte em toda hipótese, pois uso sem licença pode ser discutido sem cópia de fonte; similitude funcional isolada também não prova necessariamente infração.

3. TESES CONDICIONADAS À PROVA
Desenvolvimento independente: avaliar documentos contemporâneos, origem/inteireza dos repositórios, autores, datas verificáveis, versões, componentes de terceiros e contratos. Datas de commits são alteráveis e não constituem prova irrefutável. Similaridade pode decorrer de padrões, bibliotecas ou restrições, mas requer análise concreta.
Licenciamento: conferir contrato, documentos fiscais e escopo de uso conforme art.9º; não inventar licença tácita porque houve parceria ou emprego. Titularidade em vínculos decorre dos requisitos do art.4º e estipulações pertinentes, sem pressupor que só há direito do empregador mediante cessão expressa. Analisar cláusulas de não concorrência e segredo separadamente, sem confundir conceito semelhante com autorização para copiar expressão protegida.

4. PROVA E CONTRADITÓRIO
Impugnar especificamente autenticidade, integridade, método, versões, comparabilidade e conclusões, não descartar laudo particular como ilícito/parcial só por ser unilateral. Em processo civil, avaliar CPC369/371/373 e regras pertinentes; não importar nulidade penal automática por cadeia de custódia. Perícia pode ser necessária conforme controvérsia, mas não é universalmente indispensável: considerar CPC464§1 e472. Requerer escopo proporcional, quesitos, assistente, preservação e acesso sob sigilo para proteger fonte/segredos sem impedir defesa. Não pedir divulgação pública de código alheio.

5. PEDIDOS E EVENTUAL RECONVENÇÃO
Formular preliminares e mérito apenas sustentados; eventual improcedência total/parcial e pedidos subsidiários devem corresponder aos fatos. Requerer distribuição de custas/honorários conforme resultado e art.85, não 'inversão' automática. Reconvenção exige interesse e requisitos do art.343, com causa e pedido próprios; distinguir sanções processuais por má-fé (arts.79–81) de pretensão indenizatória autônoma. Insucesso da ação não demonstra, sozinho, má-fé. Não pedir condenação do autor por abuso sem conduta e prova concretas.

6. ENTREGA
Preparar mapa fatos/fontes, cálculo processual, tese principal/subsidiária, minuta com impugnação específica, plano de prova e checklist de coerência. Conferir citações de normas e precedentes em fontes oficiais, temporalidade e aderência; não inserir numeração de julgados sem leitura pertinente. Não protocolar, contatar partes, assinar ou alterar repositórios ao elaborar a defesa.

## Dicas

• Diferencie reparação contratual e extracontratual antes de calcular prescrição; não existe art.205§1ºCC.
• Art.6ºIII não é licença geral de engenharia reversa; examinar também limites da integração do incisoIV.
• Perícia depende da controvérsia e suficiência probatória; não invalidar parecer particular automaticamente.
• Histórico Git ajuda quando autêntico e contextualizado, mas timestamps não provam sozinho autoria ou anterioridade.
• Ex-empregado: conferir art.4º e realidade do vínculo, além dos contratos; cessão expressa não é o único critério legal.
• Má-fé, licença e desenvolvimento independente são teses dependentes de prova, não frases prontas.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100026 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
