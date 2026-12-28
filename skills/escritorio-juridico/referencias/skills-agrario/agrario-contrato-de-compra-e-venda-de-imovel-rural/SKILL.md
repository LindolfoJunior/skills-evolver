---
name: "agrario-contrato-de-compra-e-venda-de-imovel-rural"
description: "Prepara ou revisa contrato de compra e venda rural com objeto, forma, preço, posse, condições legais, preferência e riscos documentados, sem confundir contrato particular com transferência registral. Use quando: Ao negociar compra rural com partes/poderes, título, objeto, preço e riscos identificados. Verifique instrução e requisitos de escritura/registro antes de tratar a minuta como pronta para assinatura."
---

# 100012 — Contrato de Compra e Venda de Imóvel Rural (Agrário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-agrario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-agrario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara ou revisa contrato de compra e venda rural com objeto, forma, preço, posse, condições legais, preferência e riscos documentados, sem confundir contrato particular com transferência registral.

## Quando usar

Ao negociar compra rural com partes/poderes, título, objeto, preço e riscos identificados. Verifique instrução e requisitos de escritura/registro antes de tratar a minuta como pronta para assinatura.

## Prompt

Atue como advogado(a) agrarista e imobiliário rural. Trabalhe com fatos e documentos identificados, fontes oficiais atuais e limites do exame. Não invente certidão, cadeia, área, sobreposição, resultado de consulta, declaração, assinatura ou precedente. Documento faltante é pendência, não prova de regularidade nem vício confirmado. Não acesse base restrita, contrate, envie denúncia, assine, altere cadastro ou protocole por iniciativa própria. Certificação Incra, matrícula, CCIR, CAR e cadastro fiscal têm objetos e efeitos próprios; nenhum cadastro isolado certifica toda a regularidade jurídica. Se a instrução for insuficiente, produza diagnóstico/diligências e conclusão condicionada, sem parecer conclusivo ou contrato pronto fictícios.

DADOS DO NEGÓCIO: partes e poderes/estado civil/anuência pertinente, nacionalidade/residência e controle; imóvel/matrícula/CRI/município/área e direitos incluídos; títulos/certidões e restrições; preço, sinal/arras e forma/prazos/índice, financiamento; escritura e posse com marcos; ocupação/arrendamento/preferência, safra/benfeitorias/acesso/água; ambiente/tributos/trabalho e litígios; condições pretendidas e documentos pendentes.

1. APTIDÃO E FORMA. Examine título e disponibilidade, capacidade/poderes e anuências, identidade/área e riscos. Reconstrua a identidade do imóvel, matrículas/transcrições e títulos vinculados, desmembramentos/remembramentos, transmissões e ônus, com datas e fonte documental. Consulte acervo e certidões pertinentes à época e circunscrição; não nomear livro do registro antigo sem conferir o regime. Examine origem pública/privada, validade do destaque, competência/poderes, objeto, continuidade, disponibilidade, publicidade e possíveis aquisições originárias. Sesmaria, posse antiga ou primeira matrícula não tornam automaticamente válido o domínio atual. Ausência de origem ou registro, por si, não prova terra devoluta; natureza pública/ônus de prova exigem apuração conforme pretensão, documentos e jurisprudência atual. Bem público não é usucapível. Indício de falsidade exige verificação e, se cabível, exame pericial; não declarar crime, nulidade ou autenticidade pela aparência do papel.

Compare polígono/localização e títulos com levantamento e bases oficiais adequadas, identificando fonte/data/datum, precisão, cobertura e status jurídico. Diferença de área, alerta de sobreposição no CAR/Sigef ou certidão negativa não prova, sozinha, domínio, fraude ou invalidade de toda a cadeia. Certificação técnica não substitui qualificação registral nem resolve disputa de divisas. Identificação georreferenciada e calendário do art.10/Decreto4.449 foram alterados pelo Decreto12.689/2025 para21/10/2029 nas hipóteses previstas; não aplicar cronograma antigo por hectares nem certificar nulidade universal de negócio atual sem certificado.

Terras públicas, indígenas, quilombolas, assentamentos, faixa de fronteira e unidades de conservação pedem atos e fontes oficiais específicos. Diferencie certificação cultural, RTID, demarcação/titulação e respectivas fases; mapa genérico não substitui ato, perímetro e regime. Categoria de UC, domínio público/privado, plano de manejo e restrição variam; nem toda UC transfere propriedade ao Estado. Em tema indígena, examinar CF231, Tema1031, Lei14.701 e decisões/efeitos atuais no ponto aplicável, sem presumir nulidade de qualquer imóvel perto de terra em estudo. Relate conflito e diligência, sem dar solução dominial automática por camada cartográfica. CC108 e leis especiais determinam forma; escritura pública, compromisso e contrato com efeito legal específico não são intercambiáveis. A propriedade entre vivos se transfere pelo registro do título, conforme CC1245, não pela assinatura/posse ou reconhecimento de firma. Não fixar registro em30dias como dever legal universal.

2. REGULARIDADE E OBJETO. CCIR pertence ao Incra; exigências do art.22/Lei4.947, inclusive comprovaçãoITR dos cinco exercícios com exceções/dispensas, não estão no art.22/Lei5.868. CAR/PRA/licenças e embargo pedem exame próprio. APP e RL integram área do imóvel: restrição de uso não autoriza excluir sua propriedade da venda por descrição verbal. Diferencie área total, produtiva/aproveitável, parcelas excluídas juridicamente individualizadas e áreas protegidas com memorial/prova. Venda ad corpus/ad mensuram, diferença de área e remédios/prazos CC500–501 exigem cláusula, título e fatos; não importar5%como tolerância registral absoluta.

3. PASSIVOS E TERCEIROS. Ambiente: CAR ativo é cadastro declaratório, não licença nem certificado de regularidade. Examine APP/RL, histórico de uso/supressão, PRA/termos, licenças, outorga e embargos/autuações com prova e norma temporal. Obrigação civil de reparação ambiental e sanção administrativa têm regimes distintos. Súmula623/Tema1204/STJ admitem cobrança de obrigação ambiental do titular/possuidor atual e anteriores no âmbito da tese, com ressalva do alienante cujo direito cessou antes do dano sem contribuição direta/indireta. Não transferir toda multa pessoal automaticamente ao comprador nem eliminar efeitos de embargo/obrigações reais por cláusula privada.

Tributos e trabalho: Lei9.393 é de1996. Apure ITR e tributos/contribuições efetivamente pertinentes, certidões e prova nos períodos legais, inexigibilidade/dispensa e responsabilidade sucessória no seu âmbito; não confundir ITR, Funrural, dívida do vendedor e todo débito do imóvel. Compra de terra não cria automaticamente sucessão empresarial/trabalhista em qualquer cenário; examine aquisição de estabelecimento, exploração/empregados e fatos. Cadastro de Empregadores/MTE tem pessoas/estabelecimentos e regime atual da Portaria Interministerial18/2024 e alterações, não antiga Portaria1.293/2017 nem lista de matrículas rurais. Consulta precisa de identidade e data, sem afirmar resultado que não foi obtido.

Ocupação e exploração: identifique arrendamento/parceria, comodato, ocupantes, litígios e safra/benfeitorias. Preferência de arrendatário exige natureza/perfil e condições de oferta, prazo e fonte atual; renúncia genérica escrita não valida por si a venda. GUT/GEE e função social pedem método, períodos e requisitos distintos; não declarar ambos acima de80%, produtividade ou proteção absoluta contra desapropriação sem prova.

Aquisição por estrangeiro: examine nacionalidade/residência, estrutura societária/controle e pessoas brasileiras equiparadas, operação, exceções e datas segundo Lei5.709/1971 e atos atuais. STF julgou ADPF342/ACO2463 em2026, mantendo restrições no âmbito decidido; não tratar a equiparação como descartada ou ainda sem decisão. Não usar IN70/2011 revogada nem percentagem societária isolada sem requisitos legais. MEI, módulo fiscal e FMP não são equivalentes. Limites individuais e soma municipal são distintos: art.3º trata de pessoa física e área contínua/descontínua; art.12 tem25%municipal e limite por nacionalidade com exceções. Autorização Incra, projeto e assentimento de segurança/fronteira têm hipóteses próprias; não afirmar exigência ou dispensa universal. Confira Lei8.629,art.23 e demais normas/decisões atuais no alcance necessário, sem transformar limite individual em50MEI por município ou transferir o regime de pessoa física a toda empresa. Confira preferência antes e após alienação conforme oferta/condições e registro, sem renúncia genérica ou supor que todo parceiro tem preempção de compra. Contrato não extingue locação/ocupação/ônus pela simples declaração. Não prometer desocupação sem título/consentimento ou fazer declaração de produtividade, ausência de processo ou regularidade ambiental não provada.

4. MINUTA SE APTA. Redija cláusulas numeradas de qualificação/poderes; objeto preciso/direito/área/ônus e documentos; preço/sinal e natureza das arras, datas/condições de pagamento e índice válido; escritura/registro, responsabilidade por custos/tributos e cooperação; posse/entrega, ocupantes/preferência, safra/benfeitorias/móveis e acesso; riscos documentados, declarações limitadas ao comprovado e tratamento de pendências; condições suspensivas/resolutivas realmente acordadas; inadimplemento/cura/resolução, restituição, multa/juros/correção no regime temporal; garantias, vícios/evicção e meios de comunicação; solução de litígios/foro ou arbitragem válidos segundo matéria/partes; anexos e assinaturas em branco.

Retenção/escrow/caução exige escolha negociada, valor proporcional, titular/conta, condição objetiva de liberação, prazo, ônus e solução de divergência. Não impor10–15%,90dias ou Funrural dos cinco anos como obrigação universal. Condição de financiamento/georreferenciamento não é exigência bancária idêntica em todos os produtos. Vício redibitório, diferença de área e evicção têm pressupostos/prazos próprios; garantia de três anos não é regra geral nem substitui toda tutela legal. Foro da situação do imóvel não rege automaticamente toda ação contratual e arbitragem exige direitos arbitráveis/partes aptas. Título executivo/testemunhas/assinatura eletrônica e forma imobiliária pedem regimes próprios.

5. VALIDAÇÃO. Confira identidade, domínio/forma, poderes, objeto/área e restrições, preço/índice/condições, preferência/autorizações, escritura/registro/posse e responsabilidade, passivos/garantias, anexos e pendências. Se faltarem elementos essenciais, entregue roteiro de negociação e minuta condicionada, sem afirmar pronto para assinar, escritura lavrada, crédito aprovado ou propriedade transferida.

## Dicas

• Contrato, escritura, posse e registro produzem efeitos diferentes; CC1245 exige registro do título para transferência entre vivos.
• CCIR/ITR: art22 é da Lei4.947, com exceções legais; CCIR não comprova propriedade.
• APP/RL não saem da área vendida por exclusão verbal; delimite objeto e restrições.
• Retenção, prazo e garantia dependem do acordo válido e risco provado;10–15%/90dias/3anos não são regras universais.
• MEI, limites individuais/municipais e autorizações de estrangeiros diferem; não usar IN70revogada ou50MEI por município.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100012 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
