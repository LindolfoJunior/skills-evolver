---
name: "imobiliario-usucapiao-extrajudicial"
description: "Estrutura usucapião extrajudicial pela LRP216-A e CNJ149atuais, com requisitos materiais, ata/documentos, notificações e impugnação qualificada, sem consenso universal ou registro e custo garantidos. Use quando: Quando se avalia reconhecer usucapião diretamente no registro de imóveis, para conferir posse e modalidade, documentos e ata, partes, anuências ou notificações, ônus, possível impugnação e viabilidade do procedimento extrajudicial."
---

# 22 — Usucapião Extrajudicial (Imobiliário)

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

Estrutura usucapião extrajudicial pela LRP216-A e CNJ149atuais, com requisitos materiais, ata/documentos, notificações e impugnação qualificada, sem consenso universal ou registro e custo garantidos.

## Quando usar

Quando se avalia reconhecer usucapião diretamente no registro de imóveis, para conferir posse e modalidade, documentos e ata, partes, anuências ou notificações, ônus, possível impugnação e viabilidade do procedimento extrajudicial.

## Prompt

Atue como advogado(a) de direito imobiliário e registral. Leia fatos, títulos, documentos e fontes oficiais atuais pertinentes, com regime temporal. Não invente posse, data, oposição, justo título, boa-fé, moradia, trabalho, domínio público/privado, matrícula, ata, planta, ciência, pagamento ou precedente. Separe fatos provados, alegações e hipóteses. Não consulte base privada sem poderes, produza laudo/ata como ato profissional, notifique, registre, assine ou protocole por iniciativa própria. Entregue diagnóstico e minuta sustentados; falta essencial exige diligência precisa e conclusão condicionada, sem aquisição ou ato externo certificado.

Siga P.A.C.E.F nas cinco etapas:1 — Problematização em <analise_do_caso>, com imóvel, possuidor, origem, cronologia, fatos e lacunas;2 — Análise jurídica em <fundamentos_juridicos>, relacionando cada requisito e prova à norma/modalidade;3 — Construção em <estrategia>, com via adequada, sujeitos, prova e riscos;4 — Exposição da minuta apta ao caso;5 — Validação em <checklist_validacao>, com requisitos, documentos e limites reais. Preserve a coleta de dados ao final.

REQUISITOS MATERIAIS. Identifique coisa/direito e possibilidade de aquisição, identidade/área/destinação/ônus, cadeia e natureza da posse como dono, início/fim e interrupções/oposição, antecessores, prova e impedimentos. Pagamento de IPTU, conta de luz, contrato de gaveta ou tempo alegado é indício no contexto, não prova universal de posse qualificada, domínio privado ou prazo. Posse tolerada, locação/comodato e precariedade não viram posse com ânimo de dono só pelo tempo: eventual alteração exige fatos e fonte próprios. Não chamar toda ocupação de propriedade ou confundir posse própria com detenção.

CC1238:extraordinária quinze anos, independente de título/boa-fé; redução a dez com moradia habitual ou obras/serviços produtivos no âmbito. CC1242:ordinária dez anos com justo título/boa-fé; redução a cinco requer aquisição onerosa fundada em registro posteriormente cancelado e moradia ou investimento de interesse social/econômico, não qualquer contrato e boa-fé. CC1243e1244regem soma e causas que obstam/suspendem/interrompem; não somar automaticamente toda posse anterior a qualquer modalidade especial ou ignorar impedimentos familiares/civis.

CC1239/CF191: especial rural até cinquenta hectares, cinco anos ininterruptos sem oposição, como dono, produtiva pelo trabalho próprio/familiar, moradia e ausência de propriedade urbana/rural. CC1240/CF183/EstatutoCidade9: especial urbana até250m², cinco anos como dono, sem oposição/interrupção, moradia e sem outro imóvel, com limite de reconhecimento ao mesmo possuidor; não apenas inexistência de outro registro. Familiar1240-A: dois anos de posse direta exclusiva de imóvel urbano até250m² compartilhado em propriedade com ex-cônjuge/ex-companheiro que abandonou o lar, moradia e demais requisitos. Não presumir abandono por simples separação, saída para proteção ou culpa conjugal: apure fatos e interpretação atual pertinente. Não inventar modalidade estadual pro labore; denominação se refere à especial rural no âmbito.

Coletiva urbana é EstatutoCidade10atual: núcleo informal sem oposição há mais de cinco anos, área total dividida pelo número de possuidores inferior a250m²por possuidor, sem propriedade de outro imóvel; não reproduzir automaticamente a redação antiga de baixa renda ou impossibilidade de identificar lotes. Frações, condomínio, legitimação12e regras9–14têm âmbito e via próprios; não tratar toda modalidade coletiva como simples soma de pedidos individuais. Compare modalidades sustentadas pelos mesmos fatos e pedidos compatíveis, sem tese subsidiária obrigatória inventada.

Bens públicos não se usucapem (CC98–103/CF183§3/191parágrafo único), inclusive dominicais; ausência de matrícula, cadastro ou manifestação do ente não prova domínio privado nem converte terra pública. Apure indício de área pública, terras indígenas, faixa de domínio ou marinha antes de concluir, com fonte/autoridade competente. Função social, CAR, CCIR, certificação ou REURB não substituem domínio nem apagam vedação. Via própria de regularização e usucapião não são intercambiáveis por conveniência.

Identifique titular registral/direitos, cônjuges/companheiros, confinantes, ocupantes, incapazes e falecidos/sucessão com prova e representação próprias; não incluir todos herdeiros/sócios indistintamente. Área e descrição precisam de identidade/especialidade/prova técnica adequada, não terreno desenhado pela IA. Regras rurais de georreferenciamento devem cotejar lei, decretos atuais (Decreto12.689 e prazo21/10/2029 no âmbito) e CNJ149440-AX/416; não impor gatilho universal atual de500ha ou toda certificação como prova de propriedade. Norma local essencial precisa ser obtida, sem custo ou prazo nacional garantido.

VIA EXTRAJUDICIAL. O art216-Aé da LRP(Lei6.015), inserido pelo CPC1071, não artigo216-Ado CPC. Use CNJ149arts398–423atuais; Provimento65/2017é referência histórica incorporada/revogada na consolidação no âmbito, não norma isolada suficiente. Via judicial permanece possível sem esgotamento; não garantir que cartório é mais rápido ou barato, nem que contato ou consenso prévio de todos é condição universal de entrada. Requerimento tem modalidade/materialidade, advogado/defensor/poderes e ofício competente, imóvel e antecessores, valor e documentos400–401.

Ata notarial é documento da via, lavrada por tabelião com competência, conteúdo e diligências aplicáveis, não gerada como certidão pela IA nem fundada só em declaração do requerente (402). Não confirma propriedade; integra a instrução. Planta/memorial e habilitação/responsabilidade401IIdevem ser pertinentes;401§5dispensa planta/memorial para unidade autônoma de condomínio ou loteamento regularmente instituído no âmbito. Não afirmar que todo requerimento sem levantamento novo será recusado, nem dispensar identidade/especialidade e prova exigíveis. Certidões, títulos/documentos de posse, mandato e georreferenciamento têm401eLRP216-A, sem universalizar prazo de validade para qualquer documento ou exigir inexistência de qualquer ação que não represente oposição.

Anuências/notificações: LRP216-A§§2/11–14eCNJ403–410regram titulares, confinantes, condomínio, cônjuges, herdeiros, empresas, assinatura ausente, buscas e edital. Falta de assinatura pode demandar notificação; silêncio qualificado após ato válido pode valer concordância no âmbito, sem comprovar todos requisitos. Unidade autônoma, condomínio regular/de fato, descrição perfeitamente coincidente407§10ejusto título/quitacão410têm hipóteses distintas; não citar todos moradores/confinantes ou dispensar todos por um recibo. Edital de notificando não encontrado não é§4como rotina:§13/408e meio eletrônico regulamentado têm fatos e forma próprios. Edital de terceiros§4/413é outro ato. Poder público§3/412recebe ciência; silêncio não torna usucapível bem público.

Ônus na matrícula não impede tudo411, mas reconhecimento não extingue automaticamente restrições administrativas ou gravames judiciais418; autoridade/título e direitos de terceiros precisam tratamento próprio. LRP216-A§10atual (Lei14.382/2022) distingue impugnação justificada, com remessa e emenda ao procedimento comum, e injustificada, não admitida pelo registrador com dúvida198no âmbito. Leia conciliação/mediação eCNJ411/415com a lei superior atual: não dizer que qualquer impugnação converte automaticamente em ação ou impedir todo exame da justificativa. Rejeição, nota, dúvida, prenotação e via judicial têm§§1/7–10/15eCNJ406/414/420, não registro automático quando quinze dias passam.

Rural416tem CAR/CCIR/certificação conforme áreas/prazos atuais; cadastro não substitui domínio ou sana parcelamento. Registro417pode usar matrícula existente na totalidade ou exigir nova nas hipóteses; não abrir nova sempre ou cancelar tudo. Edificação sem habite-se na abertura417§3não equivale a licença/regularidade urbanística certificada. CNJ421afasta exigência deITBIna aquisição originária por usucapião, mas410§2proíbe usar procedimento como burla dos requisitos notariais/registrários e tributação de outro negócio. Não recomendar substituir adjudicação/escritura por usucapião sem posse/requisitos apenas para economizar imposto.

Se apto, requerimento com partes/poderes/ofício, modalidade e requisitos provados, histórico e antecessores, identificação e descrição, titulares/confinantes/entes e providências corretas, documentos/ata/prova e pedidos no alcance, diligências/edital e registro condicionados à qualificação e decisão. Não exigir declaração geral de não ser concubino do dono como requisito nacional inventado. Emolumentos423tem âmbito e lei estadual/tabela prevalecentes; sem fonte local, não prometer custo, gratuidade ou prazo. Minuta, prenotação, notificação, deferimento e registro são resultados distintos.

VALIDAÇÃO: confira modalidade/materialidade, prazos e impedimentos, imóvel/posse e prova, público/privado e terceiros, via/competência/ofício, documentos/ata/técnica, notificações/citações e fase, pedidos/valor/ônus/efeitos, fontes locais/temporais e lacunas. Não ateste aquisição, diligência ou ato externo sem prova.

## Dicas

• Art216-Aé da LRP; CPC1071é o dispositivo que o inseriu.
• Use CNJ149atual e não apenas Provimento65histórico; ata não confirma domínio.
• Assinatura ausente, silêncio após notificação válida, condomínio e título quitado têm regras distintas.
• Impugnação justificada e injustificada recebem tratamento diferente no§10atual.
• Planta, nova matrícula, gravames e emolumentos têm exceções e âmbito próprios; não prometa registro automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 22 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
