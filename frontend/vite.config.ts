import { copyFileSync, existsSync, rmSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";

function normalizeBasePath(raw?: string): string {
  const trimmed = (raw ?? "/").trim();
  if (!trimmed || trimmed === "/") return "/";
  const withLeading = trimmed.startsWith("/") ? trimmed : `/${trimmed}`;
  return withLeading.endsWith("/") ? withLeading : `${withLeading}/`;
}

const basePath = normalizeBasePath(process.env.VITE_BASE_PATH);
const isStaticDemoBuild = process.env.VITE_STATIC_DEMO === "1";

function staticDemoPagesPlugin() {
  return {
    name: "unistem-static-demo-pages",
    apply: "build" as const,
    transformIndexHtml(html: string) {
      if (basePath === "/") return html;
      return html.replace(
        /<script src="\/theme-init\.js"><\/script>/,
        `<script src="${basePath}theme-init.js"></script>`,
      );
    },
    closeBundle() {
      if (process.env.VITEST) return;
      const distDir = resolve(process.cwd(), "dist");
      if (!existsSync(distDir)) return;
      if (isStaticDemoBuild) {
        writeFileSync(resolve(distDir, ".nojekyll"), "", "utf8");
        const indexPath = resolve(distDir, "index.html");
        if (existsSync(indexPath)) {
          copyFileSync(indexPath, resolve(distDir, "404.html"));
        }
      } else {
        const leakedDemoData = resolve(distDir, "demo-data");
        if (existsSync(leakedDemoData)) {
          rmSync(leakedDemoData, { recursive: true, force: true });
        }
      }
    },
  };
}

export default defineConfig({
  base: basePath,
  plugins: [react(), staticDemoPagesPlugin()],
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (!id.includes("node_modules")) return undefined;
          if (
            id.includes("/katex/") ||
            id.includes("/rehype-katex/") ||
            id.includes("/remark-math/") ||
            id.includes("/mdast-util-math/") ||
            id.includes("/micromark-extension-math/")
          ) {
            return "katex";
          }
          if (
            id.includes("/react-markdown/") ||
            id.includes("/remark-") ||
            id.includes("/rehype-") ||
            id.includes("/unified/") ||
            id.includes("/micromark") ||
            id.includes("/mdast-") ||
            id.includes("/hast-") ||
            id.includes("/unist-") ||
            id.includes("/vfile")
          ) {
            return "markdown";
          }
          if (
            id.includes("/react/") ||
            id.includes("/react-dom/") ||
            id.includes("/scheduler/")
          ) {
            return "react-vendor";
          }
          return undefined;
        },
      },
    },
  },
  server: {
    port: 5173,
    proxy: { "/api": process.env.API_PROXY_TARGET || "http://api:8000" },
  },
  test: {
    environment: "jsdom",
    setupFiles: ["./src/test/setup.ts"],
    include: ["src/**/*.test.{ts,tsx}"],
    restoreMocks: true,
  },
});
