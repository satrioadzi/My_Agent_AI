import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router';
import { afterEach, expect, it, vi } from 'vitest';

afterEach(() => vi.unstubAllGlobals());

// Linux's window has no speechSynthesis (nor does Node): with the browser voice saved,
// every start crashed (#476).
it('opens with the browser voice saved where the browser has none', async () => {
  expect(typeof speechSynthesis).toBe('undefined');
  const saved: Record<string, string> = { 'stray.settings': JSON.stringify({ stray: 2, engine: 'browser' }), 'stray.toured': '1' };
  vi.stubGlobal('location', { search: '', protocol: 'http:', hostname: 'localhost', port: '', host: 'localhost', origin: 'http://localhost' });
  vi.stubGlobal('window', globalThis);
  vi.stubGlobal('localStorage', { getItem: (k: string) => saved[k] ?? null, setItem: () => undefined, removeItem: () => undefined });
  const { StrayPage } = await import('./StrayPage');
  const page = renderToStaticMarkup(<MemoryRouter><StrayPage /></MemoryRouter>);
  expect(page).toContain('<dd>Stray</dd>');
});
