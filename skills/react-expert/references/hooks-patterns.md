# Hooks Patterns

## Custom Hook Pattern

```tsx
// useApi - Data fetching hook
function useApi<T>(url: string) {
  const [data, setData] = useState<T | null>(null);
  const [error, setError] = useState<Error | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const controller = new AbortController();

    fetch(url, { signal: controller.signal })
      .then(res => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then(setData)
      .catch(err => {
        if (err.name !== 'AbortError') setError(err);
      })
      .finally(() => setLoading(false));

    return () => controller.abort();
  }, [url]);

  return { data, error, loading };
}
```

## useDebounce

```tsx
function useDebounce<T>(value: T, delay: number): T {
  const [debounced, setDebounced] = useState(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebounced(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debounced;
}

// Usage
function Search() {
  const [query, setQuery] = useState('');
  const debouncedQuery = useDebounce(query, 300);

  useEffect(() => {
    if (debouncedQuery) search(debouncedQuery);
  }, [debouncedQuery]);
}
```

## useLocalStorage

```tsx
function useLocalStorage<T>(key: string, initialValue: T) {
  const [value, setValue] = useState<T>(() => {
    if (typeof window === 'undefined') return initialValue;
    const stored = localStorage.getItem(key);
    return stored ? JSON.parse(stored) : initialValue;
  });

  useEffect(() => {
    localStorage.setItem(key, JSON.stringify(value));
  }, [key, value]);

  return [value, setValue] as const;
}
```

## useMediaQuery

```tsx
function useMediaQuery(query: string): boolean {
  const [matches, setMatches] = useState(() =>
    typeof window !== 'undefined' && window.matchMedia(query).matches
  );

  useEffect(() => {
    const media = window.matchMedia(query);
    const listener = (e: MediaQueryListEvent) => setMatches(e.matches);

    media.addEventListener('change', listener);
    return () => media.removeEventListener('change', listener);
  }, [query]);

  return matches;
}

// Usage
function Layout() {
  const isMobile = useMediaQuery('(max-width: 768px)');
  return isMobile ? <MobileNav /> : <DesktopNav />;
}
```

## useCallback & useMemo

```tsx
// useCallback: Memoize functions (for child dependencies)
const handleClick = useCallback((id: string) => {
  setSelected(id);
}, []); // Empty deps = stable reference

// useMemo: Memoize expensive calculations
const sortedItems = useMemo(() =>
  [...items].sort((a, b) => a.name.localeCompare(b.name)),
  [items]
);

// When to use:
// - useCallback: When passing to memoized children
// - useMemo: When calculation is expensive AND deps rarely change
```

## Effect Cleanup

```tsx
useEffect(() => {
  const subscription = api.subscribe(handler);

  // Cleanup function
  return () => subscription.unsubscribe();
}, []);

// Async effect pattern
useEffect(() => {
  let cancelled = false;

  async function fetchData() {
    const data = await api.getData();
    if (!cancelled) setData(data);
  }

  fetchData();
  return () => { cancelled = true };
}, []);
```

## Pitfall: StrictMode Double-Mounts Imperative Engines

Dev-mode `StrictMode` mounts effects twice to surface missing cleanup. For an imperative, non-React engine owned by a single canvas (Babylon.js, Three.js, PixiJS, a WebGL/audio context) this isn't just a wasted render — the second mount creates a **second live engine instance** on the same canvas/context if init isn't idempotent, since the engine has no virtual-DOM diffing to dedupe against.

Guard init with a ref flag instead of relying on the cleanup function alone:

```tsx
function useEngine(canvasRef: RefObject<HTMLCanvasElement>) {
  const engineRef = useRef<Engine | null>(null);
  const initialized = useRef(false);

  useEffect(() => {
    if (initialized.current) return; // StrictMode's second effect call is a no-op
    initialized.current = true;

    const engine = new Engine(canvasRef.current!);
    engineRef.current = engine;

    return () => {
      engine.dispose();
      engineRef.current = null;
      initialized.current = false;
    };
  }, []);
}
```

Also handle resize explicitly — most of these engines need a non-zero-size canvas at creation and won't pick up container resizes on their own: call the engine's own `resize()`/`setSize()` from a `window` `resize` listener (or a `ResizeObserver` on the canvas), not just from CSS.

## Pitfall: Unstable Query Input Causes Infinite Refetch Loop

Passing a freshly-created object, array, or `Date` as a data-fetching hook's input creates a new reference every render — TanStack Query/SWR treat that as "the input changed" and refetch, which re-renders, which creates a new reference again:

```tsx
// Bad: new Date() is a new reference every render → infinite refetch
function Orders() {
  const { data } = useQuery({
    queryKey: ['orders', new Date()],
    queryFn: () => fetchOrders(new Date()),
  });
}

// Good: stabilize the reference
function Orders() {
  const [today] = useState(() => new Date());
  const { data } = useQuery({
    queryKey: ['orders', today],
    queryFn: () => fetchOrders(today),
  });
}
```

Same fix applies to any object/array literal built inline in a query key or dependency array — wrap it in `useState(() => ...)` or `useMemo` to give it a stable identity.

## Hydration-Safe Browser State

A value read from `localStorage`/`window`/theme that differs between server and first client render causes a hydration mismatch — but React 19 handles the two kinds of mismatch differently, and only one of them self-heals:

- **Text/structure mismatch** (children differ): React logs a recoverable error and discards the server-rendered subtree, using the client value — visible flicker, but it corrects itself.
- **Attribute-value mismatch** (`className`, `href`, `style`, any DOM attribute): React **keeps the server-rendered value**, never corrects it — not on this render, not on the next. It logs only in development; in production it is completely silent, and the wrong value stays stuck for every affected user.

```tsx
// Bad: a ternary based on typeof window inside JSX only "self-heals" for text,
// not for an attribute like className — the mismatch can persist silently in prod
function ThemedDiv() {
  const isDark = typeof window !== 'undefined' && localStorage.getItem('theme') === 'dark';
  return <div className={isDark ? 'dark' : 'light'}>...</div>; // className mismatch never corrects
}

// Good: render the safe default on server AND first client render; switch only in an effect
function ThemedDiv() {
  const [isDark, setIsDark] = useState(false); // matches server default
  useEffect(() => {
    setIsDark(localStorage.getItem('theme') === 'dark');
  }, []);
  return <div className={isDark ? 'dark' : 'light'}>...</div>;
}
```

This matters even without full SSR — Inertia.js (common in a Laravel + React stack) also does a first client render that must match the server-provided markup.

## Quick Reference

| Hook | Purpose |
|------|---------|
| useState | Component state |
| useEffect | Side effects, subscriptions |
| useCallback | Memoize functions |
| useMemo | Memoize values |
| useRef | Mutable ref, DOM access |
| useContext | Read context |
| useReducer | Complex state logic |

| Custom Hook | Use Case |
|-------------|----------|
| useDebounce | Input delay |
| useLocalStorage | Persistent state |
| useMediaQuery | Responsive logic |
| useApi | Data fetching |
