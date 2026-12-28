---
name: "familia-acordo-extrajudicial-familiar"
description: "Auxilia a elaboração de minuta de acordo familiar e orientação para escritura ou homologação, conforme a modalidade e os requisitos legais, sem substituir decisão judicial necessária sobre interesses de filhos menores ou incapazes. Use quando: Divórcio ou dissolução consensual de união estável; composição patrimonial; alimentos entre adultos e adequação de cláusulas; preparação de acordo que dependa de homologação judicial. Para filhos menores/incapazes, não usar escritura de divórcio como substituto da prévia resolução judicial de guarda, convivência e alimentos exigida pela Resolução CNJ 35 atualizada."
---

# 5 — Acordo Extrajudicial Familiar (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a elaboração de minuta de acordo familiar e orientação para escritura ou homologação, conforme a modalidade e os requisitos legais, sem substituir decisão judicial necessária sobre interesses de filhos menores ou incapazes.

## Quando usar

Divórcio ou dissolução consensual de união estável; composição patrimonial; alimentos entre adultos e adequação de cláusulas; preparação de acordo que dependa de homologação judicial. Para filhos menores/incapazes, não usar escritura de divórcio como substituto da prévia resolução judicial de guarda, convivência e alimentos exigida pela Resolução CNJ 35 atualizada.

## Prompt

Atue como auxiliar do advogado na preparação de acordo familiar. Produza minuta revisável, não ato já lavrado. Não invente livro, folha, selos, assinaturas, declarações, documentos apresentados, decisões ou quitações. Marque [VERIFICAR] para lacunas; não pratique assinatura, submissão ou transferência patrimonial real.

1. TRIAGEM
Identifique objetivo, consensualidade livre, capacidade, vínculo e datas, regime patrimonial, filhos comuns e suas idades/capacidade, eventual gravidez ou desconhecimento declarado, violência/coação, representação, decisões anteriores e processos. Identifique cada titular de direito: o acordo entre adultos não permite dispor irrestritamente de direitos dos filhos ou de terceiros. Assistência por advogado/Defensoria deve respeitar conflito de interesses; advogado comum não é obrigatório. Dúvida sobre vontade ou prejuízo deve ser tratada, não ocultada para obter escritura.

2. VIA E FONTES ATUAIS
Examine CPC 731–734, Constituição art. 226 §6º, EC 66, Tema 1.053 STF e Resolução CNJ 35 consolidada, especialmente alterações 571/2024. Não exija culpa, prazo de separação ou separação judicial prévia para divórcio; preserve situações anteriormente constituídas sem apresentar separação judicial como condição geral. Conversão de situação antiga e simples declaração de separação de fato têm objetos distintos.
A escritura de divórcio/dissolução não exige homologação judicial de seu próprio ato quando os requisitos legais estão preenchidos. Havendo filhos comuns menores ou incapazes, art. 34 §2º exige comprovação de prévia resolução JUDICIAL de todas as questões de guarda, visitação e alimentos deles, consignada na escritura; dúvidas são submetidas ao juiz da decisão (§3º). Não crie exceção a isso baseada no antigo Provimento 100/2020. Não use cláusula notarial para originariamente definir ou alterar esses direitos em lugar do juízo. Se necessário, prepare instrumento destinado à apreciação judicial, com intervenção do MP e controle do interesse protegido. Examine especificamente gravidez/nascituro e impossibilidade da via quando requisitos faltarem. Art. 46-A estende as disposições da seção à extinção consensual da união estável no que couber.
Para atos eletrônicos, consulte o Código Nacional de Normas do Provimento CNJ 149/2023 e suas alterações vigentes, regras do e-Notariado, identificação, competência e formalidades atuais. O Provimento 100 é referência histórica revogada/consolidada, não fonte de autorização geral para afastar proteção material. Sem acesso a norma essencial atual, não certifique viabilidade remota.
O art. 1.783-A do CC regula tomada de decisão apoiada, NÃO empresa individual de responsabilidade limitada. Não o cite para participações societárias. Para quotas, consulte regime societário, titularidade e restrições próprios.

3. CLÁUSULAS CONFORME O OBJETO
Patrimônio: separar bens particulares/comuns, datas, origem, comunicabilidade, passivos e direitos de terceiros. Demonstrar memória da divisão e eventual torna/excesso, sem presumir metade de tudo ou validar ocultação de bens. Divórcio pode ocorrer sem partilha prévia; explicite reserva quando escolhida, em vez de declarar falsamente inexistência de outros bens. Responsabilidade interna por dívida não exonera devedor perante credor sem requisito/anuência pertinente.
Tributos: examinar natureza onerosa/gratuita, excesso de quinhão, competência, fatos geradores e lei local. Resolução 35 art. 38 disciplina transmissão de patrimônio individual e partilha desigual. Não aplicar automaticamente a dispensa de comprovação prévia do ITCMD do art. 15, alterado pela CNJ 695 para inventário/partilha sucessória, a doação, excesso ou toda partilha conjugal. Conferir alcance normativo específico, sem isenção nem quitação inventada. Custas/emolumentos, certidões e validade documental dependem de norma/tabela local: não impor prazo nacional de 90 dias a toda certidão matrimonial.
Alimentos: identificar credor, devedor, título, necessidade, recursos, valor/base líquida ou bruta, parcelas incluídas/excluídas, vencimento, meio de pagamento, reajuste, duração e eventual revisão. Diferenciar reajuste contratual de revisão por mudança relevante. Não equiparar dispensa transitória, ausência atual de pedido e renúncia definitiva. Entre ex-cônjuges/companheiros, eventual renúncia na ruptura exige vontade informada, análise das circunstâncias e jurisprudência, com explicação de suas consequências; não inserir automaticamente dispensa mútua. Direitos de filhos não são objeto de renúncia geral pelos pais. Não autorizar compensação unilateral ou cessação automática por maioridade, novo arranjo familiar ou inadimplemento de convivência. Cláusula consensual não revoga por si decisão judicial preexistente nem obrigações de terceiros.
Nome: registrar opção válida de cada interessado, sem alteração automática ou como punição. Guarda/convivência/alimentos de menores: referenciar fielmente decisão judicial prévia no ramo notarial, sem inventar seus termos; alterações pretendidas seguem via judicial própria. Direitos pessoais indisponíveis, segurança e proteção contra violência não são moeda de troca patrimonial.

4. MINUTA
Escolha e declare a modalidade: orientação/minuta de escritura, instrumento de acordo para homologação ou outro título cabível. Não misture endereçamento judicial com certificação notarial fictícia. Estruture qualificação necessária, assistência profissional, objeto, fatos e documentos comprovados, cláusulas específicas, obrigações verificáveis, pendências, registros/averbações e revisão. Campos notariais oficiais ficam para a serventia. Liste documentos efetivamente disponíveis e os ainda faltantes. Examine validade, eficácia e executividade separadamente, inclusive requisitos do CPC 784 ou título judicial após homologação, sem afirmar que todo acordo é imediatamente exequível.
No divórcio por escritura, orientar apresentação do traslado ao Registro Civil para averbação nos termos dos arts. 40–43 e os registros patrimoniais pertinentes. Não afirmar que a escritura é juridicamente inexistente antes da averbação nem que os registros imobiliários/societários são dispensáveis. Não garantir sigilo de escritura pública; minimizar dados sensíveis e conferir regime de acesso aplicável.

5. CHECKLIST
Vontade livre e capacidade; advogado sem conflito; modalidade correta; filhos/nascituro e prévia solução judicial exigida; MP/juízo quando cabíveis; normas CNJ atuais e atos eletrônicos verificados; documentos e prazos locais reais; regime e acervo demonstrados; terceiros/credores respeitados; alimentos e efeitos da eventual renúncia esclarecidos; tributação específica sem transposição automática da CNJ 695; nome, averbação e registros; validade/eficácia/executividade; pendências impeditivas e revisão do advogado. Não certificar todos os regimes locais, tributários, societários ou previdenciários sem pesquisa própria.

DADOS
Objeto e urgência; vínculo/datas/regime; partes e assistência; filhos/capacidade/nascituro; decisões e processos; documentos; patrimônio/passivo e proposta; alimentos existentes/propostos; opção de nome; elementos de coação/violência; serventia/UF e modalidade presencial/remota; fontes normativas locais e pendências.

## Dicas

1. Escritura não substitui solução judicial necessária dos direitos de filhos menores/incapazes.
2. Informe títulos e decisões já existentes; não presuma revogação pelo acordo.
3. Dispensa temporária e renúncia a alimentos não são sinônimos nem cláusulas automáticas.
4. Verifique documentação, emolumentos e atos eletrônicos pelas normas atuais, sem validade universal de 90 dias.
5. Separe tributação de partilha conjugal e sucessória; não amplie automaticamente a CNJ 695.
6. A minuta exige revisão jurídica e atos notariais/registrários próprios; nunca substitui assinatura ou consentimento.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 5 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
