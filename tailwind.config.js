// Tailwind theme for the NorthLite site (compiled at build time: npm run build:css).
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./src/**/*.{njk,md,html,js}'],
  plugins: [require('@tailwindcss/forms'), require('@tailwindcss/container-queries'), require('@tailwindcss/typography')],

    theme: {
        extend: {
            colors: {
                // Palette drawn from the logo: sun #FDE38C -> peach #F6B282 -> coral #F28182 on cream #FEFDF8
                'primary': '#B4453F',            // deep coral: text, links, filled buttons (AA on cream and with white text)
                'primary-container': '#F28182',  // logo coral: accents on dark surfaces
                'primary-fixed': '#FDE38C',      // logo sun: labels on dark surfaces
                'secondary': '#6B5E5C',
                'secondary-container': '#574B4A',
                'slate-deep': '#2B2026',         // warm plum-charcoal for text and dark sections
                'surface': '#FFFFFF',
                'surface-container-low': '#FFF6EE',
                'surface-variant': '#EADBD3',
                'outline': '#8C7B78',
                'outline-variant': '#E8D9CF',
                'pure-white': '#FFFFFF',
                'background': '#FEFDF8',
                'tertiary': '#F6B282',
                'eco-growth': '#FDE38C',
                'error': '#C0392B',
                'sun': '#FDE38C',
                'peach': '#F6B282',
                'coral': '#F28182',
                // warm the few default slate utilities still used in templates
                'slate': { 50: '#FFF8F2', 100: '#F8EDE5', 700: '#4A3B41', 800: '#382B31' }
            },
            // Rounded corners echo the logo's round stroke caps
            borderRadius: { 'sm': '0.875rem', DEFAULT: '0.75rem', 'md': '1rem', 'lg': '1.25rem', 'xl': '1.5rem', '2xl': '1.75rem' },
            spacing: {
                'margin-desktop': '3.5rem',
                'margin-mobile': '1.25rem',
                'gutter': '2rem',
                'section-gap': '5rem',
                'container-max': '1340px'
            },
            fontFamily: {
                'display-lg': ['Sora', 'sans-serif'],
                'headline-lg': ['Sora', 'sans-serif'],
                'headline-md': ['Sora', 'sans-serif'],
                'body-lg': ['Manrope', 'sans-serif'],
                'body-md': ['Manrope', 'sans-serif'],
                'button': ['Sora', 'sans-serif'],
                'mono': ['Manrope', 'sans-serif'] // ponytail: label class kept, monospace retired
            }
        }
    }
};
