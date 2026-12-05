import data from '../data/docs.json';

export const groups = data.groups;
export const pages = data.pages;
export const byRoute = new Map(pages.map((p) => [p.route, p]));
export const SITE_URL = 'https://autheo-dev-docs.shadw.app';
export const slugOf = (route) => {
  const parts = route.replace(/\.html$/, '').split('/');
  return route === 'index.html' ? [] : parts;
};
export const hrefOf = (route) => '/' + route;
