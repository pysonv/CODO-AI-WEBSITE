/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        codo: {
          50: '#f4f7ee',
          100: '#e8efda',
          400: '#91aa62',
          500: '#789b3e',
          600: '#668b2e',
          700: '#516f25',
        },
      },
      fontFamily: {
        sans: ['Poppins', 'ui-sans-serif', 'system-ui'],
      },
      keyframes: {
        'from-right': {
          '0%': { opacity: '0', transform: 'translateX(70px)' },
          '100%': { opacity: '1', transform: 'translateX(0)' },
        },
      },
      animation: {
        'computer-from-right': 'from-right 750ms cubic-bezier(.22,1,.36,1) both',
        'dashboard-container-from-right': 'from-right 650ms cubic-bezier(.22,1,.36,1) 700ms both',
        'dashboard-item-from-right': 'from-right 500ms cubic-bezier(.22,1,.36,1) both',
      },
    },
  },
  plugins: [],
}
