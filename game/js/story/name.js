// What is your name? Oda writes it on the label of your bag. The menus own the paper label (js/ui/label.js: ui.label({suggest}) -> name, also in the settings); without them a name that fits is taken.
//   askName(story) -> Promise<name>      cleanName(text) -> a tidy name or ''      NAMES = proposals that no person of the story has
// The name lives in story.flags.name (saved) and in game.player.name. Event 'name' {name, was}.
export const NAMES = ['Rowan', 'Wren', 'Linden', 'Juniper', 'Ash', 'Perry', 'Marlow', 'Robin', 'Bay', 'Emery'];
/** Letters, a hyphen, an apostrophe and single spaces. Anything else is dropped. */
export function cleanName(t) { return String(t ?? '').normalize('NFC').replace(/[^\p{L}\p{M}\p{N}' -]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 14).trim(); }
export async function askName(S) {
  const suggest = S.flags.name || NAMES[Math.floor(Math.random() * NAMES.length)]; let n = '';
  try { n = await S.g.ui?.label?.({ suggest }); } catch (e) { console.error('label: ' + (e?.stack || e)); }
  return cleanName(typeof n === 'string' ? n : '') || suggest;
}
