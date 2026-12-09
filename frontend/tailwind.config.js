/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        legal: {
          green: "#14362B",
          emerald: "#1E4D3B",
          sage: "#3B6E5C",
          cream: "#FBF9F4",
          sand: "#F3EFE6",
          border: "#E4DDD0",
          gold: "#C5A059",
          goldDark: "#A37E3A",
          ink: "#1C1917",
          muted: "#6B655E",
        },
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "-apple-system", "sans-serif"],
        serif: ["Georgia", "Cambria", "serif"],
      },
    },
  },
  plugins: [],
};
