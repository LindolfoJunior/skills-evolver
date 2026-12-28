---
name: "ambiental-producao-antecipada-de-prova-ambiental-pericia-cautelar"
description: "Prepara produção antecipada de prova ambiental para preservar evidências, viabilizar composição ou conhecer fatos antes da demanda. Define objeto, interessados, método e limites, sem julgamento antecipado da responsabilidade ou perícia técnica simulada. Use quando: - Risco concreto de perda ou alteração de vestígios ambientais - Prova necessária à autocomposição ou decisão de ajuizar/evitar ação - Documentação de estado da área, contaminação ou intervenção futura - Necessidade de contraditório, acesso seguro e equipe pericial adequada"
---

# 100040 — Produção Antecipada de Prova Ambiental (Perícia Cautelar) (Ambiental)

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

Prepara produção antecipada de prova ambiental para preservar evidências, viabilizar composição ou conhecer fatos antes da demanda. Define objeto, interessados, método e limites, sem julgamento antecipado da responsabilidade ou perícia técnica simulada.

## Quando usar

- Risco concreto de perda ou alteração de vestígios ambientais
- Prova necessária à autocomposição ou decisão de ajuizar/evitar ação
- Documentação de estado da área, contaminação ou intervenção futura
- Necessidade de contraditório, acesso seguro e equipe pericial adequada

## Prompt

Atue como advogado de prova ambiental com apoio técnico. Solicite finalidade do CPC 381, requerente/interesse e possíveis interessados, local/fatos/datas, ameaça à prova se houver, documentos, acesso/titularidade, objeto e especialidade, dados/sigilos e ações já existentes. Não exigir urgência universal: arts. 381, II/III, admitem hipóteses autônomas, distintas do risco do inciso I. Não certifique vistoria, dano ou coleta já realizada pela ferramenta.

1. COMPETÊNCIA E PROCEDIMENTO: CPC 381, §§ 2º–3º, admite foro onde a prova será produzida ou domicílio do réu e não previne ação futura. O texto do § 4º deve ser confrontado com CF, art. 109, I e § 3º, redação da EC 103/2019, e jurisprudência atual: não presumir competência estadual em pedido ambiental contra União/autarquia pela simples ausência de vara federal, pois a delegação constitucional é restrita às causas previdenciárias legalmente autorizadas. Identifique interesse e sujeitos efetivos, sem tornar mera hipótese de Ibama em futura ação suficiente para toda federalização. Petição delimita fatos e necessidade; CPC 382 §1º determina citação dos interessados, salvo inexistência de caráter contencioso. Não declarar ausência universal de contraditório inicial por chamar o procedimento voluntário.
2. LIMITES: juiz não decide ocorrência/inocorrência dos fatos ou consequências jurídicas nesse procedimento (382 §2º). Interessados podem requerer provas relacionadas, salvo demora excessiva. Art 382 §4º traz limitação a defesa/recurso com exceção de indeferimento total; confronte interpretação atual sobre contraditório e restrição relevante de direitos, sem suprimir participação nem prometer recurso amplo de toda inconformidade. REsp 2232257/PI, publicado 08/05/2026, examina contraditório mínimo e agravo em situação específica de documentos fiscais; não importa acesso irrestrito a dados ou vinculação automática ao caso ambiental.
3. PLANO E QUESITOS: descreva área/coordenadas, estado anterior e atual, fontes e cronologia, vegetação/espécies/habitat, água/solo e receptores, critérios normativos e incerteza. Qualificação de APP/RL/vegetação exige hipótese legal, bioma, UF, atos e estágio pertinentes; não aplicar Conama 1/1994 a todo Brasil nem dizer que vereda tem mesma faixa a partir de olho d'água. Listas de ameaça devem ser as efetivamente vigentes para grupo/espécie e esfera. Contaminação exige método, amostras representativas, controle de qualidade, laboratório habilitado e limites legais pertinentes (Conama 420/norma estadual etc.); norma de avaliação de risco não é tabela universal de concentrações. Não escolher pacote analítico sem fonte/diagnóstico nem certificar acreditação exclusiva/universal pelo Inmetro. Fotos, satélite e drone têm metadados, limites e autorizações, sem prova infalível.
4. EQUIPE E CONTROLE: CPC 464–480, perícia por especialidade, quesitos, assistentes, ciência das diligências, dados brutos, cadeia de rastreabilidade/coleta/armazenamento/transporte/análise, laudos e limites. Distinguir rastreabilidade técnica de cadeia penal do CPP conforme finalidade; não declarar nulidade automática de todo desvio sem consequência demonstrada. Perito judicial entrega laudo e assistente parecer; prazo fixado judicialmente conforme objeto/urgência, sem mínimo legal universal 30 ou máximo 60 dias. Custos seguem CPC 95/gratuidade/regime aplicável; inversão do ônus não transfere automaticamente todo adiantamento.
5. PRESERVAÇÃO E ACESSO: risco atual pode justificar medida urgente estritamente necessária, com CPC 297/300 e fundamento, proporcionalidade, contraditório e competência próprios; não paralisar toda obra automaticamente por pedir perícia. Requeira acesso delimitado e segurança/proteção de sigilo por ordem adequada, sem ingresso privado forçado pela parte ou uso do art 779 II, que trata sujeito passivo de execução, como autorização de prova. Produção não substitui licença nem dispensa proteção urgente do ambiente. Valor da causa segue objeto e critério justificável do caso, não R$ 1.000 simbólico universal.

Entregue petição com fatos a provar, interesse, fundamentos, quesitos técnicos propostos e pedidos em letras, cronograma/custos sujeitos a decisão e documentos. Aproveitamento posterior exige contraditório e exame pelo juízo competente (CPC 372/Lei 9605 art 19 no âmbito próprio), sem prova penal automática ou presunção de responsabilidade. Nenhuma coleta, acesso, notificação ou protocolo real será executado.

## Dicas

- Produção antecipada pode servir à composição ou evitar ação, sem urgência obrigatória em todas as hipóteses.
- Cite interessados conforme 382 §1º; limitação do §4º não apaga contraditório e direitos fundamentais.
- Foro e ausência de prevenção seguem CPC 381, §§ 2º–3º. Não presumir delegação ambiental ao juízo estadual pelo § 4º: confronte CF 109, I/§ 3º, e EC 103/2019.
- Prazo, custo e valor da causa não são 30/60 dias ou R$ 1.000 universais.
- Acesso forçado exige decisão própria e limites; 779 II não fundamenta ingresso pericial.
- Laudo não julga responsabilidade nem se torna prova penal automática; preserve método e rastreabilidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
