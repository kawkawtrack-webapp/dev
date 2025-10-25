/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
    "./public/index.html"
  ],
  darkMode: ['class', '[data-theme="dark"]'],
  theme: {
    extend: {
      colors: {
        // CSS Variable-based colors for theming
        primary: {
          DEFAULT: 'var(--primary)',
          hover: 'var(--primary-hover)',
          light: 'var(--primary-light)',
          on: 'var(--on-primary)',
        },
        secondary: {
          DEFAULT: 'var(--secondary)',
          hover: 'var(--secondary-hover)',
          light: 'var(--secondary-light)',
          on: 'var(--on-secondary)',
        },
        accent: {
          DEFAULT: 'var(--accent)',
          hover: 'var(--accent-hover)',
          light: 'var(--accent-light)',
          on: 'var(--on-accent)',
        },
        success: {
          DEFAULT: 'var(--success)',
          hover: 'var(--success-hover)',
          light: 'var(--success-light)',
          on: 'var(--on-success)',
        },
        warning: {
          DEFAULT: 'var(--warning)',
          hover: 'var(--warning-hover)',
          light: 'var(--warning-light)',
          on: 'var(--on-warning)',
        },
        danger: {
          DEFAULT: 'var(--danger)',
          hover: 'var(--danger-hover)',
          light: 'var(--danger-light)',
          on: 'var(--on-danger)',
        },
        error: {
          DEFAULT: 'var(--danger)',
          hover: 'var(--danger-hover)',
          light: 'var(--danger-light)',
          on: 'var(--on-danger)',
        },
        surface: {
          DEFAULT: 'var(--surface)',
          variant: 'var(--surface-variant)',
          hover: 'var(--surface-hover)',
          border: 'var(--surface-border)',
        },
        text: {
          primary: 'var(--text-primary)',
          secondary: 'var(--text-secondary)',
          tertiary: 'var(--text-tertiary)',
          inverse: 'var(--text-inverse)',
        },
        background: {
          DEFAULT: 'var(--background)',
          alt: 'var(--background-alt)',
        },
        'mint-fresh-1': {
          '50': '#f0f5f2',
          '100': '#c0f2d2',
          '200': '#95e9b4',
          '300': '#6be196',
          '400': '#41d878',
          '500': '#27be5f',
          '600': '#1e944a',
          '700': '#166a35',
          '800': '#0d3f20',
          '900': '#04150b',
        },
        'mint-fresh-2': {
          '50': '#f0f5f4',
          '100': '#c0f2eb',
          '200': '#95e9de',
          '300': '#6be1d1',
          '400': '#41d8c4',
          '500': '#27beab',
          '600': '#1e9485',
          '700': '#166a5f',
          '800': '#0d3f39',
          '900': '#041513',
        },
        'mint-fresh-3': {
          '50': '#f0f5f0',
          '100': '#c6f2c0',
          '200': '#a0e995',
          '300': '#7ae16b',
          '400': '#54d841',
          '500': '#3bbe27',
          '600': '#2e941e',
          '700': '#216a16',
          '800': '#143f0d',
          '900': '#071504',
        },
      },
      fontFamily: {
        sans: ['-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'Helvetica Neue', 'Arial', 'sans-serif'],
      },
      borderRadius: {
        'theme': 'var(--border-radius)',
        'theme-sm': 'var(--border-radius-sm)',
        'theme-lg': 'var(--border-radius-lg)',
        'theme-xl': 'var(--border-radius-xl)',
        'xl': '1rem',
        '2xl': '1.25rem',
        '3xl': '1.5rem',
        '4xl': '2rem',
      },
      boxShadow: {
        'theme-sm': 'var(--shadow-sm)',
        'theme': 'var(--shadow)',
        'theme-md': 'var(--shadow-md)',
        'theme-lg': 'var(--shadow-lg)',
        'soft': '0 2px 15px -3px rgba(0, 0, 0, 0.07), 0 10px 20px -2px rgba(0, 0, 0, 0.04)',
        'glow': '0 0 20px rgba(249, 115, 22, 0.3)',
        'inner-soft': 'inset 0 2px 4px 0 rgba(0, 0, 0, 0.06)',
      },
      backdropBlur: {
        xs: '2px',
      },
      animation: {
        'fade-in': 'fadeIn 0.5s ease-out',
        'slide-up': 'slideUp 0.3s ease-out',
        'scale-in': 'scaleIn 0.2s ease-out',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0', transform: 'translateY(10px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        slideUp: {
          '0%': { transform: 'translateY(100%)' },
          '100%': { transform: 'translateY(0)' },
        },
        scaleIn: {
          '0%': { transform: 'scale(0.95)' },
          '100%': { transform: 'scale(1)' },
        },
      },
      transitionProperty: {
        'theme': 'var(--transition)',
        'theme-fast': 'var(--transition-fast)',
      },
    },
  },
  plugins: [],
}