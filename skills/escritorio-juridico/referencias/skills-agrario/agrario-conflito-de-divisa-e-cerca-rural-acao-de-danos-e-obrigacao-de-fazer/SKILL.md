---
name: "agrario-conflito-de-divisa-e-cerca-rural-acao-de-danos-e-obrigacao-de-fazer"
description: "Analisa conflito rural de cerca/divisa e danos com limite, posse, responsabilidade e prova técnica, escolhendo demarcação, proteção possessória ou obrigação/reparação conforme o objeto. Use quando: Quando há alegação de cerca deslocada/destruída, uso de faixa ou ingresso de animais. Verifique se o limite é conhecido e a conduta/dano comprovados antes de pedir reconstrução ou indenização."
---

# 100022 — Conflito de Divisa e Cerca Rural — Ação de Danos e Obrigação de Fazer (Agrário)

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

Analisa conflito rural de cerca/divisa e danos com limite, posse, responsabilidade e prova técnica, escolhendo demarcação, proteção possessória ou obrigação/reparação conforme o objeto.

## Quando usar

Quando há alegação de cerca deslocada/destruída, uso de faixa ou ingresso de animais. Verifique se o limite é conhecido e a conduta/dano comprovados antes de pedir reconstrução ou indenização.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: partes/poderes e imóveis/títulos; linha de divisa/histórico e planta/memorial, cerca e responsabilidade/uso; conduta/autor/data, área e prova; animais/detentor se pertinente; dano e conta, produção/custos/fontes, medidas de mitigação; restrição ambiental/águas/acesso; notificações/processos e urgência.

1. OBJETO. Distingua linha incerta ou conflito de títulos, ofensa à posse em limite conhecido e mera obrigação de construir/conservar cerca. CPC569–598/CC1297–1298 podem exigir demarcação; obrigação de fazer não deve fixar divisa controversa sem prova/contraditório. Demarcação e reparação podem ter cumulação/regime próprios, sem regra de que uma exclui toda outra pretensão. Identifique precisamente o imóvel/área litigiosa e a correlação com títulos e matrículas, com planta/memorial e profissional legalmente habilitado, responsabilidade técnica e georreferenciamento pertinentes. LRP176/225 e regras técnicas do Incra têm âmbito próprio. Decreto12.689/2025 fixou21/10/2029 no art.10/Decreto4.449 para as hipóteses previstas; não copiar cronograma antigo por hectares, nem confundir postergação registral com dispensa de identificação exigida no processo judicial. Certificação não reconhece domínio ou garante exatidão material de divisas; eventual sobreposição exige comparação de fonte/data/datum, títulos, limites e laudo, sem prevalência automática do primeiro polígono ou da descrição digital sobre qualquer prova.

2. CERCA E RESPONSABILIDADE. CC1297 distingue demarcação/despesas proporcionais, presunção dos tapumes e construção/conservação em partes iguais segundo contexto, bem como tapume especial e quem provocou necessidade. Art.1298 versa limites confusos e critérios subsidiários, não solidariedade universal metade/metade. Dano culposo/deslocamento comprovados e reparação têm fundamento próprio; não condenar automaticamente o vizinho a todo levantamento ou cerca nova pelo relato. CC936 prevê responsabilidade de dono/detentor do animal e excludentes legais, sem dispensar dano/nexo e identificação. Responsabilidade por dano exige conduta/fato, regime, dano e nexo com prova; CC186/187/927 e, quando pertinente,936 têm pressupostos/excludentes próprios. Não presumir solidariedade de líderes, associados ou vizinhos por rótulo. Danos emergentes, frutos, lucro líquido cessante, custo de reparo e valor da área não são rubricas cumuláveis automaticamente. Demonstre base/período, quantidade, preço, custos evitados, mitigação, pagamentos/compensações e fonte; lucro bruto estimado não equivale a perda comprovada. Juros/correção dependem natureza, mora e tempo, inclusive Lei14.905/2024 e jurisprudência aplicável, sem índice único universal. Valor da causa deve refletir pretensão/benefício e cumulação no regime, não sempre o valor integral da fazenda.

3. MEDIDA E AMBIENTE. Partes e competência dependem do objeto, direitos atingidos, localização e interesse público/federal efetivo, com CPC47 e demais regras pertinentes, sem juízo estadual universal ou inclusão automática de órgão federal para deslocar competência. Notificação extrajudicial, intimação e citação têm efeitos distintos. Cartório/oficial não é réu necessário só porque o pedido afeta matrícula; identifique titulares/interessados necessários ao contraditório e eventual responsabilidade específica. Tutela exige probabilidade, perigo, adequação e regime/reversibilidade; publicidade/registro da citação ou averbação não são indisponibilidade nem impedem toda alienação. Bloqueio e cancelamento pedem fundamento, medida precisa, contraditório e requisitos próprios. Não afirmar ato registral já praticado ou prazo final com base em modelo. Obrigação/reconstrução precisa linha definida, projeto necessário e destinatário, prazo/viabilidade e multa compatível537. APP/curso d'água/faixa pública e acessos exigem regime/atos pertinentes; divisa próxima a água não prova ilicitude ambiental de toda cerca ou autoriza cortar vegetação/intervir sem requisito. Não pedir valor de toda área como dano se domínio/posse e prejuízo não demonstrados, nem tratar SIGEF como prova sempre superior a títulos/marcos.

4. PEÇA. Faça quadro limite/título/prova, conduta/nexo/dano/conta, via/efeito e questões técnicas. Se apto, redija juízo/partes, objeto/linha e fatos, fundamento da via e responsabilidade, tutela sustentada e obrigação precisa, indenização demonstrada sem duplicidade, prova/perícia e critérios de custeio, valor da causa e pedidos. Não impor custeio de 'georreferenciamento oficial' ao réu sem necessidade/responsabilidade/base.

5. VALIDAÇÃO. Confira identidade/limite e direitos, via/competência, marcos e prova técnica, presunções/excludentes, dano/conta, ambiente/acesso e tutela/multa. Falta de prova essencial exige diligência/perícia, sem divisa ou indenização certificadas.

## Dicas

• Primeiro delimite controvérsia: linha incerta, ofensa possessória ou obrigação/dano têm regimes distintos.
• CC1297/1298 não criam solidariedade universal por qualquer cerca; causa e tipo de despesa importam.
• SIGEF/levantamento não substituem título e prova material da divisa.
• Dono/detentor de animal, nexo,dano e excludentes936 precisam de exame.
• APP/água não torna toda cerca ilícita; intervenção e obrigação exigem regime/prova.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100022 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
