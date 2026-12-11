// @ts-check
import { defineConfig } from 'astro/config';

// Production: base "/" ke dist/. Preview (workspace digmarketingmaul): base sub-folder,
// output ke ../preview agar bisa dilayani Cloudflare Pages repo preview.
const base = process.env.PREVIEW_BASE || '/';
const outDir = process.env.PREVIEW_OUT || './dist';

export default defineConfig({
  site: 'https://sedotwcsanitasi.id',
  base,
  outDir,
  trailingSlash: 'always',
  build: { format: 'directory', inlineStylesheets: 'auto' },
  compressHTML: true,
  devToolbar: { enabled: false },
});
