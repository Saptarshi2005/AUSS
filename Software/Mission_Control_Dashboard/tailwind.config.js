/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        naval: {
          950: '#040711',
          900: '#090e1c',
          850: '#0d1527',
          800: '#121d34',
          750: '#172543',
          700: '#1e3056',
          600: '#2b4274',
          500: '#3e5b99',
          400: '#647ea3',
          300: '#94a3b8',
          200: '#cbd5e1',
          100: '#f1f5f9',
        },
        cyan: {
          tactical: '#00f0ff',
          glow: 'rgba(0, 240, 255, 0.15)',
        },
        teal: {
          tactical: '#00f5d4',
        },
        sonar: {
          green: '#10b981',
          amber: '#f59e0b',
          red: '#ef4444',
          sweep: '#00ffc2',
        }
      },
      fontFamily: {
        mono: ['JetBrains Mono', 'Fira Code', 'Courier New', 'monospace'],
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
      },
      boxShadow: {
        'tactical-cyan': '0 0 15px -3px rgba(0, 240, 255, 0.25)',
        'tactical-green': '0 0 15px -3px rgba(16, 185, 129, 0.25)',
        'tactical-red': '0 0 15px -3px rgba(239, 68, 68, 0.35)',
        'tactical-amber': '0 0 15px -3px rgba(245, 158, 11, 0.25)',
      },
      backgroundImage: {
        'grid-pattern': "linear-gradient(to right, rgba(30, 48, 86, 0.15) 1px, transparent 1px), linear-gradient(to bottom, rgba(30, 48, 86, 0.15) 1px, transparent 1px)",
      }
    },
  },
  plugins: [],
}
