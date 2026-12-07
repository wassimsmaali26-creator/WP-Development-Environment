// Décors et clichés de l'épisode 1 (Japon) : petites fonctions de dessin.
// Les scènes (histoire, galères, solutions) sont dans scenes.js.

const rnd = i => { const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };
let GID = 0;
function vgrad(top, bottom, x = 0, y = 0, w = 1080, h = 1920, op = 1) {
  const id = 'g' + (GID++);
  return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${top}"/><stop offset="1" stop-color="${bottom}"/></linearGradient></defs><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${id})" opacity="${op}"/>`;
}
function planks(y, c1, c2, h = 700) {
  let s = `<rect x="0" y="${y}" width="1080" height="${h}" fill="${c1}"/>`;
  for (let i = 0; i < 9; i++) s += `<line x1="0" y1="${y + 26 + i * 52}" x2="1080" y2="${y + 26 + i * 52}" stroke="${c2}" stroke-width="4"/>`;
  for (let r = 0; r < 9; r++) for (let j = 0; j < 4; j++) { const x = (rnd(r * 7 + j) * 1080) | 0; s += `<line x1="${x}" y1="${y + r * 52}" x2="${x}" y2="${y + 26 + r * 52}" stroke="${c2}" stroke-width="4"/>`; }
  return s + `<rect x="0" y="${y}" width="1080" height="10" fill="#000" opacity=".15"/>`;
}
function tatami(y) {
  let s = `<rect x="0" y="${y}" width="1080" height="700" fill="#C9C78A"/>`;
  for (let i = 0; i < 14; i++) s += `<line x1="0" y1="${y + 12 + i * 14}" x2="1080" y2="${y + 12 + i * 14}" stroke="#B5B276" stroke-width="3"/>`;
  s += `<rect x="0" y="${y + 160}" width="1080" height="18" fill="#3E5A3A"/><rect x="520" y="${y}" width="18" height="160" fill="#3E5A3A"/>`;
  return s + `<rect x="0" y="${y}" width="1080" height="10" fill="#000" opacity=".15"/>`;
}
function cloud(x, y, k = 1, op = 0.95) {
  return `<g transform="translate(${x} ${y}) scale(${k})" opacity="${op}"><ellipse cx="0" cy="0" rx="90" ry="40" fill="#fff"/><circle cx="-40" cy="-20" r="42" fill="#fff"/><circle cx="25" cy="-34" r="52" fill="#fff"/><ellipse cx="0" cy="18" rx="110" ry="18" fill="#E6F2FF"/></g>`;
}
function building(x, y, w, h, col, win, seed, lit = 0.6, t = 0) {
  let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${col}"/>`;
  const cols = Math.max(2, Math.floor(w / 46)), rows = Math.floor(h / 56), cw = w / cols;
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
    const on = rnd(seed * 31 + i * 7 + j * 13 + Math.floor(t * 0.5) * (rnd(seed + i + j) > 0.93 ? 1 : 0)) < lit;
    s += `<rect x="${x + i * cw + cw * 0.22}" y="${y + 18 + j * 56}" width="${cw * 0.56}" height="30" rx="3" fill="${win}" opacity="${on ? 0.9 : 0.18}"/>`;
  }
  return s;
}
function tree(x, y, k = 1, pink = true) {
  let s = `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-14,0 L-8,-170 Q-40,-220 -90,-230 M-8,-170 Q20,-230 70,-250 M-8,-150 L10,-260" stroke="#6B4A3A" stroke-width="22" fill="none" stroke-linecap="round"/>`;
  [[-90, -250, 80], [70, -270, 85], [10, -320, 95], [-40, -300, 70], [110, -220, 60], [-120, -200, 55]].forEach(([a, b, r], i) => {
    s += `<circle cx="${a}" cy="${b}" r="${r}" fill="${pink ? '#FFC4D6' : '#6FBF73'}"/><circle cx="${a - r * 0.3}" cy="${b - r * 0.3}" r="${r * 0.55}" fill="${pink ? '#FFD9E5' : '#8AD58D'}"/>`;
  });
  return s + `</g>`;
}
function lantern(x, y, k, lt, i) {
  const sw = Math.sin(lt * 2 + i) * 5;
  return `<g transform="translate(${x} ${y}) rotate(${sw}) scale(${k})"><line x1="0" y1="-40" x2="0" y2="-10" stroke="#333" stroke-width="3"/><rect x="-14" y="-12" width="28" height="8" fill="#333"/><ellipse cx="0" cy="26" rx="28" ry="38" fill="#E94B3C"/><ellipse cx="0" cy="26" rx="28" ry="38" fill="none" stroke="#B5302A" stroke-width="3"/><path d="M-26,14 H26 M-27,26 H27 M-26,38 H26" stroke="#B5302A" stroke-width="2"/><ellipse cx="-8" cy="16" rx="8" ry="16" fill="#FFB199" opacity=".6"/><rect x="-14" y="62" width="28" height="8" fill="#333"/></g>`;
}
function torii(x, y, k) {
  const c = '#D8392B', d = '#1E1E1E';
  return `<g transform="translate(${x} ${y}) scale(${k})"><rect x="-230" y="-520" width="44" height="520" fill="${c}"/><rect x="186" y="-520" width="44" height="520" fill="${c}"/><rect x="-236" y="-30" width="56" height="30" fill="${d}"/><rect x="180" y="-30" width="56" height="30" fill="${d}"/><rect x="-270" y="-470" width="540" height="34" fill="${c}"/><rect x="-20" y="-540" width="40" height="70" fill="${c}"/><path d="M-330,-560 Q0,-530 330,-560 L320,-600 Q0,-570 -320,-600 Z" fill="${c}"/><path d="M-340,-600 Q0,-570 340,-600 L335,-622 Q0,-592 -335,-622 Z" fill="${d}"/></g>`;
}
function rays(cx, cy, rot, col, op) {
  let s = `<g transform="rotate(${rot} ${cx} ${cy})" opacity="${op}">`;
  for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8, b = a + Math.PI / 16; s += `<path d="M${cx},${cy} L${cx + 1600 * Math.cos(a)},${cy + 1600 * Math.sin(a)} L${cx + 1600 * Math.cos(b)},${cy + 1600 * Math.sin(b)} Z" fill="${col}"/>`; }
  return s + `</g>`;
}
function confetti(lt, n = 60) {
  let s = '';
  const cols = ['#FF9A2E', '#E94B5A', '#F2B830', '#4B8BE0', '#2E9E5B', '#fff'];
  for (let i = 0; i < n; i++) {
    const x = 540 + (rnd(i) - 0.5) * 1200 * Math.min(1, lt * 3), y = 980 - 500 * Math.min(1, lt * 4) * rnd(i + 3) + 900 * lt * lt;
    s += `<rect x="${x}" y="${y}" width="18" height="10" fill="${cols[i % 6]}" transform="rotate(${lt * 400 + i * 30} ${x} ${y})"/>`;
  }
  return s;
}
function birds(lt, y0) {
  let s = '';
  for (let i = 0; i < 4; i++) { const x = (lt * 70 + i * 90) % 1300 - 100, y = y0 + i * 26 + Math.sin(lt * 3 + i) * 8, f = Math.sin(lt * 10 + i) * 10; s += `<path d="M${x - 20},${y - f} Q${x - 8},${y - 8} ${x},${y} Q${x + 8},${y - 8} ${x + 20},${y - f}" stroke="#3A2A3A" stroke-width="5" fill="none" stroke-linecap="round"/>`; }
  return s;
}

// --- Clichés du Japon ---
function maneki(x, y, k, lt) { // chat porte-bonheur qui agite la patte
  const a = Math.sin(lt * 6) * 25;
  return `<g transform="translate(${x} ${y}) scale(${k})"><ellipse cx="0" cy="-40" rx="38" ry="40" fill="#fff" stroke="#333" stroke-width="3"/><circle cx="0" cy="-100" r="34" fill="#fff" stroke="#333" stroke-width="3"/><path d="M-30,-120 L-24,-146 L-8,-128 Z M30,-120 L24,-146 L8,-128 Z" fill="#fff" stroke="#333" stroke-width="3"/><path d="M-26,-128 L-22,-140 L-14,-130 Z M26,-128 L22,-140 L14,-130 Z" fill="#F7A1A1"/><path d="M-16,-102 q6,-6 12,0 M4,-102 q6,-6 12,0" stroke="#333" stroke-width="3" fill="none"/><path d="M-6,-88 q6,6 12,0" stroke="#333" stroke-width="3" fill="none"/><rect x="-30" y="-74" width="60" height="10" rx="5" fill="#E94B3C"/><circle cx="0" cy="-60" r="9" fill="#F2C230"/><ellipse cx="0" cy="-30" rx="20" ry="16" fill="#F2C230"/><text x="0" y="-24" text-anchor="middle" font-size="16" font-weight="900" fill="#8A5A10">千万</text><g transform="rotate(${-a} 30 -70)"><ellipse cx="38" cy="-100" rx="12" ry="22" fill="#fff" stroke="#333" stroke-width="3"/></g><ellipse cx="-20" cy="-4" rx="14" ry="8" fill="#fff" stroke="#333" stroke-width="3"/></g>`;
}
function koinobori(x, y, lt) { // carpes en tissu sur un mât
  let s = `<line x1="${x}" y1="${y}" x2="${x}" y2="${y - 360}" stroke="#8A6A4A" stroke-width="8"/><circle cx="${x}" cy="${y - 366}" r="10" fill="#F2C230"/>`;
  [['#1F3B8A', 120], ['#E94B3C', 100], ['#F28AB2', 80]].forEach(([c, L], i) => {
    const yy = y - 330 + i * 70, w = Math.sin(lt * 4 + i) * 10;
    s += `<path d="M${x},${yy} Q${x + L / 2},${yy - 18 + w} ${x + L},${yy + w} L${x + L - 18},${yy + 22 + w} L${x + L},${yy + 44 + w} Q${x + L / 2},${yy + 50 + w} ${x},${yy + 40} Z" fill="${c}"/><circle cx="${x + 18}" cy="${yy + 18}" r="8" fill="#fff"/><circle cx="${x + 18}" cy="${yy + 18}" r="4" fill="#111"/>`;
    for (let j = 1; j < 4; j++) s += `<path d="M${x + j * L / 4},${yy + 8 + w * j / 4} q10,12 0,24" stroke="#fff" stroke-width="3" fill="none" opacity=".6"/>`;
  });
  return s;
}
function onigiri(x, y, k = 1) {
  return `<g transform="translate(${x} ${y}) scale(${k})"><path d="M0,-44 Q30,-40 40,0 Q40,12 0,12 Q-40,12 -40,0 Q-30,-40 0,-44 Z" fill="#fff" stroke="#DDD" stroke-width="3"/><rect x="-20" y="-16" width="40" height="28" rx="4" fill="#1E3A2A"/></g>`;
}
function cupNoodle(x, y, lt) {
  let s = `<path d="M${x - 34},${y - 80} L${x + 34},${y - 80} L${x + 26},${y} L${x - 26},${y} Z" fill="#fff"/><rect x="${x - 34}" y="${y - 62}" width="68" height="22" fill="#E94B3C"/><text x="${x}" y="${y - 45}" text-anchor="middle" font-size="16" font-weight="900" fill="#fff">ラーメン</text><rect x="${x - 38}" y="${y - 88}" width="76" height="10" rx="3" fill="#C9C2B0"/><line x1="${x + 10}" y1="${y - 88}" x2="${x + 40}" y2="${y - 140}" stroke="#C9965E" stroke-width="5"/><line x1="${x + 18}" y1="${y - 88}" x2="${x + 52}" y2="${y - 136}" stroke="#C9965E" stroke-width="5"/>`;
  for (let i = 0; i < 3; i++) { const p = (lt * 0.6 + i / 3) % 1; s += `<path d="M${x - 14 + i * 14},${y - 96 - p * 80} q8,-10 0,-20 q-8,-10 0,-20" stroke="#fff" stroke-width="4" fill="none" opacity="${0.6 * (1 - p)}"/>`; }
  return s;
}
function sakeBarrels(x, y) {
  let s = '';
  [[0, 0], [110, 0], [55, -100]].forEach(([dx, dy]) => {
    const bx = x + dx, by = y + dy;
    s += `<rect x="${bx}" y="${by - 100}" width="104" height="100" rx="14" fill="#F4F1EA" stroke="#C9B48A" stroke-width="4"/><rect x="${bx}" y="${by - 92}" width="104" height="10" fill="#2F5FA8"/><rect x="${bx}" y="${by - 18}" width="104" height="10" fill="#2F5FA8"/><text x="${bx + 52}" y="${by - 36}" text-anchor="middle" font-size="44" font-weight="900" fill="#1A1428">酒</text>`;
  });
  return s;
}
function pagoda(x, y, k, col) {
  let s = `<g transform="translate(${x} ${y}) scale(${k})" fill="${col}"><rect x="-4" y="-420" width="8" height="80"/>`;
  for (let i = 0; i < 5; i++) { const w = 120 - i * 16, yy = -i * 70; s += `<rect x="${-w * 0.35}" y="${yy - 50}" width="${w * 0.7}" height="50"/><path d="M${-w},${yy - 46} Q0,${yy - 76} ${w},${yy - 46} L${w * 0.7},${yy - 60} L${-w * 0.7},${yy - 60} Z"/>`; }
  return s + `</g>`;
}
function bonsai(x, y) {
  return `<g transform="translate(${x} ${y})"><rect x="-50" y="-30" width="100" height="30" rx="6" fill="#4E5A8A"/><path d="M0,-30 Q-20,-70 10,-100 Q30,-120 0,-150" stroke="#6B4A3A" stroke-width="12" fill="none"/><ellipse cx="-30" cy="-100" rx="44" ry="22" fill="#3E8E5A"/><ellipse cx="34" cy="-130" rx="40" ry="20" fill="#4FA36A"/><ellipse cx="-6" cy="-160" rx="34" ry="18" fill="#3E8E5A"/></g>`;
}
function cat(x, y, lt) {
  const tail = Math.sin(lt * 3) * 12;
  return `<g transform="translate(${x} ${y})"><path d="M30,-10 q30,${-20 + tail} 20,${-50 + tail}" stroke="#F2A25A" stroke-width="10" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-26" rx="34" ry="28" fill="#F2A25A"/><circle cx="-22" cy="-60" r="22" fill="#F2A25A"/><path d="M-38,-74 L-36,-94 L-24,-80 Z M-10,-78 L-6,-96 L2,-76 Z" fill="#F2A25A"/><path d="M-30,-62 q4,-4 8,0 M-18,-62 q4,-4 8,0" stroke="#333" stroke-width="3" fill="none"/></g>`;
}

