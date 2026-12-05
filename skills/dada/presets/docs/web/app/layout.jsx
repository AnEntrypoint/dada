import './globals.css';
import Script from 'next/script';
import { SITE_URL } from '../lib/docs';

export const metadata = {
  metadataBase: new URL(SITE_URL),
  description: 'Evidence-led AUTHEO developer documentation: chain references and clearly qualified ecosystem design guides.',
  robots: { index: false, follow: false },
  icons: { icon: [{ url: '/favicon.svg', type: 'image/svg+xml' }] },
};
export const viewport = { width: 'device-width', initialScale: 1, colorScheme: 'dark light' };

const THEME = "try{var t=localStorage.getItem('autheo-docs-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t;}catch(e){}";

export default function RootLayout({ children }) {
  return (
    <html lang="en-US" suppressHydrationWarning>
      <head><script dangerouslySetInnerHTML={{ __html: THEME }} /></head>
      <body>
        <a className="skip-link" href="#main">Skip to content</a>
        {children}
        <Script src="/docs.js" strategy="afterInteractive" />
      </body>
    </html>
  );
}
