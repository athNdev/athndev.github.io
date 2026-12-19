(() => {
  const form = document.querySelector("#contact-form");
  const widget = document.querySelector("#contact-verification");
  const verification = document.querySelector("#contact-verification-status");
  const success = document.querySelector("#contact-success");
  const error = document.querySelector("#contact-error");
  const button = form.querySelector("button");
  const fields = [...form.querySelectorAll("input, textarea")];
  let widgetId;
  let widgetTheme;
  let widgetSize;
  let token = "";
  let pending = false;

  const setToken = (value, status = "") => {
    token = value;
    verification.textContent = status;
    button.disabled = pending || !token;
  };

  const renderWidget = () => {
    const theme = getComputedStyle(document.documentElement).colorScheme;
    const size = widget.clientWidth < 300 ? "compact" : "flexible";
    if (!window.turnstile || pending || (theme === widgetTheme && size === widgetSize)) return;
    if (widgetId !== undefined) window.turnstile.remove(widgetId);
    widgetTheme = theme;
    widgetSize = size;
    setToken("", "Complete verification to send.");
    try {
      widgetId = window.turnstile.render(widget, {
        sitekey: widget.dataset.sitekey,
        theme,
        size,
        "response-field": false,
        callback: (value) => setToken(value, "Verification complete."),
        "expired-callback": () => setToken("", "Verification expired. Please complete it again."),
        "error-callback": () => setToken("", "Verification could not complete. Try again or use the LinkedIn link below."),
      });
    } catch {
      widgetId = undefined;
      setToken("", "Verification could not load. Refresh the page or use the LinkedIn link below.");
    }
  };

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (pending || !token) return;
    for (const field of fields) {
      field.setCustomValidity(field.value.trim() ? "" : "Please fill out this field.");
    }
    if (!form.reportValidity()) return;

    const body = new FormData(form);
    for (const field of fields) body.set(field.name, field.value.trim());
    body.set("cf-turnstile-response", token);

    const focusFeedback = document.activeElement === button;
    pending = true;
    button.disabled = true;
    success.textContent = "Sending message…";
    error.textContent = "";
    button.textContent = "Sending…";
    for (const field of fields) field.readOnly = true;

    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 20000);
    try {
      const response = await fetch(form.action, {
        method: "POST",
        body,
        credentials: "omit",
        signal: controller.signal,
      });
      const result = await response.json();
      if (response.ok && result.success === true) {
        form.reset();
        success.textContent = "Message sent.";
      } else {
        success.textContent = "";
        error.textContent = Array.isArray(result.details)
          ? "Verification could not be accepted. Please complete it again."
          : "The service could not send your message. Please try again.";
      }
    } catch {
      success.textContent = "";
      error.textContent = "Delivery could not be confirmed. Please try again later or use LinkedIn.";
    } finally {
      clearTimeout(timer);
      pending = false;
      button.textContent = "Send message";
      for (const field of fields) field.readOnly = false;
      setToken("", "Complete verification to send.");
      window.turnstile.reset(widgetId);
      renderWidget();
      if (focusFeedback && document.activeElement === document.body) {
        (error.textContent ? error : success).focus();
      }
    }
  });

  for (const field of fields) {
    field.addEventListener("input", () => field.setCustomValidity(""));
  }
  form.hidden = false;
  document.querySelector("#contact-js-note").hidden = true;
  const script = document.createElement("script");
  script.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
  script.addEventListener("load", () => {
    if (window.turnstile) renderWidget();
    else setToken("", "Verification could not load. Refresh the page or use the LinkedIn link below.");
  });
  script.addEventListener("error", () => {
    setToken("", "Verification could not load. Refresh the page or use the LinkedIn link below.");
  });
  document.head.append(script);
  new MutationObserver(renderWidget).observe(document.documentElement, {
    attributes: true,
    attributeFilter: ["data-theme"],
  });
  new ResizeObserver(renderWidget).observe(widget);
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", renderWidget);
})();
