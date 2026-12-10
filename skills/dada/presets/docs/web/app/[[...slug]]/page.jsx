import { notFound } from 'next/navigation';
import Shell from '../../components/Shell';
import { pages, byRoute, slugOf } from '../../lib/docs';

export const dynamicParams = false;
export function generateStaticParams() { return pages.map((p) => ({ slug: slugOf(p.route) })); }

const find = (slug) => byRoute.get(slug && slug.length ? slug.join('/') + '.html' : 'index.html');

export async function generateMetadata({ params }) {
  const page = find((await params).slug);
  return page ? { title: `${page.title} · AUTHEO Docs` } : {};
}

export default async function Doc({ params }) {
  const page = find((await params).slug);
  if (!page) notFound();
  return <Shell page={page} />;
}
