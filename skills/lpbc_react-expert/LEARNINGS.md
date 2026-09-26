# Learnings — lpbc_react-expert
Nível: Júnior (0 regras promovidas) · Lições ativas: 3 · Última evolução: 2026-07-03

> Mantido pelo protocolo skill-evolver. Lições com hits >= 3 são promovidas ao SKILL.md.

## Lições ativas

### L-001 🟢 [hits: 2] [criada: 2026-07-03] [último hit: 2026-07-03]
Sempre considerar persistência do estado de sessão ao criar componentes com estado:
useState puro perde tudo em reload/navegação. Padrão: hook `useSessionState` (wrapper
de useState + sessionStorage com fallback em memória) ou Context com hidratação.
Confirmado pelo usuário como erro recorrente — prioridade de promoção.

### L-002 🟡 [hits: 1] [criada: 2026-07-03] [último hit: 2026-07-03]
Nunca usar sessionStorage/localStorage direto no corpo do componente em apps com SSR
(Next.js): acessar somente em useEffect ou com guard `typeof window !== 'undefined'`,
porque quebra a hidratação.

### L-003 🟡 [hits: 1] [criada: 2026-07-03] [último hit: 2026-07-03]
Sempre perguntar (ou inferir do projeto) qual a estratégia de estado existente
(Context, Zustand, Redux, URL params) antes de introduzir uma nova, para não criar
duas fontes de verdade para a mesma sessão.

## Arquivo

(vazio)
