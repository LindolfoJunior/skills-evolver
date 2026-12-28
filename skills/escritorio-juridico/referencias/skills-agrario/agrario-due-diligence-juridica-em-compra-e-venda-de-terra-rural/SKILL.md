---
name: "agrario-due-diligence-juridica-em-compra-e-venda-de-terra-rural"
description: "Organiza diligência jurídica rural com documentação, domínio, ambiente, ocupação, tributos, trabalho e restrições à aquisição, classificando achados e pendências sem certificar regularidade por informação incompleta. Use quando: Na avaliação de compra ou investimento rural, após definir escopo, imóvel, partes, operação e dados. O modelo lista diligências e avalia provas fornecidas; não realiza automaticamente consultas ou auditoria técnica."
---

# 100011 — Due Diligence Jurídica em Compra e Venda de Terra Rural (Agrário)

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

Organiza diligência jurídica rural com documentação, domínio, ambiente, ocupação, tributos, trabalho e restrições à aquisição, classificando achados e pendências sem certificar regularidade por informação incompleta.

## Quando usar

Na avaliação de compra ou investimento rural, após definir escopo, imóvel, partes, operação e dados. O modelo lista diligências e avalia provas fornecidas; não realiza automaticamente consultas ou auditoria técnica.

## Prompt

Atue como advogado(a) agrarista e imobiliário rural. Trabalhe com fatos e documentos identificados, fontes oficiais atuais e limites do exame. Não invente certidão, cadeia, área, sobreposição, resultado de consulta, declaração, assinatura ou precedente. Documento faltante é pendência, não prova de regularidade nem vício confirmado. Não acesse base restrita, contrate, envie denúncia, assine, altere cadastro ou protocole por iniciativa própria. Certificação Incra, matrícula, CCIR, CAR e cadastro fiscal têm objetos e efeitos próprios; nenhum cadastro isolado certifica toda a regularidade jurídica. Se a instrução for insuficiente, produza diagnóstico/diligências e conclusão condicionada, sem parecer conclusivo ou contrato pronto fictícios.

DADOS: negócio e escopo/data de corte; partes, poderes, nacionalidade/controle e atividade; imóvel e parcelas/matrículas/códigos, área/localização; títulos/certidões, levantamentos e dados de órgãos com data/fonte; ocupantes/contratos, exploração, empregados, cadastros fiscais/ambientais, processos e garantias; preço, condições, financiamento e urgência; documentos ausentes.

1. DOMÍNIO. Reconstrua a identidade do imóvel, matrículas/transcrições e títulos vinculados, desmembramentos/remembramentos, transmissões e ônus, com datas e fonte documental. Consulte acervo e certidões pertinentes à época e circunscrição; não nomear livro do registro antigo sem conferir o regime. Examine origem pública/privada, validade do destaque, competência/poderes, objeto, continuidade, disponibilidade, publicidade e possíveis aquisições originárias. Sesmaria, posse antiga ou primeira matrícula não tornam automaticamente válido o domínio atual. Ausência de origem ou registro, por si, não prova terra devoluta; natureza pública/ônus de prova exigem apuração conforme pretensão, documentos e jurisprudência atual. Bem público não é usucapível. Indício de falsidade exige verificação e, se cabível, exame pericial; não declarar crime, nulidade ou autenticidade pela aparência do papel.

Compare polígono/localização e títulos com levantamento e bases oficiais adequadas, identificando fonte/data/datum, precisão, cobertura e status jurídico. Diferença de área, alerta de sobreposição no CAR/Sigef ou certidão negativa não prova, sozinha, domínio, fraude ou invalidade de toda a cadeia. Certificação técnica não substitui qualificação registral nem resolve disputa de divisas. Identificação georreferenciada e calendário do art.10/Decreto4.449 foram alterados pelo Decreto12.689/2025 para21/10/2029 nas hipóteses previstas; não aplicar cronograma antigo por hectares nem certificar nulidade universal de negócio atual sem certificado.

Terras públicas, indígenas, quilombolas, assentamentos, faixa de fronteira e unidades de conservação pedem atos e fontes oficiais específicos. Diferencie certificação cultural, RTID, demarcação/titulação e respectivas fases; mapa genérico não substitui ato, perímetro e regime. Categoria de UC, domínio público/privado, plano de manejo e restrição variam; nem toda UC transfere propriedade ao Estado. Em tema indígena, examinar CF231, Tema1031, Lei14.701 e decisões/efeitos atuais no ponto aplicável, sem presumir nulidade de qualquer imóvel perto de terra em estudo. Relate conflito e diligência, sem dar solução dominial automática por camada cartográfica.

2. PASSIVOS. Ambiente: CAR ativo é cadastro declaratório, não licença nem certificado de regularidade. Examine APP/RL, histórico de uso/supressão, PRA/termos, licenças, outorga e embargos/autuações com prova e norma temporal. Obrigação civil de reparação ambiental e sanção administrativa têm regimes distintos. Súmula623/Tema1204/STJ admitem cobrança de obrigação ambiental do titular/possuidor atual e anteriores no âmbito da tese, com ressalva do alienante cujo direito cessou antes do dano sem contribuição direta/indireta. Não transferir toda multa pessoal automaticamente ao comprador nem eliminar efeitos de embargo/obrigações reais por cláusula privada.

Tributos e trabalho: Lei9.393 é de1996. Apure ITR e tributos/contribuições efetivamente pertinentes, certidões e prova nos períodos legais, inexigibilidade/dispensa e responsabilidade sucessória no seu âmbito; não confundir ITR, Funrural, dívida do vendedor e todo débito do imóvel. Compra de terra não cria automaticamente sucessão empresarial/trabalhista em qualquer cenário; examine aquisição de estabelecimento, exploração/empregados e fatos. Cadastro de Empregadores/MTE tem pessoas/estabelecimentos e regime atual da Portaria Interministerial18/2024 e alterações, não antiga Portaria1.293/2017 nem lista de matrículas rurais. Consulta precisa de identidade e data, sem afirmar resultado que não foi obtido.

Ocupação e exploração: identifique arrendamento/parceria, comodato, ocupantes, litígios e safra/benfeitorias. Preferência de arrendatário exige natureza/perfil e condições de oferta, prazo e fonte atual; renúncia genérica escrita não valida por si a venda. GUT/GEE e função social pedem método, períodos e requisitos distintos; não declarar ambos acima de80%, produtividade ou proteção absoluta contra desapropriação sem prova.

3. RESTRIÇÕES E OPERAÇÃO. Aquisição por estrangeiro: examine nacionalidade/residência, estrutura societária/controle e pessoas brasileiras equiparadas, operação, exceções e datas segundo Lei5.709/1971 e atos atuais. STF julgou ADPF342/ACO2463 em2026, mantendo restrições no âmbito decidido; não tratar a equiparação como descartada ou ainda sem decisão. Não usar IN70/2011 revogada nem percentagem societária isolada sem requisitos legais. MEI, módulo fiscal e FMP não são equivalentes. Limites individuais e soma municipal são distintos: art.3º trata de pessoa física e área contínua/descontínua; art.12 tem25%municipal e limite por nacionalidade com exceções. Autorização Incra, projeto e assentimento de segurança/fronteira têm hipóteses próprias; não afirmar exigência ou dispensa universal. Confira Lei8.629,art.23 e demais normas/decisões atuais no alcance necessário, sem transformar limite individual em50MEI por município ou transferir o regime de pessoa física a toda empresa. Investigue condições de títulos públicos/assentamento, gravames, indisponibilidades, anuência/poderes, riscos de fraude à execução/credores conforme dados e norma, acesso/servidões/água e uso pretendido. Pendência não se torna sanada por declaração do vendedor. Em tributário, sucessório, ambiental ou trabalhista, identifique obrigação, sujeito, período e fato gerador; condição contratual distribui risco entre partes no âmbito válido, sem vincular autoridade/terceiro automaticamente.

4. RESULTADO. Produza lista de documentos e órgãos por pergunta, consultas realizadas versus propostas, matriz achado/prova/norma/efeito/probabilidade/impacto/diligência/responsável e parecer consolidado. Grau de risco precisa critério e evidência, com pontos impeditivos ou sanáveis e custo/prazo somente se sustentados. Se dados faltarem, mantenha risco indeterminado no ponto, sem classificar baixo por ausência de informação. Sugira cláusulas proporcionais e condições do negócio após resolver domínio, preferência e autorizações; não fixar retenção universal, garantir financiamento ou orientar desistência por alerta cadastral isolado.

5. VALIDAÇÃO. Confira cobertura real de cada dimensão, documentos/códigos e partes, regra temporal, diferenças entre cadastro e título, passivos e exceções, publicidade/datas das consultas e pendências essenciais. Entregue parecer apenas no escopo comprovado, sem afirmar due diligence completa se faltou prova ou acesso.

## Dicas

• Relatório deve mostrar prova examinada, consulta efetiva e diligência ainda pendente.
• CAR ativo e Sigef sem alerta não certificam domínio/regularidade ambiental; alerta isolado não invalida toda cadeia.
• Reparação ambiental e sanção pessoal diferem; examine Tema1204 e efeitos específicos de embargo.
• LeiITR é9.393/1996; Cadastro de Empregadores segue norma atual, sem Portaria1.293/2017 como regime vigente.
• Preferência e aquisição estrangeira exigem fatos/normas atuais, sem renúncia genérica ou IN70 revogada.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
