import { groups, pages, hrefOf } from '../lib/docs';

const HERO = [
  ['Build', 'var(--hub)', 'platform/build.html', 'Build with DevHub', 'Deploy to the Layer 0 mesh'],
  ['Reference', 'var(--chain)', 'reference/api.html', 'API reference', 'Source-backed chain interfaces'],
  ['Agents', 'var(--mcp)', 'mcp/index.html', 'MCP server', 'Tools for AI assistants'],
  ['Platform', 'var(--accent)', 'platform/index.html', 'Platform map', 'How the surfaces connect'],
  ['Run a node', 'var(--market)', 'guides/node-operator.html', 'Node preparation', 'Operator checklist'],
  ['Status', 'var(--warn)', 'reference/status.html', 'Status matrix', 'What is verified, and what is not'],
];

export default function Shell({ page }) {
  const n = pages.findIndex((p) => p.route === page.route);
  const prev = pages[n - 1];
  const next = pages[n + 1];
  const home = page.route === 'index.html';
  return (
    <>
      <header className="site-header">
        <a className="brand" href="/"><span className="brand-mark" aria-hidden="true">A</span> AUTHEO <span className="brand-label">DOCS</span></a>
        <div className="header-actions">
          <span className="header-note">Evidence-led guides</span>
          <button type="button" id="search-jump" className="hbtn" hidden>Search <kbd>/</kbd></button>
          <button type="button" id="theme-toggle" className="hbtn" hidden>Theme</button>
          <a className="hbtn" href="https://github.com/autheo-os/autheo-dev-docs">GitHub ↗</a>
        </div>
      </header>
      <div className="layout">
        <aside className="sidebar">
          <details className="navigation" open>
            <summary>Browse documentation</summary>
            <nav aria-label="Documentation">
              {groups.map((g) => (
                <section className="nav-group" key={g.title}>
                  <h2>{g.title}</h2>
                  <ul>{g.pages.map((p) => <li key={p.file}><a href={hrefOf(p.route)} aria-current={p.route === page.route ? 'page' : undefined}>{p.title}</a></li>)}</ul>
                </section>
              ))}
            </nav>
          </details>
        </aside>
        <div className="reading">
          <section className="search" aria-label="Search documentation" hidden>
            <label htmlFor="docs-search">Search all {pages.length} documents</label>
            <input id="docs-search" type="search" placeholder="network, API, DevHub, MCP…" autoComplete="off" aria-controls="search-results" aria-describedby="search-status" />
            <p id="search-status" role="status" /><ul id="search-results" />
          </section>
          {home ? (
            <section className="hero" aria-label="Start building">
              <p className="hero-title">Build on Autheo</p>
              <p>Reference and guides for developers: the platform map, DevHub, the MCP server, chain and network references, and the status of every claim.</p>
              <div className="hero-cards">
                {HERO.map(([k, c, r, t, s]) => <a key={r} className="hero-card" style={{ '--c': c }} href={hrefOf(r)}><b>{k}</b><span>{t}</span><small>{s}</small></a>)}
              </div>
            </section>
          ) : null}
          <main id="main" tabIndex={-1}>
            <p className="eyebrow">AUTHEO / DEVELOPER DOCUMENTATION</p>
            <article dangerouslySetInnerHTML={{ __html: page.html }} />
            <nav className="page-links" aria-label="Previous and next documents">
              {prev ? <a rel="prev" href={hrefOf(prev.route)}>← {prev.title}</a> : <span />}
              {next ? <a rel="next" href={hrefOf(next.route)}>{next.title} →</a> : null}
            </nav>
            <footer>Reviewed {page.reviewed || '9 October 2026'} · Source-backed is not live-tested.<br />Verify release and network before use.</footer>
          </main>
        </div>
        <aside className="outline" aria-label="On this page">
          <h2>On this page</h2>
          <ul>{page.headings.map((h) => <li key={h.id}><a href={'#' + h.id}>{h.text}</a></li>)}</ul>
        </aside>
      </div>
    </>
  );
}
