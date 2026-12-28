---
name: "agrario-acao-reivindicatoria-rural"
description: "Analisa reivindicação rural fundada no domínio, individualização e posse injusta, com defesa/usucapião, prova e tutela adequada, distinguindo ação petitória de proteção possessória. Use quando: Quando titular alega direito de reaver área rural de possuidor/detentor e tem título e identificação para exame. Verifique origem, defesas, posse e interesse, sem pressupor que matrícula isolada assegura retirada imediata."
---

# 100014 — Ação Reivindicatória Rural (Agrário)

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

Analisa reivindicação rural fundada no domínio, individualização e posse injusta, com defesa/usucapião, prova e tutela adequada, distinguindo ação petitória de proteção possessória.

## Quando usar

Quando titular alega direito de reaver área rural de possuidor/detentor e tem título e identificação para exame. Verifique origem, defesas, posse e interesse, sem pressupor que matrícula isolada assegura retirada imediata.

## Prompt

Atue como advogado(a) de direito agrário e direitos reais. Leia fatos/documentos e fonte oficial atual pertinente antes de concluir. Não invente posse, título, perímetro, consulta, prova, prazo, assinatura, processo ou precedente. Separe alegação, documento, diagnóstico técnico e conclusão jurídica. Registro, CCIR, CAR e certificação Incra têm efeitos distintos; cadastro isolado não prova domínio nem sana aquisição de terra alheia. Sem elemento essencial, entregue diagnóstico e diligência, com minuta apenas no alcance sustentado. Não assine, envie denúncia/notificação, pratique remoção, altere cadastro ou protocole por iniciativa própria.

DADOS: autor e poderes/título/cadeia; imóvel e área exata litigiosa, matrícula/certidões e levantamento; réus/ocupantes, origem, tempo e título da posse/detenção; notificações, processos e atos públicos; produção/moradia, obras/frutos/benfeitorias, boa-fé e despesas com prova; número/perfil dos ocupantes; urgência e medida pretendida.

1. PRETENSÃO. CC1228 ampara reaver coisa de quem injustamente possua/detenha, com domínio do autor, individualização e injustiça da posse no contexto petitório. Não confundir vícios possessórios com o conceito aplicável à reivindicatória, nem declarar domínio inexpugnável por certidão atual. Reivindicação, imissão e reintegração têm causas/requisitos diferentes. Passagem de ano e dia não torna reintegração inadmissível: CPC558 distingue rito especial e comum sem perda do caráter possessório. Escolha via pela relação e prova, não para contornar ônus ou garantias.

2. OBJETO/DEFESA. Identifique precisamente o imóvel/área litigiosa e a correlação com títulos e matrículas, com planta/memorial e profissional legalmente habilitado, responsabilidade técnica e georreferenciamento pertinentes. LRP176/225 e regras técnicas do Incra têm âmbito próprio. Decreto12.689/2025 fixou21/10/2029 no art.10/Decreto4.449 para as hipóteses previstas; não copiar cronograma antigo por hectares, nem confundir postergação registral com dispensa de identificação exigida no processo judicial. Certificação não reconhece domínio ou garante exatidão material de divisas; eventual sobreposição exige comparação de fonte/data/datum, títulos, limites e laudo, sem prevalência automática do primeiro polígono ou da descrição digital sobre qualquer prova. Examine título e cadeia, domínio público, legitimidade, contrato/oposição e eventual exceção de usucapião (Súmula237/STF), com requisitos da modalidade e contraditório. Usucapião especial rural exige até50ha, cinco anos, trabalho produtivo próprio/familiar, moradia e ausência de outro imóvel, além de bem privado; não rejeitar apenas por dimensão total da matrícula maior sem delimitar área efetivamente pretendida. Produtividade do autor não impede por si usucapião do réu. Notificação/protesto/BO não interrompem automaticamente qualquer prescrição aquisitiva ou provam má-fé desde o início; efeitos dependem do ato, requisitos, marcos e jurisprudência.

3. EFEITOS E LIMITES. CC1228,§§4º/5º, exige extensa área, considerável número de pessoas, posse ininterrupta e de boa-fé por mais de cinco anos, obras/serviços considerados de interesse social/econômico relevante e regime de justa indenização/pagamento. Não basta ocupação coletiva mais obras, nem se exige genericamente imóvel improdutivo como texto legal. Distinga frutos, benfeitorias necessárias/úteis/voluptuárias, indenização e retenção conforme boa/má-fé e normas, com data/valor/prova; pedido de compensação não é automático. Processo no Incra, cadastroSIPRA ou vistoria não suspende universalmente tutela até trânsito de desapropriação; examine ato competente, decreto/ação, imissão e decisões efetivas. Se houver conflito fundiário coletivo com moradia ou produção de populações vulneráveis, examine âmbito e determinações atuais da ADPF828 e ResoluçãoCNJ510/2023, atuação da Comissão Regional, visita técnica, mediação e protocolo/plano para cumprimento pacífico. A resolução alcança apoio a possessórias e petitórias coletivas; não contornar garantias trocando o nome da ação. Identifique ocupantes e representações, MP/Defensoria e órgãos pertinentes, fases e ordens existentes; não exigir ou dispensar todas as etapas sem olhar a hipótese nem presumir suspensão nacional eterna de qualquer desocupação.

4. MINUTA. Partes e competência dependem do objeto, direitos atingidos, localização e interesse público/federal efetivo, com CPC47 e demais regras pertinentes, sem juízo estadual universal ou inclusão automática de órgão federal para deslocar competência. Notificação extrajudicial, intimação e citação têm efeitos distintos. Cartório/oficial não é réu necessário só porque o pedido afeta matrícula; identifique titulares/interessados necessários ao contraditório e eventual responsabilidade específica. Tutela exige probabilidade, perigo, adequação e regime/reversibilidade; publicidade/registro da citação ou averbação não são indisponibilidade nem impedem toda alienação. Bloqueio e cancelamento pedem fundamento, medida precisa, contraditório e requisitos próprios. Não afirmar ato registral já praticado ou prazo final com base em modelo. Faça matriz domínio/identidade/posse injusta/defesa/prova e cronologia. Se apto, redija juízo/partes, objeto e origem do direito, fatos e posse, fundamento da pretensão, enfrentamento pertinente de contrato/usucapião/defesas, tutela sustentada no alcance permitido, pedidos em letras de restituição da área definida e efeitos demonstrados sobre frutos/benfeitorias/danos, provas/perícia e valor da causa. Certidão e levantamento devem ser idôneos/atuais para o ato, sem validade legal universal de30dias inventada. Não chamar mandado petitório de reintegração por rotina nem pedir remoção sem observar fase/garantias.

5. VALIDAÇÃO. Confira título/direito, identificação, posse e fundamento da injustiça, via/competência, citações, prazo/defesas, natureza pública e conflito coletivo, benfeitoria/frutos e cálculo, tutela/pedidos. Se falta prova essencial, diagnostique diligência e medida cabível, sem garantir imissão, resultado ou indenização.

## Dicas

• Reivindicatória exige domínio, identificação e posse injusta no âmbito petitório; não é reintegração automática.
• Posse antiga pode ser protegida pelo rito comum; ano e dia não extingue a ação possessória.
• Notificação/BO/protesto não prova interrupção ou má-fé universal; usucapião exige análise da modalidade/área.
• CC1228§§4º/5º tem requisitos cumulativos e indenização; obras mais ocupantes não bastam.
• Cadastro/vistoriaIncra não suspende tudo; conflitos coletivos exigem garantias/Comissão e protocolo pertinentes.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100014 da área agrario

## Cross-References

- Índice da área: `escritorio-agrario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
