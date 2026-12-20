(() => {
  const key = "portfolio-theme";
  const root = document.documentElement;
  const preference = matchMedia("(prefers-color-scheme: dark)");
  let choice;
  try {
    choice = localStorage.getItem(key);
  } catch {
    // The current page can still switch themes if storage is disabled.
  }

  const applyTheme = () => {
    if (choice === "dark" || choice === "light") root.dataset.theme = choice;
    else delete root.dataset.theme;

    const button = document.getElementById("theme-toggle");
    if (button) {
      button.setAttribute("aria-checked", String(choice ? choice === "dark" : preference.matches));
    }
  };

  if (choice !== "dark" && choice !== "light") choice = null;
  applyTheme();

  document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("theme-toggle");
    button.hidden = false;
    applyTheme();
    button.addEventListener("click", () => {
      choice = button.getAttribute("aria-checked") === "true" ? "light" : "dark";
      try {
        localStorage.setItem(key, choice);
      } catch {
        // Keep the new choice for this page.
      }
      applyTheme();
    });
    preference.addEventListener("change", applyTheme);
    window.addEventListener("storage", (event) => {
      if (event.key === key || event.key === null) {
        choice = event.newValue === "dark" || event.newValue === "light" ? event.newValue : null;
        applyTheme();
      }
    });
  });
})();
