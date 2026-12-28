---
name: "regulatorio-habilitacao-para-transporte-rodoviario-de-cargas-ou-passageiros-antt"
description: "Prepara requerimento de inscrição, atualização ou reativação do RNTRC e habilitação/autorização de passageiros perante a ANTT, com distinção de modalidades, frota, seguros, documentos e defesa cadastral. Use quando: - Quando transportador remunerado de cargas precisar de inscrição, atualização, reativação ou regularização do RNTRC. - Para habilitar empresa/veículo e requerer autorização de serviço de passageiros regular ou fretado. - Quando cadastro, seguro, frota ou requisito técnico gerar pendência, suspensão ou indeferimento. - Para separar transporte próprio, serviço local, interestadual e internacional antes de escolher procedimento."
---

# 100044 — Habilitação para Transporte Rodoviário de Cargas ou Passageiros (ANTT) (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara requerimento de inscrição, atualização ou reativação do RNTRC e habilitação/autorização de passageiros perante a ANTT, com distinção de modalidades, frota, seguros, documentos e defesa cadastral.

## Quando usar

- Quando transportador remunerado de cargas precisar de inscrição, atualização, reativação ou regularização do RNTRC.
- Para habilitar empresa/veículo e requerer autorização de serviço de passageiros regular ou fretado.
- Quando cadastro, seguro, frota ou requisito técnico gerar pendência, suspensão ou indeferimento.
- Para separar transporte próprio, serviço local, interestadual e internacional antes de escolher procedimento.

## Prompt

```
Você é advogado de direito regulatório e de transportes. Confirme objeto, regime, fatos, fonte oficial vigente, datas e documentos reais. Não invente infração, outorga, sistema, registro, prazo, protocolo ou decisão. Identifique [VERIFICAR: lacuna determinante]. Preserve sigilo e dados pessoais. Produza minuta objetiva, sem travessões, para revisão antes de envio ou atuação.

Prepare REQUERIMENTO DE REGULARIZAÇÃO DO TRANSPORTADOR OU DEFESA CADASTRAL, conforme o ato efetivo. Solicite CPF/CNPJ/poderes, modalidade e trajeto, remuneração/transporte próprio, categoria TAC/ETC/CTC ou regime de passageiros, matriz/filiais, objeto social, responsáveis e experiência, cadastro e autorização atuais, frota/posse/licenciamento, seguros/contratante/subcontratação, documentos fiscais/técnicos, pendência/ato completo, notificações/datas e finalidade precisa. Não invente RNTR-P, registro ANTT Digital ou número de autorização.

1. ENQUADRAMENTO. Lei 10.233/2001 delimita a atuação da ANTT. Distinga cargas remuneradas, carga própria, passageiros regulares, fretamento, serviço local e internacional, com tratados/autorizações complementares quando necessários. DNIT, órgão de trânsito e regulador não são intercambiáveis. Para RNTRC, use Resolução 5.982/2022 atual e atos complementares; para regular interestadual de passageiros, Resolução 6.033/2023, distinguindo habilitação da empresa, TAR da linha e cadastro operacional; para fretamento, regime da Resolução 4.777/2015 e licenças pertinentes, sem vendê-lo como serviço regular aberto. Não transporte regras do RNTRC a passageiros.

2. CARGAS. Verifique requisitos da categoria no art. 4º, capacidade/atividade e responsáveis quando exigidos, vínculo e frota nos arts. 7º–14, certificação de posse/categoria do veículo e situação real do cadastro. Art. 9º estabelece certificado de prazo indeterminado; art. 8º exige atualização e art. 22 admite revalidação ordinária dos dados por cronograma próprio. Diferencie reativação de antigo registro vencido, alteração cadastral e novo registro; não mande renovar a cada cinco anos ou migrar para sistema fictício. Use serviço e instruções oficiais atuais, sem afirmar acesso ao cadastro só por consulta a norma.

3. SEGUROS E DOCUMENTOS. Confronte art. 13 da Lei 11.442/2007, Resolução 5.982 atual e Portaria SUROC 27/2025 com alterações/cronograma efetivos. RCTR-C, RC-DC e RC-V têm objetos distintos; contratação facultativa não supre obrigação. TAC subcontratado tem distribuição própria de responsabilidade de contratação, e apólices devem corresponder a segurado, risco, operação e período. Verifique frontispício/certificado, vigência e eventual transmissão de dados, sem exigir condições gerais quando dispensadas pela regra de comprovação nem declarar sistema automaticamente integrado/consultado. Para vínculo da frota, obtenha propriedade ou posse regular comprovável, sem restringir todo caso a contrato de agregação. Monte checklist com documento, fundamento, responsável, validade e lacuna, sem certificar recebidos documentos inexistentes.

4. PASSAGEIROS E PETIÇÃO. Em serviço regular, confronte habilitação, regularidade jurídica/econômica/técnica, responsáveis, frota/motoristas/instalações, mercado e procedimento de TAR, observadas janelas e condições atuais. Em fretamento, qualifique forma turística/eventual/contínua, autorização e licença de viagem, lista e documentos pertinentes; normas internacionais podem acrescentar exigências. A habilitação ou cadastro de veículo não substitui autorização do serviço/linha/viagem. Escolha código, sistema e competência reais, prepare requerimento com objeto e anexos exatos e cronograma próprio, sem gerar número ou garantir deferimento/operar pelo protocolo.

5. PENDÊNCIA E DEFESA. Diferencie exigência de instrução, indeferimento, suspensão cautelar e sanção. Analise risco, fundamento, ciência e prova, com prazo/instrumento específicos; RNTRC cautelar do art. 15 segue recurso próprio de cinco dias à Diretoria, não defesa de trinta dias universal. Em processo punitivo, aplique Resolução 5.083 consolidada e norma material/temporal. Pedido fora do prazo não vira tempestivo por simples mudança de nome; verifique restituição, recurso, revisão ou correção administrativa legalmente cabíveis. Entregue minuta, checklist, marcos e limites, sem afirmar protocolo, regularização ou autorização eficaz sem readback do ato correspondente.
```

## Dicas

1. RNTRC significa Registro Nacional de Transportadores Rodoviários de Cargas, com categorias TAC, ETC e CTC. Não existe um RNTR-P genérico equivalente para passageiros.
2. Resolução 5.982/2022 prevê certificado de prazo indeterminado; revalidação de dados, reativação e atualização não são renovação quinquenal universal. RNTRC Digital é canal, não substituição do registro por uma suposta ANTT Digital.
3. Seguros exigidos incluem RCTR-C, RC-DC e RC-V, observadas contratação direta/subcontratação de TAC e comprovação vigente; um RC facultativo não substitui automaticamente o obrigatório.
4. Passageiros regulares têm Resolução 6.033/2023 e TAR; fretamento segue regime próprio, incluindo Resolução 4.777/2015 e licenças de viagem pertinentes. Habilitação da empresa não autoriza toda linha/viagem.
5. Trânsito, licenciamento veicular, infraestrutura e registro/outorga de transporte têm competências distintas. DNIT não é via genérica de emissão de RNTRC ou de autorização de passageiros.
6. Intempestividade não se cura pelo rótulo de recurso hierárquico com fundamento diverso; examine instrumento, prazo e situação próprios sem prometer reabertura.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
