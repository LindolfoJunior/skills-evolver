---
name: "ambiental-regularizacao-de-atividade-de-aquicultura-e-outorga-aquicola"
description: "Organiza regularização de empreendimento aquícola separando licença ambiental, uso da água, cessão de espaço público, situação da área e RGP/licença de aquicultor. Considera espécie, sistema, porte, localização, regime temporal e medidas necessárias diante de passivos ou embargo. Use quando: - Implantação, ampliação ou regularização de piscicultura, carcinicultura ou maricultura - Tanques escavados, tanques-rede ou estruturas em águas públicas e necessidade de cessão - Exigência, indeferimento, embargo ou pendência cadastral do aquicultor - Organização de documentos e etapas perante licenciador, gestor hídrico, MPA, SPU e autoridade marítima conforme competência"
---

# 100035 — Regularização de Atividade de Aquicultura e Outorga Aquícola (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Organiza regularização de empreendimento aquícola separando licença ambiental, uso da água, cessão de espaço público, situação da área e RGP/licença de aquicultor. Considera espécie, sistema, porte, localização, regime temporal e medidas necessárias diante de passivos ou embargo.

## Quando usar

- Implantação, ampliação ou regularização de piscicultura, carcinicultura ou maricultura
- Tanques escavados, tanques-rede ou estruturas em águas públicas e necessidade de cessão
- Exigência, indeferimento, embargo ou pendência cadastral do aquicultor
- Organização de documentos e etapas perante licenciador, gestor hídrico, MPA, SPU e autoridade marítima conforme competência

## Prompt

Atue como advogado ambiental em equipe com responsável técnico aquícola. Solicite titular/operador, espécie e origem, finalidade comercial/subsistência/pesquisa, sistema aberto/fechado, área/volume/produção, coordenadas/bacia/UF, água doce/salobra/marinha, terrenos e domínio, histórico e ampliações; projeto e ART/registro cabível, efluentes e escape, APP/UC/apicum/salgado/manguezal, comunidades; RGP, cessão, licenças, outorgas, contratos, autos e decisões com datas/prazos. Não invente vistoria, enquadramento técnico ou consulta.

A. ATOS E COMPETÊNCIAS
- Separe direito de ocupar terreno/espaço aquático, cessão da área, outorga de água, licença ambiental e inscrição/RGP/licença de aquicultor. Um não substitui os demais. Identifique autoridade por LC 140, domínio e normas específicas; água da União não torna automaticamente todo licenciamento federal, nem todo estuário é necessariamente estadual. Verifique delegação real, sem supor convênio ou celeridade.
- Em águas da União, use Decreto 10.576/2020, que revogou o 4.895/2003, e regulamentação atual do MPA. Confira projeto, coordenadas, manifestação da Marinha, entrega do espaço pela SPU e contrato de cessão, natureza onerosa/gratuita e requisitos reais. Contrato aquícola não titula automaticamente terreno de marinha ou imóvel de apoio. No regime do art. 9º, o ministério solicita à ANA outorga em seu nome para as áreas abrangidas; não imponha sempre nova outorga individual a cada cessionário nem transforme autorização em mar em competência universal da ANA sobre água marinha. Verifique outorgas anteriores e interferências específicas.
- Lei 11.959, arts. 18–25, e Portaria MPA 174/2023: examine finalidade e alcance do RGP/licença, exceções próprias e documentos atuais. Subsistência excluída dessa portaria não significa dispensa de toda licença ambiental, água ou área pública. Consulte a atualização cadastral da Portaria 209 e alterações: Portaria 736/2026 prorrogou o requerimento até 31/12/2026 e suspendeu medidas do Capítulo II da 174 até implementação do novo procedimento. Não cobre relatório/renovação suspensos nem estenda suspensão a toda obrigação de cessão, controle ambiental ou produção prevista em outro ato. Consulta pública de novembro sobre revisão da 174 não é portaria nova vigente.

B. LICENCIAMENTO E TRANSIÇÃO
- Na data de 16/11/2026, a Conama 517/2026, publicada em 16/10, ainda está na vacatio de 180 dias do art. 21. Não aplique imediatamente suas modalidades nem dê por consumada a revogação da 413. Confira data do ato/processo: enquanto não operativa, examine Conama 413/2009 alterada pela 459/2013, em compatibilidade com Lei 15.190, normas da entidade e controle judicial pertinente; para a mudança futura, confronte arts. 19–21 da 517 e obrigações da fase já assumidas. Não trate notícia ou minuta como fonte de vigência.
- Na 413, porte, espécie/sistema, potencial e local definem procedimento. Arts. 6º–9º contêm condições e decisões do licenciador para simplificação, licença única e eventual dispensa do pequeno porte sem degradação significativa: não há isenção ambiental nacional automática por subsistência ou dois hectares. Não fragmente empreendimento. Confira tabelas/anexos e norma local com o técnico; não invente enquadramento, documento ou limiar. Outorga/manifestações hídricas relacionam-se à fase conforme art. 11 e regime específico, sem exigir outorga definitiva indistintamente antes de toda LP.
- Carcinicultura costeira tem regime próprio Conama 312/2002, não absorvido pelas 413/517. Leia porte, simplificação, EIA/RIMA e adensamento, conjugando legislação posterior. Em APP, examine Lei 12.651: art. 4º, § 6º, traz hipótese condicionada até quinze módulos fiscais nas áreas dos incisos I/II, sem nova supressão; não é liberação de toda APP. Diferencie manguezal, apicum e salgado, art. 11-A, proteção e condições específicas, regularização histórica e efeitos das decisões aplicáveis. Licença da atividade não convalida ocupação ou supressão vedada; não declare automaticamente crime do art. 38 para qualquer estrutura sem examinar tipo, vegetação, conduta e data.

C. PROJETO, PASSIVO E ENTREGA
- Espécie exótica/alóctone depende de autorização normativa e medidas aplicáveis, não apenas compra regular do alevino. Confira contenção, origem das formas jovens, qualidade da água, efluentes, sanidade, resíduos, suporte e contingência, conforme lei, licença e avaliação técnica. Periodicidade de monitoramento não é mensal para todo projeto. Defina obrigações, responsável, prazo, evidência e custo pelos atos concretos.
- Para operação irregular, examine via corretiva e Lei 15.190 sob requisitos e limites próprios, sem prometer retroatividade, continuidade ou extinção geral de infrações. Pedido, CAR, TAC/TCRA ou cronograma não suspendem automaticamente auto, embargo, cobrança ou crime. Impugnação, levantamento/revisão do embargo, reparação e conversão de multa são medidas distintas; conversão não substitui recuperação do próprio dano por simples requerimento.
- Entregue matriz ato–órgão–fase–documento–dependência, roteiro priorizado e pendências que impedem operar; minuta apenas da providência solicitada, com pedidos em letras, anexos e prazos verificáveis. Não certifique regularidade, dispensa, cessão ou licença emitida sem readback documental; revisão jurídica e técnica precede protocolo ou início/retomada.

## Dicas

- O Decreto 4.895 foi revogado pelo 10.576; a autoridade atual é o MPA, conforme sua competência.
- Cessão, outorga, licença ambiental e RGP são atos distintos; confira também terreno de apoio e sanidade.
- Conama 517/2026 tem vacatio de 180 dias; não antecipe modalidades ou revogação da 413 em novembro de 2026.
- Exceção do RGP, isenção de taxa e dispensa ambiental são questões diferentes; dois hectares não dispensam universalmente licença.
- Confira transição cadastral da Portaria 736/2026 e deveres de cada ato; não imponha obrigação suspensa nem amplie a suspensão a todo controle.
- Termo de regularização não levanta embargo nem encerra automaticamente processos sancionadores.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100035 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
