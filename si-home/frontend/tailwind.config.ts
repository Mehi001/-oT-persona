
import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: "#2563eb",
          foreground: "#ffffff",
        },
        secondary: {
          DEFAULT: "#64748b",
          foreground: "#ffffff",
        },
        surface: "#ffffff",
        background: "#f8fafc",
      },
      maxWidth: {
        dashboard: "1280px",
      },
    },
  },
  plugins: [],
};

export default config;
