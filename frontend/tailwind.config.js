/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        trust: {
          50: "#ecfdf5",
          100: "#d1fae5",
          500: "#10b981",
          600: "#059669",
          700: "#047857",
        },
        navy: {
          900: "#0B0F19",
          800: "#111827",
          700: "#1F2937",
        },
      },
    },
  },
  plugins: [
    ({ addVariant }) => addVariant("light", ".light &"),
  ],
};
