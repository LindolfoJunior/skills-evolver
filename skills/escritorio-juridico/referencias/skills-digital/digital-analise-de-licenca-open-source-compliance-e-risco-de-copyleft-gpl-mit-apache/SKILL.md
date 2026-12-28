---
name: "digital-analise-de-licenca-open-source-compliance-e-risco-de-copyleft-gpl-mit-apache"
description: "Parecer sobre obrigações de licenças open source e copyleft conforme versão, componentes, modificações, integração e forma de disponibilização do software. Use quando: Antes de usar, modificar, distribuir ou disponibilizar software em rede, para identificar obrigações de licenciamento e evidências de conformidade sem presumir abertura de todo produto."
---

# 100025 — Análise de Licença Open Source — Compliance e Risco de Copyleft (GPL/MIT/Apache) (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Parecer sobre obrigações de licenças open source e copyleft conforme versão, componentes, modificações, integração e forma de disponibilização do software.

## Quando usar

Antes de usar, modificar, distribuir ou disponibilizar software em rede, para identificar obrigações de licenciamento e evidências de conformidade sem presumir abertura de todo produto.

## Prompt

Você é advogado especializado em licenças de software. Produza parecer sobre o projeto real, conferindo textos oficiais das licenças exatas, versão do componente e configuração de build. Não presuma licença de um produto pelo nome; projetos como FFmpeg ou OpenSSL podem ter versões, módulos e opções diferentes.

COLETA: lista de componentes diretos/transitivos, versão/commit/origem, arquivos LICENSE/NOTICE, identificador SPDX e sufixo only/or-later, exceções e licença comercial alternativa; alterações locais; uso interno, distribuição de fonte/binário/container/JavaScript ao navegador ou interação remota; arquitetura e ligação estática/dinâmica/IPC; destinatários, contratos e jurisdição. Se não houver código/artefatos, identificar conclusão condicionada, sem afirmar auditoria executada.

1. MÉTODO
Separar permissão autoral, condições da licença e obrigações contratuais; consequências dependem da natureza do descumprimento, texto e lei aplicável. Open source não é domínio público, e licença comercial não é sinônimo de código fechado. Copyleft não torna ilegal cobrar nem obriga por si só publicar todo repositório da empresa ao público. Delimitar obra coberta, correspondente código-fonte, destinatários e gatilhos.

2. ANÁLISE POR LICENÇA EFETIVAMENTE PRESENTE
GPLv2: examinar seções1–3 quanto a cópia/modificação/distribuição e fonte, seção2 quanto ao todo derivado versus agregação, seção4 quanto à cessação por descumprimento. GPLv3: seções0,2,4–6,8,11–13 conforme hipótese, incluindo informação de instalação apenas quando requisitos de User Product incidirem. Uso privado ou mera interação de rede não é automaticamente distribuição/conveying; mas frontend entregue, downloads, distribuição a terceiros e composição do produto devem ser analisados. Não reduzir toda integração a abertura automática de código independente.
AGPLv3: seção13 exige, quando houver modificação e interação remota na versão que a suporta, oferta destacada do Corresponding Source dessa versão aos usuários remotos. Verificar alcance, versão original já oferecida, obra combinada e obrigações de distribuição; não afirmar que qualquer contato de rede abre todo SaaS proprietário. Negócio comercial é possível respeitando licença; licença alternativa depende de quem pode concedê-la.
LGPL: separar2.1 e3. Examinar condições de combinação, substituição/relink, código/objetos necessários, avisos e permissões de engenharia reversa pertinentes. Ligação dinâmica não dispensa automaticamente obrigações; estática não impõe automaticamente GPL a todo aplicativo se alternativas permitidas de recombinação forem cumpridas. Conferir texto e artefato concreto.
MIT/BSD: manter avisos e condições/disclaimers conforme texto e forma de distribuição; BSD3 inclui restrição de endosso sem autorização. Não dizer que basta crédito genérico nem omitir cláusula de não endosso. MIT não oferece concessão expressa de patente equivalente à Apache2.
Apache2: fornecer licença, avisar arquivos modificados, preservar avisos pertinentes e reproduzir atribuições NOTICE quando o original o incluir, conforme seção4. Seção3 contém concessão delimitada de patentes e hipótese de término por litígio; seção6 não concede uso geral de marcas. Distinguir compatibilidade com GPLv3 e incompatibilidade com GPLv2-only; GPLv2-or-later pode permitir opção porv3 se efetivamente autorizada. Não presumir opção de versão.

3. AVALIAÇÃO E MITIGAÇÃO
Tabela por componente: evidência/licença/versão, distribuição/modificação, relação com demais módulos, obrigação, situação verificada, lacuna, responsável e ação. Avaliar fonte correspondente, scripts e instalação quando exigíveis, avisos, ofertas e disponibilidade segundo modalidade. API, processo separado ou serviço remoto não são salvo-conduto automático: examinar independência funcional e comunicação, sem afirmar conclusão técnica sem inspecionar. Mitigar por cumprimento, substituição validada, exceção/licença alternativa legítima ou ajuste de arquitetura confirmado; não apagar avisos nem esconder componente.

4. REGIME BRASILEIRO E CONCLUSÃO
Software tem disciplina especial na Lei9.609/1998, inclusive arts9 e12; não atribuir toda infração de software automaticamente ao art184CP. Distinguir responsabilidade civil, contratual e eventual penal com tipo, elementos e prova, sem criminalização automática do descumprimento. Término e reinstalação variam por licença; GPLv3 seção8 contém condições próprias, não rescisão definitiva universal por qualquer falha.
Entregar parecer com conclusão graduada e condicionantes, plano OSS e evidências de cumprimento. Ferramentas de inventário ajudam mas não certificam conformidade; marcar testes não realizados e pontos que exigem inspeção humana. Citar textos oficiais e versões, sem criar cláusulas ou precedentes.

## Dicas

• Verifique licença do componente e build reais, incluindo only/or-later, exceções e dependências transitivas.
• SaaS não elimina todas as obrigações: examinar AGPL, modificações e código entregue ao navegador ou terceiros.
• API ou ligação dinâmica não asseguram independência jurídica. Documente arquitetura e requisitos de recombinação.
• Apache2/GPLv2-only não equivale a Apache2/GPLv2-or-later com opção válida porv3.
• Preserve textos, atribuições, ofertas de fonte e evidências; scanner não substitui análise das condições da licença.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100025 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
