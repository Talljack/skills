// Intentionally vulnerable Next.js App Router snippets for saas-security-audit evals.

// 1. Paywall page with static generation + CSS-only blur
export async function generateStaticParams() {
  return [{ slug: 'pro-case-study' }];
}
export async function PaidStoryPage({ story, isPro }: { story: string; isPro: boolean }) {
  return `<div class="${isPro ? '' : 'blur-md'}">${story}</div>`;
}

// 2. Cron route trusting spoofable Vercel header
export async function GET_CRON(req: Request) {
  if (req.headers.get('x-vercel-cron') !== '1') {
    return new Response('Forbidden', { status: 403 });
  }
  return new Response('ok');
}

// 3. Public badge trusting query params
export async function GET_BADGE(req: Request) {
  const url = new URL(req.url);
  const mrr = url.searchParams.get('mrr') || '0';
  const verified = url.searchParams.get('verified') === 'true';
  return new Response(`<svg>${verified ? 'VERIFIED' : ''} $${mrr}</svg>`);
}

// 4. Unvalidated external fetch (SSRF) + destructive child write
export async function verifyDomain(domainUrl: string) {
  return fetch(domainUrl); // follows redirects, allows 127.0.0.1 / 169.254.169.254
}
