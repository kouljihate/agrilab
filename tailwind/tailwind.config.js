/** Tailwind CSS + daisyUI config for AgriLab. Build: npm run css */
const path = require("path");
const daisyui = require("daisyui");

module.exports = {
  content: [
    path.join(__dirname, "../app.py"),
    path.join(__dirname, "../core/**/*.py"),
    path.join(__dirname, "../ui/**/*.py"),
  ],
  corePlugins: { preflight: false },
  theme: {
    extend: {
      fontFamily: {
        sans: ["Comfortaa", "sans-serif"],
      },
    },
  },
  plugins: [daisyui],
  daisyui: {
    logs: false,
    themes: [
      {
        agrilab: {
          primary: "#16a34a",
          "primary-content": "#ffffff",
          secondary: "#a3e635",
          "secondary-content": "#0b3d2e",
          accent: "#a3e635",
          "accent-content": "#0b3d2e",
          neutral: "#0b3d2e",
          "neutral-content": "#eaffd6",
          "base-100": "#ffffff",
          "base-200": "#f1f7f0",
          "base-300": "#dcebdc",
          "base-content": "#0f1f17",
          info: "#0ea5e9",
          success: "#16a34a",
          warning: "#f59e0b",
          error: "#dc2626",
          "--rounded-box": "1.25rem",
          "--rounded-btn": "999px",
          "--rounded-badge": "999px",
          "--animation-btn": "0.18s",
          "--animation-input": "0.18s",
          "--btn-focus-scale": "0.98",
          "--border-btn": "1px",
          "--tab-radius": "0.75rem",
        },
      },
    ],
  },
};
