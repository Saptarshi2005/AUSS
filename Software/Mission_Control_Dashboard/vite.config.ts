import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { viteSingleFile } from 'vite-plugin-singlefile';
import path from 'path';

// https://vitejs.dev/config/
export default defineConfig({
  base: './',
  plugins: [
    react(),
    viteSingleFile({ removeViteModuleLoader: true }),
  ],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  server: {
    port: 3000,
    host: true,
  },
  preview: {
    port: 3000,
    host: true,
  },
  build: {
    outDir: 'dist',
    assetsInlineLimit: 100000000, // Inlines all images, fonts, and assets as base64
    chunkSizeWarningLimit: 10000,
    cssCodeSplit: false,
    rollupOptions: {
      input: path.resolve(__dirname, 'index.source.html'),
    },
  },
});
