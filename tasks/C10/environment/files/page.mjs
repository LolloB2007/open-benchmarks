const locales = {
  en: { title: "Volunteer shifts", reserve: "Reserve" },
  it: { title: "Turni di volontariato", reserve: "Prenota" },
};

export function render(locale = window.navigator.language.slice(0, 2)) {
  const ui = locales[locale] ?? locales.en;
  return `<main><h1>${ui.title}</h1><button id="reserve">${ui.reserve}</button></main>`;
}

export function mount(document, storage) {
  const locale = storage.getItem("desk.locale");
  document.querySelector("#app").innerHTML = render(locale);
  document.querySelector("#reserve").addEventListener("click", () => {
    document.dispatchEvent(new Event("reserve"));
  });
}
