---
name: "agrario-acao-de-demarcacao-e-divisao-de-imovel-rural"
description: "Analisa demarcação de limites e divisão de condomínio rural com títulos, interessados, prova técnica, parcelamento/FMP e alternativas para indivisibilidade, distinguindo as fases e vias próprias. Use quando: Quando limites entre propriedades precisam ser definidos/aviventados ou condôminos pretendem separar quinhões. Verifique domínio/objeto, divisibilidade legal e técnica, partes e prova antes de escolher via ou prometer lotes."
---

# 100015 — Ação de Demarcação e Divisão de Imóvel Rural (Agrário)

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

Analisa demarcação de limites e divisão de condomínio rural com títulos, interessados, prova técnica, parcelamento/FMP e alternativas para indivisibilidade, distinguindo as fases e vias próprias.

## Quando usar

Quando limites entre propriedades precisam ser definidos/aviventados ou condôminos pretendem separar quinhões. Verifique domínio/objeto, divisibilidade legal e técnica, partes e prova antes de escolher via ou prometer lotes.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: partes/poderes e títulos, origem da comunhão e quotas; matrículas/transcrições e área/localização; limites certos/incertos e confinantes atingidos, divergência e prova; levantamento/planta/memorial, ocupantes, benfeitorias/culturas/águas/acesso; índices municipais/FMP e restrições, zoneamento; divisão pretendida, acordos, herança/processos e interessados/capacidade; urgência.

1. OBJETO E VIA. CPC569 distingue demarcação pelo proprietário frente ao confinante e divisão pelo condômino frente aos consortes. Na cumulação, art.570 põe demarcação antes da divisão. CC1297–1298 e1320–1322 têm regimes distintos: divisão pode sofrer pacto de indivisão, indivisibilidade legal/material, adjudicação ou alienação, não direito absoluto a qualquer lote físico. Herança e partilha têm procedimento/títulos próprios, sem usar divisão para criar domínio antes de resolver sucessão. Escritura de demarcação/divisãoCPC571 e inventário/partilha extrajudicial não são a mesma via. Menor/incapaz exige regra própria e garantias; não transferir automaticamente permissões atuais do inventário/CNJ para qualquer demarcação consensual. Via judicial não exige tentativa cartorária universal.

2. DIVISIBILIDADE. Art.65/Estatuto e Lei5.868,art.8º, relacionam módulo calculado e FMP, com regra e exceções; módulo fiscal não é tamanho mínimo universal de todo quinhão. Consulte índices atuais do município e situação efetiva, agricultor familiar/exceções, destinação, urbano/rural e registros, sem autorizar fracionamento irregular ou declarar vedação só por ficar abaixo de um MF. Avalie acessos/servidões, água, valor/qualidade, benfeitorias e restrições ambientais/APP/RL e sua compatibilização, sem reduzir ReservaLegal a antigo art.16§6º ou presumir simples divisão aritmética em áreas iguais. Identifique precisamente o imóvel/área litigiosa e a correlação com títulos e matrículas, com planta/memorial e profissional legalmente habilitado, responsabilidade técnica e georreferenciamento pertinentes. LRP176/225 e regras técnicas do Incra têm âmbito próprio. Decreto12.689/2025 fixou21/10/2029 no art.10/Decreto4.449 para as hipóteses previstas; não copiar cronograma antigo por hectares, nem confundir postergação registral com dispensa de identificação exigida no processo judicial. Certificação não reconhece domínio ou garante exatidão material de divisas; eventual sobreposição exige comparação de fonte/data/datum, títulos, limites e laudo, sem prevalência automática do primeiro polígono ou da descrição digital sobre qualquer prova.

3. INSTRUÇÃO E FASES. CPC574–587 exigem títulos/identificação/limites e confinantes da linha, citação/edital e resposta, prova/traçado, sentença, operações/planta/memorial, manifestação/retificações e homologação nos respectivos marcos. Não atribuir ao art.574 exigência textual genérica de planta como substituta do título ou confundir sentença de traçado com auto homologado. Art.573 permite ao juiz dispensar perícia em imóvel georreferenciado com averbação, sem dispensa automática por certificado isolado. Divisão588–598 tem títulos/consortes/benfeitorias, medição, pedidos de quinhão, impugnações, plano/cálculo, servidões/compensações, demarcação e auto/sentença próprios. Leia o rito antes de citar artigo/prazo, sem reproduzir sequência incorreta.

4. PARTES, CUSTOS E PEÇA. Partes e competência dependem do objeto, direitos atingidos, localização e interesse público/federal efetivo, com CPC47 e demais regras pertinentes, sem juízo estadual universal ou inclusão automática de órgão federal para deslocar competência. Notificação extrajudicial, intimação e citação têm efeitos distintos. Cartório/oficial não é réu necessário só porque o pedido afeta matrícula; identifique titulares/interessados necessários ao contraditório e eventual responsabilidade específica. Tutela exige probabilidade, perigo, adequação e regime/reversibilidade; publicidade/registro da citação ou averbação não são indisponibilidade nem impedem toda alienação. Bloqueio e cancelamento pedem fundamento, medida precisa, contraditório e requisitos próprios. Não afirmar ato registral já praticado ou prazo final com base em modelo. Consortes e confinantes variam conforme etapa e pedido, com CPC572/575/594 e direitos de terceiros; divisão não consolida invasão de divisa alheia. CC1297 prevê despesas proporcionais para demarcação e presunção/regras próprias dos tapumes; CC1298 trata de limites confusos e não rateio universal metade/metade. Custas, perícia, causalidade/sucumbência e despesas privadas têm fundamentos próprios. Se apto, redija juízo/partes, objeto e título/comunhão, limites/área e fatos/prova, pretensão e ordem das fases, viabilidade do parcelamento e técnica, pedidos de citação/prova/definição ou divisão sustentados, quinhões/compensações/servidões quando instruídos, providência registral adequada e valor da causa. Não garantir que inventário extrajudicial será sempre mais rápido/barato nem produzir lotes sem requisitos.

5. VALIDAÇÃO. Confira domínio/comunhão e quotas, via/etapas, interessados/capacidade e contraditório, limites e prova técnica, MF versus FMP e exceções atuais, divisibilidade/acesso/ambiente, valores/compensações, custos e registro. Sem elemento essencial, diligências ou alternativa fundamentada, não homologação ou divisão prontas.

## Dicas

• Demarcar limites e dividir condomínio são pretensões distintas; cumulação tem ordem legal.
• FMP, módulo rural calculado e módulo fiscal não são equivalentes; não vedar todo lote inferior a umMF.
• CPC573 permite dispensa judicial de perícia na hipótese, não automática por certificado.
• Traçado/sentença, operações e homologação têm fases próprias; prova e contraditório precisam alcance correto.
• Indivisibilidade, herança e capacidade podem exigir via/solução próprias; não prometer escritura ou quinhões físicos por modelo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
