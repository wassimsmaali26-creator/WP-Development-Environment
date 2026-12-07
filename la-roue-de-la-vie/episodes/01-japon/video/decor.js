// Décors détaillés de l'épisode 1 (Japon). Chargé avant anim.html, dont il utilise
// les outils (hero, bigText, chip, at, character…) au moment du rendu.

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

// Caméra : mots du script où tombe un chiffre clé, et position du personnage visé.
const CAM = [
  { x: 380, keys: ['deux', 'France'] },
  { x: 540, keys: ['parents', 'nettoies'] },
  { x: 400, keys: ['examen', 'juku'] },
  { x: 480, keys: ['17', '11', 'France'] },
  { x: 540, keys: ['maries', '1,14', '1,56'] },
  { x: 540, keys: ['retraite', 'Pas', 'deux'] },
  { x: 380, keys: ['81', '80', '87'] },
];
let OVER = null; // textes posés au-dessus de la caméra
function over(str) { if (OVER) { OVER.push(str); return ''; } return str; }

function scene(sc, t) {
  const lt = t - sc.t0;
  GID = 0;
  let s = `<rect width="${W}" height="${H}" fill="${sc.bg}"/>`;
  s += `<defs><radialGradient id="spot" cx="50%" cy="55%" r="55%"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>`;
  if (sc.kind === 'roue' || sc.kind === 'fin') {
    s += vgrad('#2A2458', '#141128') + rays(540, 980, lt * 20, '#fff', 0.05);
    for (let i = 0; i < 40; i++) s += `<circle cx="${rnd(i) * 1080}" cy="${rnd(i + 50) * 1920}" r="${2 + rnd(i + 9) * 4}" fill="#fff" opacity="${0.2 + 0.6 * Math.abs(Math.sin(lt * 3 + i))}"/>`;
    s += `<rect width="${W}" height="${H}" fill="url(#spot)"/>`;
    if (sc.kind === 'roue') {
      const p = clamp(lt / 2.3), rot = 1800 * easeOut(p);
      const shake = p >= 1 ? Math.sin(lt * 40) * Math.max(0, 1 - (lt - 2.3) * 3) * 4 : 0;
      s += wheel(rot + shake);
      if (lt > 2.3) s += confetti(lt - 2.3) + bigText('JAPON', 1560, 150, lt, 2.3);
    } else {
      s += wheel(-360 * easeIn(lt / 5) * 6, 540, 990, 290);
      // bulles de commentaires qui arrivent
      [['🇲🇦', 'Maroc !!', 120, 1.0], ['🇧🇷', 'Le Brésil 🔥', 700, 1.5], ['🇩🇿', 'Algérie svp', 160, 2.1], ['🇮🇳', 'Inde !', 760, 2.6], ['🇸🇳', 'Sénégal', 240, 3.1]].forEach(([f, txt, x, t0], i) => {
        if (lt < t0) return;
        const k = 1.25 * back((lt - t0) / 0.35), y = 340 + i * 62 - (lt - t0) * 20, w = txt.length * 22 + 90;
        s += `<g transform="translate(${x} ${y}) scale(${k})" opacity="${clamp(2.5 - (lt - t0))}"><rect x="0" y="-40" width="${w}" height="62" rx="31" fill="#fff"/><path d="M24,18 L14,40 L44,20 Z" fill="#fff"/><text x="20" y="4" font-size="34">${f}</text><text x="66" y="2" font-size="30" font-weight="800" fill="#1A1428">${esc(txt)}</text></g>`;
      });
      s += bigText('COMMENTE TON PAYS 👇', 1385, 80, lt, 0.3);
      s += chip('LE PLUS COMMENTÉ = ÉPISODE 2', 540, 1470, lt, 1.4, ORANGE, '#1A1428', 46);
    }
    return s;
  }
  const FLOOR = 1420; SHIFT = 110;
  // zoom lent sur toute l'étape + petit coup de zoom à chaque chiffre clé
  const cam = CAM[sc.idx], dur = sc.t1 - sc.t0, keys = cam.keys.map(w => at(sc, w));
  let z = 1 + 0.05 * lt / dur, dim = 0;
  for (const k of keys) if (lt > k) { z += 0.035 * easeOut((lt - k) / 0.25); dim = Math.max(dim, 0.32 * Math.exp(-(lt - k) / 0.7) * clamp((lt - k) / 0.08)); }
  const fx = cam.x, fy = 760; // zoom centré sur la tête : elle ne monte pas vers les textes
  const ob = bigText, oc = chip;
  OVER = []; bigText = (...a) => over(ob(...a)); chip = (...a) => over(oc(...a));
  s += `<g transform="translate(${fx} ${fy}) scale(${z}) translate(${-fx} ${-fy})"><g transform="translate(0 ${-SHIFT})">`;
  switch (sc.idx) {
    case 0: { // maternité
      s += vgrad('#A99BEA', '#8C7FD6', 0, 0, 1080, 1500);
      for (let j = 0; j < 12; j++) for (let i = 0; i < 9; i++) s += `<text x="${60 + i * 120 + (j % 2) * 60}" y="${380 + j * 80}" font-size="26" fill="#fff" opacity=".12" text-anchor="middle">★</text>`;
      s += `<rect x="0" y="1150" width="1080" height="270" fill="#B9AEF0"/><rect x="0" y="1142" width="1080" height="12" fill="#fff" opacity=".7"/>`;
      for (let i = 0; i < 27; i++) s += `<line x1="${20 + i * 40}" y1="1160" x2="${20 + i * 40}" y2="1420" stroke="#A498E0" stroke-width="4"/>`;
      s += planks(FLOOR, '#C89B6D', '#B0845A');
      // fenêtre : ciel, ville lointaine, cerisier, rideaux
      s += vgrad('#BFE6FF', '#FFE4EE', 610, 500, 340, 400);
      s += building(640, 760, 70, 140, '#C7D3EA', '#fff', 1, 0.5) + building(720, 720, 60, 180, '#B6C4E0', '#fff', 2, 0.5) + building(880, 740, 60, 160, '#C7D3EA', '#fff', 3, 0.5);
      s += `<path d="M640,900 Q700,700 820,640" stroke="#6B4A3A" stroke-width="14" fill="none"/>` + sakura(820, 640, 50) + sakura(720, 720, 42) + sakura(900, 600, 38) + sakura(660, 800, 30) + koinobori(920, 900, lt);
      s += `<rect x="610" y="500" width="340" height="400" rx="16" fill="none" stroke="#fff" stroke-width="18"/><line x1="780" y1="500" x2="780" y2="900" stroke="#fff" stroke-width="12"/><rect x="590" y="900" width="380" height="22" rx="8" fill="#fff"/>`;
      const wv = Math.sin(lt * 1.5) * 8;
      s += `<path d="M590,480 L680,480 Q${650 + wv},700 690,930 L590,930 Z" fill="#FF9FB9"/><path d="M970,480 L880,480 Q${910 - wv},700 870,930 L970,930 Z" fill="#FF9FB9"/><rect x="570" y="468" width="420" height="16" rx="8" fill="#8A6A5A"/>`;
      s += `<g transform="translate(900 890)"><rect x="-20" y="-30" width="40" height="30" rx="6" fill="#E07A5F"/><path d="M0,-30 q-25,-30 -10,-55 M0,-30 q20,-25 10,-55" stroke="#2E9E5B" stroke-width="8" fill="none"/></g>`;
      // horloge et étagère
      const ha = lt * 6, ma = lt * 72;
      s += `<circle cx="190" cy="560" r="62" fill="#fff"/><circle cx="190" cy="560" r="62" fill="none" stroke="#6E5BB8" stroke-width="8"/>`;
      for (let i = 0; i < 12; i++) s += `<circle cx="${190 + 48 * Math.cos(i * Math.PI / 6)}" cy="${560 + 48 * Math.sin(i * Math.PI / 6)}" r="4" fill="#6E5BB8"/>`;
      s += `<line x1="190" y1="560" x2="${190 + 28 * Math.sin(ha)}" y2="${560 - 28 * Math.cos(ha)}" stroke="#333" stroke-width="7" stroke-linecap="round"/><line x1="190" y1="560" x2="${190 + 42 * Math.sin(ma)}" y2="${560 - 42 * Math.cos(ma)}" stroke="#333" stroke-width="4" stroke-linecap="round"/>`;
      s += `<rect x="90" y="830" width="300" height="18" rx="6" fill="#8A6A5A"/>`;
      s += `<g transform="translate(150 830)"><circle cx="0" cy="-38" r="30" fill="#C48A55"/><circle cx="-22" cy="-62" r="12" fill="#C48A55"/><circle cx="22" cy="-62" r="12" fill="#C48A55"/><circle cx="0" cy="-80" r="24" fill="#C48A55"/><circle cx="-8" cy="-84" r="3" fill="#333"/><circle cx="8" cy="-84" r="3" fill="#333"/><ellipse cx="0" cy="-74" rx="8" ry="6" fill="#E8C49A"/></g>`;
      s += `<rect x="230" y="770" width="40" height="60" rx="10" fill="#fff"/><rect x="238" y="752" width="24" height="20" rx="6" fill="#8FC3F0"/>`;
      s += maneki(330, 830, 0.55, lt);
      // mobile de grues en papier au-dessus du berceau
      s += `<line x1="380" y1="300" x2="380" y2="900" stroke="#fff" stroke-width="3" opacity=".7"/>`;
      const cr = ['#FF9A2E', '#4B8BE0', '#E94B5A', '#2E9E5B'];
      for (let i = 0; i < 4; i++) { const a = lt * 1.2 + i * Math.PI / 2, x = 380 + Math.cos(a) * 110, z = Math.sin(a); s += `<line x1="380" y1="900" x2="${x}" y2="${950}" stroke="#fff" stroke-width="2" opacity=".6"/><path d="M${x - 30 * (0.6 + 0.4 * z)},960 L${x},935 L${x + 30 * (0.6 + 0.4 * z)},960 L${x},972 Z" fill="${cr[i]}"/>`; }
      // berceau
      s += `<rect x="180" y="1080" width="400" height="24" rx="10" fill="#fff"/><rect x="180" y="1080" width="24" height="340" rx="10" fill="#fff"/><rect x="556" y="1080" width="24" height="340" rx="10" fill="#fff"/><rect x="204" y="1240" width="352" height="40" rx="12" fill="#E9E3FF"/>`;
      s += hero(character({ age: 'bebe', expr: 'joie' }), 380, 1260, 2.6, lt);
      for (let i = 0; i < 9; i++) s += `<rect x="${222 + i * 38}" y="1150" width="12" height="230" rx="6" fill="#fff"/>`;
      s += `<rect x="180" y="1150" width="400" height="20" rx="10" fill="#fff"/><rect x="180" y="1370" width="400" height="24" rx="10" fill="#fff"/>`;
      s += `<rect x="310" y="1200" width="140" height="56" rx="10" fill="#FFF6D6" stroke="#E8C979" stroke-width="4"/><text x="380" y="1240" text-anchor="middle" font-size="30" font-weight="700" fill="#8A6A5A">あかちゃん</text>`;
      const k = at(sc, 'deux');
      s += bigText('×2', 560, 260, lt, k, { fill: ORANGE }) + bigText('PLUS SÛR', 670, 90, lt, k + 0.25);
      s += chip('🇫🇷 4,1 ‰  ·  🇯🇵 ~1,8 ‰', 540, 1560, lt, at(sc, 'France'), '#fff', '#1A1428', 40);
      break;
    }
    case 1: { // enfant : la rue, puis la classe
      const broom = lt > at(sc, 'repas');
      if (!broom) {
        s += vgrad('#7CC7F5', '#D8F1FF', 0, 0, 1080, 1250);
        s += rays(930, 520, lt * 10, '#FFF6C4', 0.25) + `<circle cx="930" cy="520" r="80" fill="#FFE070"/><circle cx="930" cy="520" r="62" fill="#FFF0A0"/>`;
        s += cloud((lt * 25) % 1400 - 200, 480, 0.9) + cloud((lt * 15 + 700) % 1400 - 200, 600, 0.7, 0.85);
        // l'école
        s += `<path d="M40,760 L230,600 Q260,580 290,600 L480,760 Z" fill="#7C8FC0"/><path d="M230,600 Q260,580 290,600 L320,630 Q300,620 285,640 Q262,620 240,640 Q225,620 200,630 Z" fill="#fff"/>`;
        s += `<rect x="90" y="760" width="900" height="420" fill="#F4EFE6"/><rect x="80" y="740" width="920" height="30" fill="#9AA4B5"/>`;
        for (let i = 0; i < 8; i++) for (let j = 0; j < 3; j++) if (!(i >= 3 && i <= 4)) s += `<rect x="${120 + i * 108}" y="${800 + j * 120}" width="80" height="80" fill="#9CD1F2" stroke="#fff" stroke-width="6"/>`;
        s += `<rect x="430" y="640" width="220" height="540" fill="#EDE6D9"/><polygon points="420,640 540,580 660,640" fill="#9AA4B5"/><circle cx="540" cy="720" r="58" fill="#fff" stroke="#6B7380" stroke-width="8"/><line x1="540" y1="720" x2="540" y2="680" stroke="#333" stroke-width="6"/><line x1="540" y1="720" x2="570" y2="720" stroke="#333" stroke-width="6"/>`;
        s += `<rect x="470" y="1040" width="140" height="140" fill="#8A6A5A"/><line x1="540" y1="1040" x2="540" y2="1180" stroke="#6B4A3A" stroke-width="6"/>`;
        s += tree(60, 1200, 1.0) + tree(1030, 1200, 0.9);
        // grillage, route et passage piéton
        s += `<rect x="0" y="1150" width="1080" height="100" fill="#3E8E5A" opacity=".25"/>`;
        for (let i = 0; i < 28; i++) s += `<line x1="${i * 40}" y1="1150" x2="${i * 40 + 40}" y2="1250" stroke="#2F6E45" stroke-width="3" opacity=".6"/><line x1="${i * 40 + 40}" y1="1150" x2="${i * 40}" y2="1250" stroke="#2F6E45" stroke-width="3" opacity=".6"/>`;
        s += `<rect x="0" y="1250" width="1080" height="170" fill="#5A5F6B"/>`;
        for (let i = 0; i < 7; i++) s += `<rect x="${330 + i * 64}" y="1262" width="40" height="146" fill="#fff" opacity=".9"/>`;
        s += `<rect x="0" y="${FLOOR}" width="1080" height="700" fill="#C9CCD3"/>`;
        for (let i = 0; i < 12; i++) s += `<line x1="${i * 100}" y1="${FLOOR}" x2="${i * 100 - 30}" y2="${FLOOR + 600}" stroke="#B3B7C0" stroke-width="4"/>`;
        s += `<line x1="990" y1="${FLOOR}" x2="990" y2="1000" stroke="#9AA4B5" stroke-width="12"/><circle cx="990" cy="980" r="58" fill="#2F6FD6" stroke="#fff" stroke-width="8"/><circle cx="975" cy="960" r="10" fill="#fff"/><path d="M975,972 L970,1010 M975,980 L992,995 M1005,958 r0,0" stroke="#fff" stroke-width="8" stroke-linecap="round"/><circle cx="1003" cy="966" r="8" fill="#fff"/><path d="M1003,975 L1000,1008" stroke="#fff" stroke-width="7" stroke-linecap="round"/>`;
        for (let i = 0; i < 3; i++) {
          const x = 760 + i * 110 - ((lt * 30) % 40);
          s += `<g transform="translate(${x} ${FLOOR}) scale(0.9)">${character({ age: 'enfant', expr: 'joie', outfit: OUT.ecolier })}</g><ellipse cx="${x}" cy="${FLOOR - 278 * 0.9 + 8}" rx="58" ry="22" fill="#F7D53B"/>`;
        }
        s += `<g transform="translate(240 ${FLOOR - 230})"><line x1="0" y1="0" x2="0" y2="230" stroke="#8A6A5A" stroke-width="8"/><path d="M0,0 L${90 + Math.sin(lt * 4) * 8},18 L0,60 Z" fill="#F7D53B"/><text x="26" y="40" font-size="22" font-weight="900" fill="#333">安全</text></g>`;
        s += `<rect x="300" y="${FLOOR - 120}" width="110" height="120" rx="18" fill="#D8322E"/><rect x="300" y="${FLOOR - 120}" width="110" height="34" rx="14" fill="#B02522"/><rect x="345" y="${FLOOR - 76}" width="20" height="14" rx="3" fill="#F2C230"/>`;
        s += bigText('SEUL À L\'ÉCOLE', 560, 92, lt, at(sc, 'parents'));
      } else {
        s += `<rect x="0" y="0" width="1080" height="${FLOOR}" fill="#F3E9D2"/><rect x="0" y="1180" width="1080" height="240" fill="#E6D6B4"/><rect x="0" y="1172" width="1080" height="10" fill="#C9A06A"/>`;
        s += `<rect x="70" y="480" width="620" height="360" rx="10" fill="#2C5E45" stroke="#C9A06A" stroke-width="16"/><rect x="70" y="830" width="620" height="18" fill="#B08A5A"/>`;
        s += `<text x="110" y="580" font-size="58" font-weight="900" fill="#E8F4EC" opacity=".85">そうじ の じかん</text><text x="110" y="660" font-size="36" fill="#E8F4EC" opacity=".7">12月 7日 (月)</text><text x="110" y="740" font-size="36" fill="#E8F4EC" opacity=".7">とうばん：1はん</text>`;
        s += `<rect x="560" y="822" width="40" height="12" fill="#fff"/><rect x="610" y="822" width="30" height="12" fill="#F2B8C6"/>`;
        s += vgrad('#9CD8FF', '#E6F6FF', 760, 420, 280, 460) + cloud(880 + Math.sin(lt) * 20, 560, 0.5);
        s += `<rect x="760" y="420" width="280" height="460" fill="none" stroke="#fff" stroke-width="14"/><line x1="900" y1="420" x2="900" y2="880" stroke="#fff" stroke-width="10"/><line x1="760" y1="650" x2="1040" y2="650" stroke="#fff" stroke-width="10"/>`;
        s += `<circle cx="540" cy="390" r="40" fill="#fff" stroke="#6B7380" stroke-width="6"/><line x1="540" y1="390" x2="540" y2="362" stroke="#333" stroke-width="5"/><line x1="540" y1="390" x2="562" y2="398" stroke="#333" stroke-width="5"/>`;
        for (let i = 0; i < 3; i++) { // tables avec chaises retournées dessus
          const x = 100 + i * 330, y = 1080;
          if (i === 0) s += `<rect x="${x + 40}" y="${y - 34}" width="100" height="34" rx="6" fill="#E94B3C"/>` + onigiri(x + 150, y, 0.7);
          s += `<rect x="${x}" y="${y}" width="180" height="20" rx="4" fill="#C9965E"/><rect x="${x + 10}" y="${y + 20}" width="8" height="${FLOOR - y - 20}" fill="#8F98A6"/><rect x="${x + 162}" y="${y + 20}" width="8" height="${FLOOR - y - 20}" fill="#8F98A6"/>`;
          s += `<rect x="${x + 30}" y="${y - 100}" width="120" height="14" rx="4" fill="#C9965E"/><rect x="${x + 36}" y="${y - 86}" width="8" height="86" fill="#8F98A6"/><rect x="${x + 136}" y="${y - 86}" width="8" height="86" fill="#8F98A6"/><rect x="${x + 40}" y="${y - 190}" width="100" height="70" rx="6" fill="#C9965E" opacity=".9"/>`;
        }
        s += planks(FLOOR, '#D9B07A', '#C39A64');
        s += `<rect x="150" y="${FLOOR - 120}" width="110" height="120" rx="18" fill="#D8322E"/><rect x="150" y="${FLOOR - 120}" width="110" height="34" rx="14" fill="#B02522"/>`;
        s += `<path d="M820,${FLOOR - 100} L920,${FLOOR - 100} L905,${FLOOR} L835,${FLOOR} Z" fill="#4B8BE0"/><ellipse cx="870" cy="${FLOOR - 100}" rx="50" ry="12" fill="#7FB2F0"/><path d="M830,${FLOOR - 100} Q870,${FLOOR - 170} 910,${FLOOR - 100}" stroke="#555" stroke-width="5" fill="none"/>`;
        s += `<rect x="600" y="${FLOOR - 14}" width="90" height="14" rx="4" fill="#fff"/>`;
        for (let i = 0; i < 6; i++) { const p = ((lt * 0.8 + i / 6) % 1); s += `<circle cx="${650 + Math.sin(i * 2 + lt) * 80}" cy="${FLOOR - 30 - p * 200}" r="${4 + p * 6}" fill="#C9A06A" opacity="${0.5 * (1 - p)}"/>`; }
        s += bigText('MÉNAGE DE LA CLASSE', 560, 78, lt, at(sc, 'nettoies'));
      }
      s += hero(character({ age: 'enfant', expr: 'fier', outfit: OUT.ecolier }), 540, FLOOR, 2.0, lt);
      s += `<ellipse cx="540" cy="${FLOOR - 276 * 2.0 * HS + 16 * HS}" rx="${128 * HS}" ry="${44 * HS}" fill="#F7D53B" transform="translate(0 ${Math.sin(lt * 5.2) * 6})"/>`;
      if (broom) {
        const sw = Math.sin(lt * 7) * 12;
        s += `<g transform="rotate(${sw} 700 1050)"><line x1="700" y1="1050" x2="750" y2="${FLOOR - 40}" stroke="#A8743F" stroke-width="16" stroke-linecap="round"/><path d="M715,${FLOOR - 60} L795,${FLOOR - 60} L815,${FLOOR} L695,${FLOOR} Z" fill="#E9C46A"/></g>`;
      }
      break;
    }
    case 2: { // ado : chambre, tard le soir
      s += vgrad('#3A2258', '#4A2C6B', 0, 0, 1080, FLOOR);
      // fenêtre sur la ville la nuit
      s += vgrad('#0E1030', '#2A2060', 80, 400, 380, 440);
      for (let i = 0; i < 18; i++) s += `<circle cx="${100 + rnd(i) * 340}" cy="${420 + rnd(i + 30) * 200}" r="${2 + rnd(i + 7) * 2}" fill="#fff" opacity="${0.4 + 0.5 * Math.abs(Math.sin(lt * 2 + i))}"/>`;
      s += `<circle cx="380" cy="480" r="42" fill="#FFF3C4"/><circle cx="400" cy="468" r="38" fill="#141436"/>`;
      s += building(90, 650, 70, 190, '#1C1A40', '#FFD27A', 11, 0.4, lt) + building(170, 600, 90, 240, '#221F4A', '#FFD27A', 12, 0.45, lt) + building(270, 690, 60, 150, '#1C1A40', '#9FD3FF', 13, 0.5, lt) + building(340, 630, 110, 210, '#221F4A', '#FFD27A', 14, 0.4, lt);
      s += `<rect x="80" y="400" width="380" height="440" fill="none" stroke="#2A1A3E" stroke-width="18"/><line x1="270" y1="400" x2="270" y2="840" stroke="#2A1A3E" stroke-width="12"/><rect x="60" y="840" width="420" height="20" fill="#2A1A3E"/>`;
      // poster et calendrier de l'examen
      s += `<g transform="rotate(-4 600 520)"><rect x="520" y="420" width="170" height="230" fill="#fff" stroke="#1A1428" stroke-width="5"/><line x1="520" y1="530" x2="690" y2="530" stroke="#1A1428" stroke-width="5"/><line x1="610" y1="420" x2="610" y2="530" stroke="#1A1428" stroke-width="5"/><circle cx="565" cy="478" r="26" fill="#FFD9B8"/><path d="M539,470 q26,-40 52,0" fill="#1A1428"/><circle cx="556" cy="480" r="7" fill="#1A1428"/><circle cx="574" cy="480" r="7" fill="#1A1428"/><path d="M620,440 L680,440 L670,500 L630,500 Z" fill="#FFE14F"/><text x="650" y="480" text-anchor="middle" font-size="22" font-weight="900" fill="#E94B3C">ドン!</text><path d="M530,640 L560,560 L600,620 L640,550 L680,640 Z" fill="#1A1428" opacity=".85"/><text x="605" y="600" text-anchor="middle" font-size="24" font-weight="900" fill="#fff">がんばれ</text></g>`;
      s += `<rect x="760" y="430" width="230" height="250" rx="8" fill="#F4F1EA"/><rect x="760" y="430" width="230" height="56" rx="8" fill="#E94B5A"/><text x="875" y="470" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">2月</text>`;
      for (let i = 0; i < 20; i++) s += `<rect x="${776 + (i % 5) * 42}" y="${500 + Math.floor(i / 5) * 42}" width="30" height="30" rx="4" fill="${i < 13 ? '#C9C2D8' : '#E3DEEC'}"/>`;
      for (let i = 0; i < 13; i++) s += `<path d="M${780 + (i % 5) * 42},${504 + Math.floor(i / 5) * 42} l22,22 m0,-22 l-22,22" stroke="#7A6E90" stroke-width="3"/>`;
      s += `<circle cx="${791 + 3 * 42}" cy="${515 + 3 * 42}" r="22" fill="none" stroke="#E94B5A" stroke-width="5"/><text x="875" y="${672}" text-anchor="middle" font-size="22" font-weight="900" fill="#E94B5A">しけん！</text>`;
      // étagère de livres
      s += `<rect x="40" y="960" width="230" height="460" fill="#5A3A2A"/>`;
      for (let r = 0; r < 3; r++) { s += `<rect x="40" y="${1090 + r * 140}" width="230" height="12" fill="#3E2A20"/>`; for (let i = 0; i < 7; i++) s += `<rect x="${52 + i * 30}" y="${980 + r * 140 + (i % 3) * 8}" width="24" height="${110 - (i % 3) * 8}" fill="${['#E94B5A', '#4B8BE0', '#F2B830', '#2E9E5B', '#9B5DE5', '#FF8A3D', '#E6E6E6'][(i + r) % 7]}"/>`; }
      // bureau
      s += planks(FLOOR, '#3A2A3E', '#2E2034') + `<ellipse cx="560" cy="${FLOOR + 40}" rx="420" ry="40" fill="#6E4A8E" opacity=".6"/>`;
      s += `<rect x="560" y="1140" width="460" height="34" rx="10" fill="#8A5A3A"/><rect x="590" y="1174" width="24" height="246" fill="#6E4630"/><rect x="966" y="1174" width="24" height="246" fill="#6E4630"/>`;
      const cols = ['#E94B5A', '#4B8BE0', '#F2B830', '#2E9E5B', '#9B5DE5', '#FF8A3D'];
      for (let i = 0; i < 6; i++) s += `<rect x="${600 + (i % 2) * 8}" y="${1140 - 30 * (i + 1)}" width="150" height="26" rx="6" fill="${cols[i]}"/>`;
      s += `<path d="M770,1140 L830,1060 L930,1060 L880,1140 Z" fill="#B9C2D0"/><path d="M780,1138 L835,1066 L922,1066 L872,1138 Z" fill="#9FD3FF" opacity="${0.6 + 0.2 * Math.sin(lt * 3)}"/>`;
      s += cupNoodle(960, 1140, lt);
      s += `<rect x="700" y="1100" width="110" height="38" rx="6" fill="#1A1428"/><text x="755" y="1128" text-anchor="middle" font-size="26" font-weight="700" fill="#FF5A5A" font-family="JetBrains Mono">23:4${Math.floor(lt / 2) % 10}</text>`;
      s += `<line x1="1000" y1="1140" x2="1000" y2="960" stroke="#333" stroke-width="10"/><path d="M960,960 L1050,960 L1020,900 L980,900 Z" fill="#F2B830"/><path d="M960,960 L1050,960 L1080,1140 L860,1140 Z" fill="#FFF3C4" opacity=".2"/>`;
      [[640, 1400], [720, 1380], [460, 1405]].forEach(([x, y]) => s += `<circle cx="${x}" cy="${y}" r="22" fill="#F4F1EA"/><path d="M${x - 12},${y - 6} l14,8 l8,-12" stroke="#C9C2D8" stroke-width="3" fill="none"/>`);
      s += hero(character({ age: 'ado', expr: 'epuise', outfit: OUT.ado }), 400, FLOOR, 1.75, lt);
      s += bigText("EXAMEN D'ENTRÉE", 560, 92, lt, at(sc, 'examen'));
      s += chip('JUKU · 1 COLLÉGIEN SUR 2', 540, 1560, lt, at(sc, 'juku'), ORANGE, '#1A1428', 42);
      break;
    }
    case 3: { // jeune adulte : Tokyo le soir
      s += vgrad('#1B3570', '#6E8FD0', 0, 0, 1080, 1200);
      for (let i = 0; i < 9; i++) s += building(i * 125 - 20, 620 + rnd(i) * 160, 115, 700, '#4E6DAF', '#C9DAFF', 40 + i, 0.3, lt);
      // tour rouge et blanche en treillis
      s += `<g transform="translate(860 1000)"><path d="M-70,0 L-14,-520 L14,-520 L70,0 Z" fill="#E8492E"/><rect x="-40" y="-260" width="80" height="26" fill="#fff"/><rect x="-24" y="-420" width="48" height="20" fill="#fff"/>`;
      for (let i = 0; i < 10; i++) s += `<line x1="${-70 + i * 5.6}" y1="${-i * 52}" x2="${70 - (i + 1) * 5.6}" y2="${-(i + 1) * 52}" stroke="#B52E1E" stroke-width="4"/><line x1="${70 - i * 5.6}" y1="${-i * 52}" x2="${-70 + (i + 1) * 5.6}" y2="${-(i + 1) * 52}" stroke="#B52E1E" stroke-width="4"/>`;
      s += `<line x1="0" y1="-520" x2="0" y2="-620" stroke="#E8492E" stroke-width="6"/><circle cx="0" cy="-620" r="6" fill="#FF5A5A" opacity="${0.5 + 0.5 * Math.sin(lt * 6)}"/></g>`;
      for (let i = 0; i < 4; i++) s += building(i * 280 - 30, 820 + (i % 2) * 70, 220, 600, '#244C88', '#FFE9A8', 50 + i, 0.55, lt);
      // enseignes au néon
      [[200, 860, 'ラーメン', '#FF4F8B'], [470, 900, '居酒屋', '#4FF0FF'], [760, 880, 'カラオケ', '#FFE14F']].forEach(([x, y, txt, c], i) => {
        const on = 0.7 + 0.3 * Math.sin(lt * 9 + i * 2);
        s += `<rect x="${x - 34}" y="${y}" width="68" height="${txt.length * 52 + 30}" rx="10" fill="#1A1428" stroke="${c}" stroke-width="5" opacity="${on}"/>`;
        [...txt].forEach((ch, j) => s += `<text x="${x}" y="${y + 58 + j * 52}" text-anchor="middle" font-size="42" font-weight="900" fill="${c}" opacity="${on}">${ch}</text>`);
      });
      // métro aérien bondé
      s += `<rect x="0" y="1060" width="1080" height="26" fill="#3A4256"/>`;
      for (let i = 0; i < 6; i++) s += `<rect x="${60 + i * 200}" y="1086" width="22" height="120" fill="#3A4256"/>`;
      const tx = ((lt * 260) % 2400) - 1300;
      s += `<g transform="translate(${tx} 0)">`;
      for (let c = 0; c < 2; c++) {
        const cx = c * 620;
        s += `<rect x="${cx}" y="900" width="600" height="160" rx="26" fill="#F4F6FA"/><rect x="${cx}" y="1010" width="600" height="18" fill="#1F4FA8"/><rect x="${cx}" y="1032" width="600" height="6" fill="#1F4FA8"/>`;
        if (c === 1) s += `<path d="M${cx + 590},900 Q${cx + 720},905 ${cx + 820},1060 L${cx + 590},1060 Z" fill="#F4F6FA"/><path d="M${cx + 600},1010 L${cx + 760},1010 Q${cx + 790},1030 ${cx + 806},1038 L${cx + 600},1038 Z" fill="#1F4FA8"/><path d="M${cx + 640},920 Q${cx + 700},925 ${cx + 735},975 L${cx + 640},975 Z" fill="#2A2F44"/><circle cx="${cx + 790}" cy="1045" r="6" fill="#FFF2C8"/>`;
        for (let w = 0; w < 5; w++) { s += `<rect x="${cx + 30 + w * 115}" y="925" width="90" height="70" rx="8" fill="#FFF2C8"/>`; for (let p = 0; p < 4; p++) s += `<circle cx="${cx + 42 + w * 115 + p * 22}" cy="${960 + (p % 2) * 6}" r="11" fill="#2A2F44"/><rect x="${cx + 33 + w * 115 + p * 22}" y="${968 + (p % 2) * 6}" width="18" height="30" rx="6" fill="#2A2F44"/>`; }
      }
      s += `</g>`;
      // trottoir, lampadaire, distributeur
      s += `<rect x="0" y="1200" width="1080" height="220" fill="#2C3E66"/>`;
      s += `<rect x="0" y="${FLOOR}" width="1080" height="700" fill="#5E6A84"/>`;
      for (let i = 0; i < 12; i++) s += `<line x1="${i * 100}" y1="${FLOOR}" x2="${i * 100 - 40}" y2="${FLOOR + 600}" stroke="#4E5870" stroke-width="4"/>`;
      s += `<line x1="110" y1="${FLOOR}" x2="110" y2="1060" stroke="#2A2F44" stroke-width="14"/><path d="M110,1060 q0,-30 50,-30" stroke="#2A2F44" stroke-width="10" fill="none"/><ellipse cx="170" cy="1040" rx="32" ry="12" fill="#FFF2C8"/><path d="M140,1046 L200,1046 L260,${FLOOR} L80,${FLOOR} Z" fill="#FFF2C8" opacity=".12"/>`;
      s += `<rect x="830" y="1100" width="190" height="320" rx="10" fill="#D93A3A"/><rect x="845" y="1120" width="160" height="160" rx="6" fill="#F4F6FA"/>`;
      for (let r = 0; r < 3; r++) for (let i = 0; i < 5; i++) s += `<rect x="${857 + i * 30}" y="${1132 + r * 50}" width="18" height="34" rx="5" fill="${['#4B8BE0', '#2E9E5B', '#F2B830', '#E94B5A', '#9B5DE5'][(i + r) % 5]}"/><circle cx="${866 + i * 30}" cy="${1174 + r * 50}" r="3" fill="#E94B5A"/>`;
      s += `<rect x="860" y="1330" width="130" height="40" rx="6" fill="#1A1428"/><rect x="845" y="1110" width="160" height="180" fill="#fff" opacity="${0.08 + 0.05 * Math.sin(lt * 4)}"/>`;
      s += `<rect x="640" y="${FLOOR - 70}" width="110" height="70" rx="8" fill="#3A2A22"/><rect x="675" y="${FLOOR - 84}" width="40" height="18" rx="6" fill="none" stroke="#3A2A22" stroke-width="7"/>`;
      const surprised = lt > at(sc, 'France');
      s += hero(character({ age: 'adulte', expr: surprised ? 'surpris' : 'epuise', outfit: OUT.costume }), 480, FLOOR, 1.75, lt);
      const k17 = at(sc, '17'), k11 = at(sc, '11');
      if (lt > k17) {
        s += bigText('17', 560, 230, lt, k17, { fill: lt > k11 ? '#9FB4D9' : '#fff' });
        if (lt > k11) { const p = easeOut((lt - k11) / 0.3); s += over(`<line x1="420" y1="${500 + SHIFT}" x2="${420 + 240 * p}" y2="${500 + SHIFT - 40 * p}" stroke="#E94B5A" stroke-width="22" stroke-linecap="round"/>`); }
        for (let i = 0; i < 6; i++) { const p = clamp((lt - k17) / 4 - i * 0.08); if (p > 0 && p < 1) { const x = 160 + i * 150 + Math.sin(lt * 3 + i) * 30, y = 700 + p * 700; s += `<g transform="translate(${x} ${y}) rotate(${lt * 120 + i * 50})"><rect x="-26" y="-30" width="52" height="60" rx="4" fill="#fff" opacity="${1 - p}"/><rect x="-26" y="-30" width="52" height="16" rx="4" fill="#E94B5A" opacity="${1 - p}"/></g>`; } }
      }
      s += chip('11 JOURS PRIS', 540, 650, lt, k11 + 0.15, ORANGE, '#1A1428', 60);
      s += chip('🇫🇷 5 SEMAINES', 540, 1560, lt, at(sc, 'France'), '#fff', '#1A1428', 48);
      break;
    }
    case 4: { // famille : mariage au sanctuaire, puis la maison
      const baby = lt > at(sc, 'enfant');
      if (!baby) {
        s += vgrad('#FFC1D3', '#F7E3C8', 0, 0, 1080, 1300);
        s += `<path d="M0,1100 Q200,960 420,1060 Q640,940 860,1050 Q980,1000 1080,1040 L1080,1300 L0,1300 Z" fill="#9CC9A0"/><path d="M0,1180 Q300,1080 600,1170 Q850,1100 1080,1160 L1080,1300 L0,1300 Z" fill="#7DB585"/>`;
        s += tree(80, 1300, 1.1) + tree(1000, 1300, 1.0);
        s += `<path d="M0,${FLOOR} L1080,${FLOOR} L1080,2100 L0,2100 Z" fill="#D9CDB8"/>`;
        for (let i = 0; i < 40; i++) s += `<circle cx="${rnd(i) * 1080}" cy="${FLOOR + 20 + rnd(i + 5) * 400}" r="${6 + rnd(i + 2) * 8}" fill="#BFB29A"/>`;
        s += `<path d="M380,${FLOOR} L700,${FLOOR} L820,2100 L260,2100 Z" fill="#C4B79F"/>`;
        s += sakeBarrels(820, FLOOR) + torii(540, FLOOR, 1.15);
        s += `<path d="M300,${FLOOR - 470 * 1.15 + 40} Q540,${FLOOR - 470 * 1.15 + 90} 780,${FLOOR - 470 * 1.15 + 40}" stroke="#C8A86A" stroke-width="14" fill="none"/>`;
        for (let i = 0; i < 5; i++) { const x = 360 + i * 90, y = FLOOR - 470 * 1.15 + 58 + Math.sin(i / 4 * Math.PI) * 20; s += `<path d="M${x},${y} l12,14 l-12,14 l12,14" stroke="#fff" stroke-width="8" fill="none"/>`; }
        for (let i = 0; i < 6; i++) s += lantern(120 + i * 168, 880 + (i % 2) * 30, 0.9, lt, i);
        s += `<path d="M40,850 Q560,930 1040,850" stroke="#333" stroke-width="3" fill="none"/>`;
        s += petals(lt, 18);
        s += hero(character({ age: 'adulte', expr: 'joie', outfit: OUT.mariage }), 540, FLOOR, 1.75, lt);
        s += bigText('MARIÉ À 31 ANS', 560, 96, lt, at(sc, 'maries'));
      } else {
        const kb = at(sc, 'enfant');
        s += `<rect x="0" y="0" width="1080" height="${FLOOR}" fill="#EBDCC0"/><rect x="0" y="1260" width="1080" height="160" fill="#DCC8A4"/><rect x="0" y="1252" width="1080" height="10" fill="#8A6A4A"/>`;
        // cloisons shoji
        s += `<rect x="40" y="420" width="420" height="840" fill="#FBF6EA" stroke="#8A6A4A" stroke-width="16"/>`;
        for (let i = 1; i < 4; i++) s += `<line x1="${40 + i * 105}" y1="420" x2="${40 + i * 105}" y2="1260" stroke="#8A6A4A" stroke-width="6"/>`;
        for (let j = 1; j < 8; j++) s += `<line x1="40" y1="${420 + j * 105}" x2="460" y2="${420 + j * 105}" stroke="#8A6A4A" stroke-width="6"/>`;
        s += `<rect x="40" y="420" width="420" height="840" fill="#FFD9A0" opacity="${0.15 + 0.05 * Math.sin(lt * 2)}"/>`;
        // photo de mariage et plante
        s += `<rect x="620" y="480" width="220" height="170" rx="6" fill="#8A6A4A"/><rect x="636" y="496" width="188" height="138" fill="#FFE4EE"/><g transform="translate(700 630) scale(0.35)">${character({ age: 'adulte', expr: 'joie', outfit: OUT.mariage })}</g><path d="M760,620 q-10,-40 0,-80 q10,40 0,80" fill="#fff"/><circle cx="760" cy="540" r="20" fill="#3A2A22"/>`;
        s += `<g transform="translate(980 1420)"><path d="M-40,0 L40,0 L30,-80 L-30,-80 Z" fill="#C86B4A"/>`;
        for (let i = 0; i < 7; i++) s += `<ellipse cx="${Math.cos(i) * 40}" cy="${-140 - Math.sin(i * 2) * 40}" rx="22" ry="54" fill="#2E9E5B" transform="rotate(${-60 + i * 20} ${Math.cos(i) * 40} ${-140 - Math.sin(i * 2) * 40})"/>`;
        s += `</g>` + tatami(FLOOR);
        // kotatsu : table basse chauffante avec couverture, mandarines et sushis
        s += `<rect x="580" y="1300" width="340" height="24" rx="6" fill="#8A5A3A"/><path d="M590,1324 L910,1324 Q930,1380 920,1420 L580,1420 Q570,1380 590,1324 Z" fill="#E07A5F"/>`;
        for (let i = 0; i < 6; i++) s += `<circle cx="${615 + i * 55}" cy="${1372 + (i % 2) * 18}" r="9" fill="#F2C230" opacity=".7"/>`;
        s += `<ellipse cx="660" cy="1296" rx="44" ry="12" fill="#fff"/><circle cx="645" cy="1284" r="14" fill="#FF9A2E"/><circle cx="672" cy="1286" r="14" fill="#FF9A2E"/><circle cx="660" cy="1272" r="14" fill="#FF9A2E"/>`;
        s += `<ellipse cx="820" cy="1298" rx="62" ry="12" fill="#1A1428"/>` + [790, 820, 850].map(x => `<rect x="${x - 12}" y="1280" width="24" height="16" rx="5" fill="#fff"/><rect x="${x - 12}" y="1276" width="24" height="9" rx="4" fill="${x === 820 ? '#F2C230' : '#FF6F61'}"/>`).join('');
        s += maneki(150, 1250, 0.6, lt);
        for (let i = 0; i < 0; i++) { const p = (lt * 0.5 + i / 2) % 1; s += `<path d="M${677 + i * 60},${1290 - p * 60} q6,-10 0,-20" stroke="#fff" stroke-width="4" fill="none" opacity="${0.6 * (1 - p)}"/>`; }
        s += hero(character({ age: 'adulte', expr: 'triste', outfit: OUT.costume }), 420, FLOOR, 1.75, lt, kb);
        s += hero(character({ age: 'bebe', expr: 'joie' }), 760, FLOOR - 60, 1.6, lt, kb + 0.15);
        s += bigText('1,14', 560, 240, lt, at(sc, '1,14'), { fill: ORANGE }) + bigText('ENFANT PAR FEMME', 640, 56, lt, at(sc, '1,14') + 0.2);
        s += chip('🇫🇷 1,56', 540, 1560, lt, at(sc, '1,56'), '#fff', '#1A1428', 52);
      }
      break;
    }
    case 5: { // senior qui travaille : chantier devant la supérette
      s += vgrad('#F4A04A', '#FFD98A', 0, 0, 1080, 1300) + `<circle cx="200" cy="560" r="90" fill="#FFF0B0" opacity=".9"/>`;
      s += cloud(700 + Math.sin(lt * 0.5) * 30, 470, 0.8, 0.6);
      for (let i = 0; i < 7; i++) s += building(i * 160 - 20, 700 + rnd(i + 70) * 160, 150, 700, '#D98B5A', '#FFE2B8', 70 + i, 0.35);
      s += birds(lt, 420);
      // poteaux et fils électriques
      s += `<rect x="60" y="560" width="18" height="860" fill="#6E5A4A"/><rect x="20" y="600" width="100" height="10" fill="#6E5A4A"/><rect x="980" y="540" width="18" height="880" fill="#6E5A4A"/><rect x="940" y="580" width="100" height="10" fill="#6E5A4A"/>`;
      for (let i = 0; i < 3; i++) s += `<path d="M${30 + i * 40},605 Q540,${700 + i * 20} ${950 + i * 40},585" stroke="#3A3030" stroke-width="3" fill="none"/>`;
      // supérette
      s += `<rect x="560" y="880" width="500" height="540" fill="#F4F1EA"/><rect x="560" y="880" width="500" height="70" fill="#fff"/><rect x="560" y="950" width="500" height="16" fill="#2E9E5B"/><rect x="560" y="966" width="500" height="12" fill="#FF8A3D"/><rect x="560" y="978" width="500" height="10" fill="#4B8BE0"/>`;
      s += `<text x="810" y="932" text-anchor="middle" font-size="46" font-weight="900" fill="#2E9E5B">コンビニ 24h</text>`;
      s += `<rect x="590" y="1010" width="440" height="300" fill="#BFE3F2"/><rect x="590" y="1010" width="440" height="300" fill="#FFF8D6" opacity="${0.3 + 0.1 * Math.sin(lt * 3)}"/>`;
      for (let r = 0; r < 3; r++) { s += `<rect x="610" y="${1080 + r * 80}" width="400" height="8" fill="#8F98A6"/>`; for (let i = 0; i < 13; i++) s += `<rect x="${614 + i * 30}" y="${1050 + r * 80}" width="22" height="30" rx="4" fill="${['#E94B5A', '#F2B830', '#4B8BE0', '#2E9E5B', '#FF8A3D'][(i + r * 2) % 5]}"/>`; }
      s += `<line x1="810" y1="1010" x2="810" y2="1310" stroke="#8F98A6" stroke-width="8"/>`;
      // vélo garé
      s += `<g transform="translate(860 ${FLOOR - 10})"><circle cx="-50" cy="-40" r="40" fill="none" stroke="#333" stroke-width="7"/><circle cx="60" cy="-40" r="40" fill="none" stroke="#333" stroke-width="7"/><path d="M-50,-40 L0,-40 L30,-100 L-20,-100 Z M0,-40 L-20,-110 M30,-100 L60,-40" stroke="#4B8BE0" stroke-width="8" fill="none"/><rect x="-36" y="-118" width="34" height="10" rx="4" fill="#333"/><rect x="50" y="-120" width="40" height="30" rx="4" fill="none" stroke="#8F98A6" stroke-width="5"/></g>`;
      s += `<rect x="0" y="${FLOOR}" width="1080" height="700" fill="#6B6E78"/><rect x="0" y="${FLOOR + 120}" width="1080" height="10" fill="#F2C230"/>`;
      // barrières de chantier
      s += `<g transform="translate(70 ${FLOOR})"><rect x="0" y="-150" width="300" height="50" fill="#F2C230"/>`;
      for (let i = 0; i < 6; i++) s += `<path d="M${i * 60},-150 l30,0 l-30,50 l-30,0 Z" fill="#1A1A1A" transform="translate(30 0)"/>`;
      s += `<rect x="10" y="-100" width="14" height="100" fill="#8F98A6"/><rect x="276" y="-100" width="14" height="100" fill="#8F98A6"/><circle cx="150" cy="-170" r="18" fill="#FF4A1A" opacity="${Math.sin(lt * 8) > 0 ? 1 : 0.3}"/></g>`;
      s += bonsai(1010, FLOOR) + cat(220, FLOOR - 150, lt);
      [[420, 0], [960, 1]].forEach(([x]) => s += `<path d="M${x - 40},${FLOOR} L${x},${FLOOR - 120} L${x + 40},${FLOOR} Z" fill="#FF6A1A"/><rect x="${x - 22}" y="${FLOOR - 72}" width="44" height="16" fill="#fff"/><rect x="${x - 48}" y="${FLOOR - 10}" width="96" height="10" fill="#E05A10"/>`);
      s += hero(noCane(character({ age: 'vieux', expr: 'fier', outfit: OUT.gilet })), 540, FLOOR, 1.75, lt);
      const cs = 1.75 * HS, headTop = FLOOR - 362 * cs + Math.sin(lt * 5.2) * 6, q = cs / 1.75;
      s += `<g transform="translate(540 ${headTop}) scale(${q})"><path d="M-112,64 Q0,-40 112,64 Z" fill="#2F5FA8"/><rect x="40" y="52" width="110" height="24" rx="12" fill="#2F5FA8"/></g>`;
      // bâton lumineux de signaleur
      const ba = Math.sin(lt * 4) * 25;
      s += `<g transform="rotate(${ba} 640 1110)"><rect x="632" y="960" width="16" height="150" rx="8" fill="#FF3A1A"/><rect x="632" y="960" width="16" height="150" rx="8" fill="#FFB199" opacity="${0.5 + 0.5 * Math.sin(lt * 10)}"/></g>`;
      s += bigText('LA RETRAITE ?', 560, 100, lt, at(sc, 'retraite'));
      s += chip('PAS ENCORE !', 540, 650, lt, at(sc, 'Pas'), '#E94B5A', '#fff', 52);
      s += chip('1 SUR 2 TRAVAILLE', 540, 1560, lt, at(sc, 'deux'), ORANGE, '#1A1428', 50);
      break;
    }
    case 6: { // fin de vie : parc au coucher du soleil, mont Fuji
      s += vgrad('#F7B267', '#F79D84', 0, 0, 1080, 1300) + `<circle cx="300" cy="900" r="120" fill="#FFE5A0"/>`;
      s += `<path d="M120,1150 L470,780 Q540,740 610,780 L960,1150 Z" fill="#6A6F9E"/><path d="M470,780 Q540,740 610,780 L660,840 Q620,820 600,850 Q570,820 540,850 Q510,820 480,850 Q460,820 420,840 Z" fill="#fff"/>`;
      s += pagoda(930, 1090, 0.9, "#7A5A7E");
      s += `<path d="M0,1080 Q270,1010 540,1080 Q810,1020 1080,1070 L1080,1300 L0,1300 Z" fill="#8FB07A"/>`;
      s += birds(lt, 560);
      // étang et carpes koï
      s += `<rect x="0" y="1220" width="1080" height="200" fill="#7DBF6E"/><ellipse cx="760" cy="1300" rx="300" ry="70" fill="#6FB6D8"/><ellipse cx="760" cy="1300" rx="300" ry="70" fill="none" stroke="#A7D7EC" stroke-width="6"/>`;
      for (let i = 0; i < 3; i++) { const a = lt * 0.8 + i * 2.1, x = 760 + Math.cos(a) * 200, y = 1300 + Math.sin(a) * 40; s += `<ellipse cx="${x}" cy="${y}" rx="26" ry="10" fill="${['#FF8A3D', '#fff', '#E94B5A'][i]}" transform="rotate(${a * 57 + 90} ${x} ${y})"/>`; }
      s += `<path d="M560,1320 Q760,1170 960,1320" stroke="#D8392B" stroke-width="22" fill="none"/><path d="M560,1290 Q760,1140 960,1290" stroke="#D8392B" stroke-width="8" fill="none"/>` + [620, 690, 760, 830, 900].map(x => `<line x1="${x}" y1="${1290 - Math.sin((x - 560) / 400 * Math.PI) * 150}" x2="${x}" y2="${1320 - Math.sin((x - 560) / 400 * Math.PI) * 150}" stroke="#D8392B" stroke-width="8"/>`).join('');
      // lanterne de pierre
      s += `<g transform="translate(980 1420)"><rect x="-14" y="-110" width="28" height="110" fill="#9A9690"/><rect x="-40" y="-130" width="80" height="22" fill="#8A8680"/><rect x="-30" y="-190" width="60" height="60" fill="#9A9690"/><rect x="-16" y="-176" width="32" height="32" fill="#FFE5A0" opacity="${0.6 + 0.3 * Math.sin(lt * 3)}"/><path d="M-56,-190 L0,-236 L56,-190 Z" fill="#8A8680"/><circle cx="0" cy="-242" r="10" fill="#8A8680"/></g>`;
      s += `<rect x="0" y="${FLOOR}" width="1080" height="700" fill="#6FA85E"/>`;
      for (let i = 0; i < 40; i++) { const x = rnd(i) * 1080, y = FLOOR + 20 + rnd(i + 9) * 400; s += `<path d="M${x},${y} l-6,-18 M${x},${y} l6,-18 M${x},${y} l0,-22" stroke="#4E8A42" stroke-width="4"/>`; if (i % 4 === 0) s += `<circle cx="${x}" cy="${y - 24}" r="7" fill="${['#FFD27A', '#fff', '#FF9FB9'][i % 3]}"/>`; }
      // grand cerisier et banc
      s += `<path d="M820,${FLOOR} Q800,1000 780,820 M790,920 Q700,860 640,780 M785,880 Q880,820 940,760" stroke="#6B4A3A" stroke-width="34" fill="none" stroke-linecap="round"/>`;
      [[780, 700, 120], [640, 760, 90], [940, 700, 100], [700, 600, 90], [880, 600, 90], [1020, 800, 70], [560, 680, 60]].forEach(([x, y, r]) => s += sakura(x, y, r, 6));
      s += `<rect x="140" y="1260" width="420" height="22" rx="6" fill="#8A5A3A"/><rect x="140" y="1300" width="420" height="22" rx="6" fill="#8A5A3A"/><rect x="160" y="1322" width="18" height="98" fill="#5A3A2A"/><rect x="520" y="1322" width="18" height="98" fill="#5A3A2A"/><rect x="140" y="1190" width="420" height="20" rx="6" fill="#8A5A3A"/><rect x="140" y="1226" width="420" height="20" rx="6" fill="#8A5A3A"/>`;
      s += petals(lt, 22);
      s += hero(character({ age: 'vieux', expr: 'joie', outfit: OUT.vieux }), 380, FLOOR, 1.75, lt);
      s += bigText('81 ANS', 540, 200, lt, at(sc, '81'));
      s += chip('🇫🇷 80 ANS', 540, 640, lt, at(sc, '80'), '#fff', '#1A1428', 52);
      s += chip('FILLE : 87 ANS · RECORD DU MONDE', 540, 1560, lt, at(sc, '87'), ORANGE, '#1A1428', 40);
      break;
    }
  }
  bigText = ob; chip = oc;
  s += `</g></g><rect width="${W}" height="${H}" fill="#0E0A1E" opacity="${dim}"/>`;
  s += `<g transform="translate(0 ${-SHIFT})">${OVER.join('')}</g>`;
  OVER = null; SHIFT = 0;
  return s;
}
