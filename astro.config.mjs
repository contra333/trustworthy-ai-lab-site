import { defineConfig } from "astro/config";

export default defineConfig({
  output: "static",
  build: { inlineStylesheets: "always" },
  site: process.env.SITE_URL || "https://example.github.io",
  base: process.env.SITE_BASE || process.env.BASE_PATH || "/",
  trailingSlash: "always",
});
