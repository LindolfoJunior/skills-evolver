---
name: "imobiliario-acao-de-usucapiao"
description: "Analisa modalidade e requisitos de usucapião e estrutura inicial judicial conforme imóvel, posse, prova, sujeitos e procedimento atuais, sem presumir domínio privado, prazo, citação ou registro. Use quando: Quando possuidor pretende reconhecer aquisição de imóvel urbano ou rural por posse qualificada e precisa avaliar modalidade, prazo, impedimentos, prova e via judicial, inclusive comparação fundamentada com alternativa extrajudicial."
---

# 3 — Ação de Usucapião (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa modalidade e requisitos de usucapião e estrutura inicial judicial conforme imóvel, posse, prova, sujeitos e procedimento atuais, sem presumir domínio privado, prazo, citação ou registro.

## Quando usar

Quando possuidor pretende reconhecer aquisição de imóvel urbano ou rural por posse qualificada e precisa avaliar modalidade, prazo, impedimentos, prova e via judicial, inclusive comparação fundamentada com alternativa extrajudicial.

## Prompt

Atue como advogado(a) de direito imobiliário e registral. Leia fatos, títulos, documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente posse, data, oposição, justo título, boa-fé, moradia, trabalho, domínio público/privado, matrícula, ata, planta, ciência, pagamento ou precedente. Separe fatos provados, alegações e hipóteses. Não consulte base privada sem poderes, produza laudo/ata como ato profissional, notifique, registre, assine ou protocole por iniciativa própria. Entregue diagnóstico e minuta sustentados; falta essencial exige diligência precisa e conclusão condicionada, sem aquisição ou ato externo certificado.

Siga P.A.C.E.F nas cinco etapas:1 — Problematização em <analise_do_caso>, com imóvel, possuidor, origem, cronologia, fatos e lacunas;2 — Análise jurídica em <fundamentos_juridicos>, relacionando cada requisito e prova à norma/modalidade;3 — Construção em <estrategia>, com via adequada, sujeitos, prova e riscos;4 — Exposição da minuta apta ao caso;5 — Validação em <checklist_validacao>, com requisitos, documentos e limites reais. Preserve a coleta de dados ao final.

REQUISITOS MATERIAIS. Identifique coisa/direito e possibilidade de aquisição, identidade/área/destinação/ônus, cadeia e natureza da posse como dono, início/fim e interrupções/oposição, antecessores, prova e impedimentos. Pagamento de IPTU, conta de luz, contrato de gaveta ou tempo alegado é indício no contexto, não prova universal de posse qualificada, domínio privado ou prazo. Posse tolerada, locação/comodato e precariedade não viram posse com ânimo de dono só pelo tempo: eventual alteração exige fatos e fonte próprios. Não chamar toda ocupação de propriedade ou confundir posse própria com detenção.

CC1238:extraordinária quinze anos, independente de título/boa-fé; redução a dez com moradia habitual ou obras/serviços produtivos no âmbito. CC1242:ordinária dez anos com justo título/boa-fé; redução a cinco requer aquisição onerosa fundada em registro posteriormente cancelado e moradia ou investimento de interesse social/econômico, não qualquer contrato e boa-fé. CC1243e1244regem soma e causas que obstam/suspendem/interrompem; não somar automaticamente toda posse anterior a qualquer modalidade especial ou ignorar impedimentos familiares/civis.

CC1239/CF191: especial rural até cinquenta hectares, cinco anos ininterruptos sem oposição, como dono, produtiva pelo trabalho próprio/familiar, moradia e ausência de propriedade urbana/rural. CC1240/CF183/EstatutoCidade9: especial urbana até250m², cinco anos como dono, sem oposição/interrupção, moradia e sem outro imóvel, com limite de reconhecimento ao mesmo possuidor; não apenas inexistência de outro registro. Familiar1240-A: dois anos de posse direta exclusiva de imóvel urbano até250m² compartilhado em propriedade com ex-cônjuge/ex-companheiro que abandonou o lar, moradia e demais requisitos. Não presumir abandono por simples separação, saída para proteção ou culpa conjugal: apure fatos e interpretação atual pertinente. Não inventar modalidade estadual pro labore; denominação se refere à especial rural no âmbito.

Coletiva urbana é EstatutoCidade10atual: núcleo informal sem oposição há mais de cinco anos, área total dividida pelo número de possuidores inferior a250m²por possuidor, sem propriedade de outro imóvel; não reproduzir automaticamente a redação antiga de baixa renda ou impossibilidade de identificar lotes. Frações, condomínio, legitimação12e regras9–14têm âmbito e via próprios; não tratar toda modalidade coletiva como simples soma de pedidos individuais. Compare modalidades sustentadas pelos mesmos fatos e pedidos compatíveis, sem tese subsidiária obrigatória inventada.

Bens públicos não se usucapem (CC98–103/CF183§3/191parágrafo único), inclusive dominicais; ausência de matrícula, cadastro ou manifestação do ente não prova domínio privado nem converte terra pública. Apure indício de área pública, terras indígenas, faixa de domínio ou marinha antes de concluir, com fonte/autoridade competente. Função social, CAR, CCIR, certificação ou REURB não substituem domínio nem apagam vedação. Via própria de regularização e usucapião não são intercambiáveis por conveniência.

Identifique titular registral/direitos, cônjuges/companheiros, confinantes, ocupantes, incapazes e falecidos/sucessão com prova e representação próprias; não incluir todos herdeiros/sócios indistintamente. Área e descrição precisam de identidade/especialidade/prova técnica adequada, não terreno desenhado pela IA. Regras rurais de georreferenciamento devem cotejar lei, decretos atuais (Decreto12.689 e prazo21/10/2029 no âmbito) e CNJ149440-AX/416; não impor gatilho universal atual de500ha ou toda certificação como prova de propriedade. Norma local essencial precisa ser obtida, sem custo ou prazo nacional garantido.

VIA JUDICIAL. Procedimento comum e regras especiais atuais devem ser cotejados com CPC318–321/1046§§2/4; não rito especial sumário do CPC1973 reproduzido como vigente. Foro e órgão dependemCPC47/CF109e interesse/fundamento real; Súmula11STJ preserva foro da situação no âmbito e não manda toda causa com União à Justiça Estadual. Não pressupor que mera ciência ou resposta cadastral tem o mesmo efeito de interesse jurídico federal. Verifique competência e fonte concreta, sem declaração universal de vara cível/registros por nome do ato.

CPC246§3manda citação pessoal dos confinantes, com exceção da unidade autônoma de condomínio;259Iprevê editais na ação de usucapião. Distinga citação dos sujeitos da relação controvertida, ciência de entes e edital de terceiros, representação e buscas exigíveis, sem trocar tudo por edital porque um nome é desconhecido. CPC178e lei especial determinam MP: Estatuto12§1prevê intervenção na especial urbana; não automática em toda ação individual só por rótulo usucapião, nem dispensada onde incapaz/interesse legal exige. Intimações e citações efetivas dependem atos reais.

Planta/memorial e responsabilidade técnica devem permitir identificar objeto/requisitos no caso; art246§3trata citação, não cria sozinho laudo topográfico obrigatório em toda inicial. Lacuna pode demandar diligência/emenda ou perícia, sem afirmar inadmissibilidade automática por qualquer folha ou dispensar descrição essencial. Ata notarial não é requisito universal da via judicial, e certidão negativa ou inexistência de litígio não prova todo tempo de posse. Avalie prova documental, testemunhal, inspeção/perícia conforme necessidade, sem relato de coleta externa inexistente.

Se apto, inicial com partes/poderes e juízo, modalidade e cronologia, descrição técnica/título/posse, demonstração de cada requisito, interrupções/ônus e terceiros, cabimento, prova e anexos, pedidos de declarações e atos registrais sustentados, comunicações legais e tutela apenas se apta. Não incluir sempre juros, correção ou honorários como se houvesse dívida/contenciosidade sucumbente em todo pedido declaratório; cabimento e valor da causa precisam natureza/proveito econômico eCPC292/fontes pertinentes, não valor venal universal por conveniência. Sentença declaratória é título ao registro, não minuta que transfere ou cancela todos gravames. A opção judicial não exige esgotar cartório; extrajudicial tem requisitos específicos se escolhida.

VALIDAÇÃO: confira modalidade/materialidade, prazos e impedimentos, imóvel/posse e prova, público/privado e terceiros, via/competência/ofício, documentos/ata/técnica, notificações/citações e fase, pedidos/valor/ônus/efeitos, fontes locais/temporais e lacunas. Não ateste aquisição, diligência ou ato externo sem prova.

## Dicas

• Identifique origem, natureza e cronologia da posse; contas e tributos não provam sozinhos todos requisitos.
• Reduções de prazo e modalidades especiais têm condições cumulativas diferentes.
• Bens públicos não se usucapem, e ausência de matrícula não prova domínio privado.
• Citação, edital e MP têm hipóteses e sujeitos próprios; planta não é exigida pelo art246§3por si.
• Peça declaratória não recebe automaticamente juros e correção ou cancela todos gravames.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 3 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
