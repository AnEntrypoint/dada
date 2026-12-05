import fs from 'node:fs';
import path from 'node:path';
import MarkdownIt from 'markdown-it';
import container from 'markdown-it-container';
import {load} from 'cheerio';
import {validateManifest,assertRegular} from './publication.mjs';
export const manifest=JSON.parse(fs.readFileSync('publication.json','utf8'));
export const pages=validateManifest(manifest);
export const escape=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
export const route=file=>file.replace(/\.md$/,'.html');
export const relative=(from,to)=>path.posix.relative(path.posix.dirname(from),to)||path.posix.basename(to);
const md=new MarkdownIt({html:false,linkify:false,typographer:false});
md.use(container,'warning',{render(tokens,i){return tokens[i].nesting===1?'<aside class="notice"><p class="notice-title">'+escape(tokens[i].info.trim().slice('warning'.length).trim()||'Warning')+'</p>\n':'</aside>\n';}});
const link=md.renderer.rules.link_open||((tokens,i,options,env,self)=>self.renderToken(tokens,i,options));
md.renderer.rules.link_open=(tokens,i,options,env,self)=>{const href=tokens[i].attrGet('href');if(href&&!/^(?:[a-z]+:|\/\/)/i.test(href)){const [pathname,...rest]=href.split('#');tokens[i].attrSet('href',pathname.replace(/\.md$/,'.html')+(rest.length?'#'+rest.join('#'):''));}return link(tokens,i,options,env,self);};
export function renderBody(file){
 const tokens=md.parse(fs.readFileSync(assertRegular('site',file),'utf8'),{});const used=new Map();const headings=[];
 for(let i=0;i<tokens.length;i++)if(tokens[i].type==='heading_open'){
  const inline=tokens[i+1];const text=(inline.children||[]).map(t=>t.type==='image'?t.content:t.content||'').join('');
  const slug=text.toLowerCase().trim().replace(/[^\p{L}\p{N}\s_-]/gu,'').replace(/\s+/g,'-').replace(/^(?=\d)/,'_');const n=used.get(slug)||0;used.set(slug,n+1);const id=slug+(n?'-'+n:'');tokens[i].attrSet('id',id);headings.push({id,text,level:Number(tokens[i].tag.slice(1))});
 }
 const $=load(md.renderer.render(tokens,md.options,{}));$('pre,table').attr('tabindex','0');const html=$('body').html();return {html,headings,text:$.root().text().replace(/\s+/g,' ').trim()};
}
