import { t } from './i18n.js';
import { Header, Publication } from './components.js';
export function render(lang, item) {
  const lines = [Header(t(lang,'site.title')),`<a href="/">${t(lang,'nav.home')}</a>`];
  lines.push(Publication(item.title,t(lang,'actions.read')));
  lines.push(t(lang,`status.${item.status}`),t(lang,`division.${item.division}`));
  return lines.join('\n');
}
