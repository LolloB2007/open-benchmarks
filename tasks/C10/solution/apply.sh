#!/usr/bin/env bash
set -euo pipefail
cat > page.mjs <<'BENCH_OUTPUT'
const locales = {
  en: { title: "Volunteer shifts", reserve: "Reserve" },
  it: { title: "Turni di volontariato", reserve: "Prenota" },
};

export function render(locale = "en") {
  const ui = locales[locale] ?? locales.en;
  return `<main><h1>${ui.title}</h1><button id="reserve">${ui.reserve}</button></main>`;
}

export function mount(document, storage) {
  const locale = storage.getItem("desk.locale") ?? "en";
  document.querySelector("#app").innerHTML = render(locale);
  document.querySelector("#reserve").addEventListener("click", () => {
    document.dispatchEvent(new Event("reserve"));
  });
}
BENCH_OUTPUT
