/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'BlinkMacSystemFont', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
      colors: {
        soc: {
          bg: '#F8F3E8',
          panel: '#FFFDF8',
          secondary: '#F1E9DC',
          text: '#332A24',
          muted: '#75675A',
          terracotta: '#A96542',
          terracottaLight: '#D5AD92',
          border: '#DED3C5',
          hover: '#F1E5D7',
          selected: '#E5D7C6',
        }
      },
      borderRadius: {
        'btn': '6px',
        'input': '6px',
        'panel': '8px',
      },
      boxShadow: {
        'soc': '0 1px 3px rgba(63, 51, 40, 0.06)',
      }
    },
  },
  plugins: [],
}
