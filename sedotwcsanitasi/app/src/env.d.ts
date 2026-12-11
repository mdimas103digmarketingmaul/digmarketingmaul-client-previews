/// <reference types="astro/client" />
interface ImportMetaEnv {
  readonly PUBLIC_GTM_ID?: string;
  readonly PUBLIC_PREVIEW?: string;
}
interface ImportMeta {
  readonly env: ImportMetaEnv;
}
