// Scènes de l'épisode 1 (Japon), version histoire : à chaque âge, une galère puis une solution.
// Utilise les outils de anim.html (hero, bigText, chip, at…) et les dessins de decor.js.

// Mots du script : P = la galère arrive, S = la solution, N = chiffres clés (coups de zoom).
const BEATS = [
  { x: 380, P: 'tremble', S: 'panique', N: ['Normal'] },
  { x: 540, P: 'corbeau', S: 'grand', N: ['moitié'] },
  { x: 400, P: "t'endors", S: 'KitKat', N: ['juku', 'Admis'] },
  { x: 480, P: "t'endors", S: 'Heureusement', N: ['17', '11', 'loi'] },
  { x: 460, P: 'dort', S: 'Solution', N: ['monde', 'père'] },
  { x: 540, P: "t'ennuies", S: 'retournes', N: ['Japonais'] },
  { x: 480, P: 'bat', S: 'Normal', N: ['87'] },
];
let OVER = null; // textes posés au-dessus de la caméra
function over(str) { if (OVER) { OVER.push(str); return ''; } return str; }

function stamp(txt, col, lt, t) { // tampon « PROBLÈME ! » / « SOLUTION ✓ » qui s'écrase puis s'efface
  if (lt < t || lt > t + 1.1) return '';
  const k = 1 + 1.2 * (1 - easeOut((lt - t) / 0.18)), op = clamp((t + 1.1 - lt) / 0.25);
  return over(`<g transform="translate(540 ${370 + SHIFT}) rotate(-6) scale(${k})" opacity="${op}"><rect x="-230" y="-58" width="460" height="100" rx="18" fill="${col}" stroke="#1A1428" stroke-width="8"/><text text-anchor="middle" y="16" font-size="62" font-weight="900" fill="#fff" letter-spacing="2">${txt}</text></g>`);
}
function zzz(x, y, lt) {
  let s = '';
  for (let i = 0; i < 3; i++) { const p = (lt * 0.7 + i / 3) % 1; s += `<text x="${x + p * 70}" y="${y - p * 140}" font-size="${30 + p * 30}" font-weight="900" fill="#fff" opacity="${1 - p}" stroke="#1A1428" stroke-width="4" paint-order="stroke">Z</text>`; }
  return s;
}
function crow(x, y, lt, k = 1, flip = 1) {
  const f = Math.sin(lt * 22) * 26;
  return `<g transform="translate(${x} ${y}) scale(${k * flip} ${k})"><path d="M-10,0 Q-50,${-30 - f} -95,${-10 - f} Q-50,-5 -10,8 Z" fill="#141414"/><ellipse cx="0" cy="0" rx="46" ry="26" fill="#1E1E24"/><circle cx="40" cy="-14" r="20" fill="#1E1E24"/><path d="M56,-18 L84,-10 L56,-4 Z" fill="#3A3A40"/><circle cx="46" cy="-18" r="4" fill="#fff"/><path d="M-40,4 L-70,18 L-44,14 Z" fill="#141414"/><path d="M10,0 Q40,${-34 + f} 70,${-6 + f} Q40,-2 10,10 Z" fill="#2A2A32"/></g>`;
}
function kitkat(x, y, r = 0) {
  return `<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-70" y="-26" width="140" height="52" rx="8" fill="#D8231F"/><rect x="-70" y="-26" width="140" height="52" rx="8" fill="none" stroke="#fff" stroke-width="4"/><text x="0" y="12" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">きっと勝つ</text></g>`;
}
function hanko(lt, t) { // grand tampon rouge « 合格 » (admis)
  if (lt < t) return '';
  const k = 1 + 1.5 * (1 - easeOut((lt - t) / 0.16));
  return over(`<g transform="translate(540 ${760 + SHIFT}) rotate(-10) scale(${k})"><circle r="150" fill="none" stroke="#D8231F" stroke-width="18"/><circle r="122" fill="none" stroke="#D8231F" stroke-width="6"/><text y="44" text-anchor="middle" font-size="128" font-weight="900" fill="#D8231F">合格</text><text y="104" text-anchor="middle" font-size="34" font-weight="900" fill="#D8231F">ADMIS</text></g>`);
}
function wife(expr = 'joie') {
  return noCane(character({ age: 'vieux', expr, outfit: { top: '#E07AA0', topSh: '#C8648A', pants: '#5A4A6A', shoes: '#F4F1EA' } }))
    + `<circle cx="0" cy="-374" r="26" fill="#C9C4BE"/><line x1="-34" y1="-386" x2="34" y2="-366" stroke="#E94B5A" stroke-width="6" stroke-linecap="round"/>`;
}

// ---- Décors ----
function bgMaternite(lt, FLOOR) {
  let s = vgrad('#A99BEA', '#8C7FD6', 0, 0, 1080, 1500);
  for (let j = 0; j < 12; j++) for (let i = 0; i < 9; i++) s += `<text x="${60 + i * 120 + (j % 2) * 60}" y="${380 + j * 80}" font-size="26" fill="#fff" opacity=".12" text-anchor="middle">★</text>`;
  s += `<rect x="0" y="1150" width="1080" height="270" fill="#B9AEF0"/><rect x="0" y="1142" width="1080" height="12" fill="#fff" opacity=".7"/>`;
  for (let i = 0; i < 27; i++) s += `<line x1="${20 + i * 40}" y1="1160" x2="${20 + i * 40}" y2="1420" stroke="#A498E0" stroke-width="4"/>`;
  s += planks(FLOOR, '#C89B6D', '#B0845A') + vgrad('#BFE6FF', '#FFE4EE', 610, 500, 340, 400);
  s += building(640, 760, 70, 140, '#C7D3EA', '#fff', 1, 0.5) + building(720, 720, 60, 180, '#B6C4E0', '#fff', 2, 0.5) + building(880, 740, 60, 160, '#C7D3EA', '#fff', 3, 0.5);
  s += `<path d="M640,900 Q700,700 820,640" stroke="#6B4A3A" stroke-width="14" fill="none"/>` + sakura(820, 640, 50) + sakura(720, 720, 42) + sakura(900, 600, 38) + koinobori(920, 900, lt);
  s += `<rect x="610" y="500" width="340" height="400" rx="16" fill="none" stroke="#fff" stroke-width="18"/><line x1="780" y1="500" x2="780" y2="900" stroke="#fff" stroke-width="12"/><rect x="590" y="900" width="380" height="22" rx="8" fill="#fff"/>`;
  const wv = Math.sin(lt * 1.5) * 8;
  s += `<path d="M590,480 L680,480 Q${650 + wv},700 690,930 L590,930 Z" fill="#FF9FB9"/><path d="M970,480 L880,480 Q${910 - wv},700 870,930 L970,930 Z" fill="#FF9FB9"/><rect x="570" y="468" width="420" height="16" rx="8" fill="#8A6A5A"/>`;
  s += `<circle cx="190" cy="560" r="62" fill="#fff" stroke="#6E5BB8" stroke-width="8"/><line x1="190" y1="560" x2="${190 + 28 * Math.sin(lt * 6)}" y2="${560 - 28 * Math.cos(lt * 6)}" stroke="#333" stroke-width="7" stroke-linecap="round"/><line x1="190" y1="560" x2="${190 + 42 * Math.sin(lt * 72)}" y2="${560 - 42 * Math.cos(lt * 72)}" stroke="#333" stroke-width="4"/>`;
  s += `<rect x="90" y="830" width="300" height="18" rx="6" fill="#8A6A5A"/>` + maneki(330, 830, 0.55, lt);
  s += `<g transform="translate(150 830)"><circle cx="0" cy="-38" r="30" fill="#C48A55"/><circle cx="-22" cy="-62" r="12" fill="#C48A55"/><circle cx="22" cy="-62" r="12" fill="#C48A55"/><circle cx="0" cy="-80" r="24" fill="#C48A55"/><circle cx="-8" cy="-84" r="3" fill="#333"/><circle cx="8" cy="-84" r="3" fill="#333"/></g>`;
  return s;
}
function bgRue(lt, FLOOR) {
  let s = vgrad('#7CC7F5', '#D8F1FF', 0, 0, 1080, 1250) + rays(930, 520, lt * 10, '#FFF6C4', 0.25) + `<circle cx="930" cy="520" r="80" fill="#FFE070"/>`;
  s += cloud((lt * 40) % 1400 - 200, 480, 0.9) + cloud((lt * 25 + 700) % 1400 - 200, 620, 0.7, 0.85);
  s += `<path d="M40,760 L230,600 Q260,580 290,600 L480,760 Z" fill="#7C8FC0"/><path d="M230,600 Q260,580 290,600 L320,630 Q300,620 285,640 Q262,620 240,640 Q225,620 200,630 Z" fill="#fff"/>`;
  s += `<rect x="90" y="760" width="900" height="420" fill="#F4EFE6"/><rect x="80" y="740" width="920" height="30" fill="#9AA4B5"/>`;
  for (let i = 0; i < 8; i++) for (let j = 0; j < 3; j++) if (i < 3 || i > 4) s += `<rect x="${120 + i * 108}" y="${800 + j * 120}" width="80" height="80" fill="#9CD1F2" stroke="#fff" stroke-width="6"/>`;
  s += `<rect x="430" y="640" width="220" height="540" fill="#EDE6D9"/><polygon points="420,640 540,580 660,640" fill="#9AA4B5"/><circle cx="540" cy="720" r="58" fill="#fff" stroke="#6B7380" stroke-width="8"/><line x1="540" y1="720" x2="540" y2="680" stroke="#333" stroke-width="6"/><line x1="540" y1="720" x2="570" y2="720" stroke="#333" stroke-width="6"/>`;
  s += tree(60, 1200, 1.0) + tree(1030, 1200, 0.9) + `<rect x="0" y="1150" width="1080" height="100" fill="#3E8E5A" opacity=".25"/><rect x="0" y="1250" width="1080" height="170" fill="#5A5F6B"/>`;
  for (let i = 0; i < 7; i++) s += `<rect x="${330 + i * 64}" y="1262" width="40" height="146" fill="#fff" opacity=".9"/>`;
  s += `<rect x="0" y="${FLOOR}" width="1080" height="700" fill="#C9CCD3"/>`;
  for (let i = 0; i < 12; i++) s += `<line x1="${i * 100}" y1="${FLOOR}" x2="${i * 100 - 30}" y2="${FLOOR + 600}" stroke="#B3B7C0" stroke-width="4"/>`;
  s += `<g transform="translate(240 ${FLOOR - 230})"><line x1="0" y1="0" x2="0" y2="230" stroke="#8A6A5A" stroke-width="8"/><path d="M0,0 L${90 + Math.sin(lt * 4) * 8},18 L0,60 Z" fill="#F7D53B"/><text x="26" y="40" font-size="22" font-weight="900" fill="#333">安全</text></g>`;
  return s;
}
function bgJuku(lt, FLOOR) {
  let s = vgrad('#3A2A5E', '#4A3470', 0, 0, 1080, FLOOR);
  s += vgrad('#0E1030', '#2A2060', 720, 420, 300, 360) + `<circle cx="930" cy="480" r="36" fill="#FFF3C4"/><circle cx="946" cy="470" r="32" fill="#1A1840"/>`;
  s += building(730, 620, 80, 160, '#1C1A40', '#FFD27A', 11, 0.45, lt) + building(820, 580, 90, 200, '#221F4A', '#FFD27A', 12, 0.45, lt) + building(920, 640, 90, 140, '#1C1A40', '#9FD3FF', 13, 0.5, lt);
  s += `<rect x="720" y="420" width="300" height="360" fill="none" stroke="#2A1A3E" stroke-width="16"/>`;
  s += `<rect x="70" y="440" width="560" height="320" rx="8" fill="#F4F6FA" stroke="#8F98A6" stroke-width="12"/><text x="110" y="520" font-size="44" font-weight="900" fill="#2F5FA8">数学</text><text x="110" y="600" font-size="40" fill="#1A1428" font-family="JetBrains Mono">x² + 5x + 6 = 0</text><text x="110" y="670" font-size="40" fill="#D8231F" font-family="JetBrains Mono">x = −2 , −3</text><text x="380" y="730" font-size="28" font-weight="900" fill="#E94B5A">入試まで30日</text>`;
  s += `<rect x="440" y="470" width="150" height="56" rx="8" fill="#1A1428"/><text x="515" y="510" text-anchor="middle" font-size="34" font-weight="700" fill="#FF5A5A" font-family="JetBrains Mono">21:4${Math.floor(lt) % 10}</text>`;
  s += `<rect x="0" y="${FLOOR}" width="1080" height="700" fill="#5A4A6E"/>`;
  for (let i = 0; i < 2; i++) { // autres élèves au fond
    const x = 760 + i * 200;
    s += `<g transform="translate(${x} ${FLOOR - 40}) scale(0.95)">${character({ age: 'ado', expr: i ? 'epuise' : 'neutre', outfit: OUT.ado })}</g><rect x="${x - 110}" y="${FLOOR - 230}" width="220" height="24" rx="6" fill="#B58A5A"/><rect x="${x - 110}" y="${FLOOR - 206}" width="220" height="200" fill="#8A6A4A"/><path d="M${x - 60},${FLOOR - 230} l40,-40 l40,0 l-40,40 Z" fill="#F4F1EA"/>`;
  }
  return s;
}
function bgMetro(lt, FLOOR) {
  let s = `<rect x="0" y="0" width="1080" height="${FLOOR}" fill="#E4E9F0"/><rect x="0" y="380" width="1080" height="60" fill="#C9D2DE"/>`;
  // fenêtres : la ville défile
  s += `<defs><clipPath id="win"><rect x="40" y="520" width="1000" height="330" rx="30"/></clipPath></defs><g clip-path="url(#win)">` + vgrad('#2B3F7A', '#E58A6A', 40, 520, 1000, 330);
  for (let i = 0; i < 14; i++) { const x = ((i * 160 - lt * 520) % 2240 + 2240) % 2240 - 200; s += building(x, 620 + rnd(i) * 140, 140, 400, '#3A4C82', '#FFE9A8', 80 + i, 0.5); }
  for (let i = 0; i < 6; i++) { const x = ((i * 380 - lt * 1400) % 2280 + 2280) % 2280 - 200; s += `<rect x="${x}" y="520" width="26" height="330" fill="#1A1428" opacity=".5"/>`; }
  s += `</g><rect x="40" y="520" width="1000" height="330" rx="30" fill="none" stroke="#8F98A6" stroke-width="16"/><line x1="540" y1="520" x2="540" y2="850" stroke="#8F98A6" stroke-width="14"/>`;
  // poignées
  s += `<rect x="0" y="440" width="1080" height="12" fill="#B8C0CC"/>`;
  for (let i = 0; i < 8; i++) { const x = 70 + i * 135, a = Math.sin(lt * 3.4) * 10; s += `<g transform="rotate(${a} ${x} 452)"><line x1="${x}" y1="452" x2="${x}" y2="520" stroke="#B8C0CC" stroke-width="8"/><path d="M${x - 22},520 L${x + 22},520 L${x},556 Z" fill="none" stroke="#F4F6FA" stroke-width="10"/></g>`; }
  s += `<rect x="0" y="1060" width="1080" height="70" fill="#4E7A5A"/><rect x="0" y="1130" width="1080" height="${FLOOR - 1130}" fill="#C9D2DE"/><rect x="0" y="${FLOOR}" width="1080" height="700" fill="#8F98A6"/>`;
  for (const [x, e] of [[160, 'epuise'], [880, 'neutre']]) s += `<g transform="translate(${x} ${FLOOR + 30}) rotate(${Math.sin(lt * 3.4 + x) * 2})">${character({ age: 'adulte', expr: e, outfit: OUT.costume })}</g><rect x="${x + 50}" y="${FLOOR - 200}" width="34" height="56" rx="6" fill="#1A1428"/>`;
  return s;
}
function bgTorii(lt, FLOOR) {
  let s = vgrad('#FFC1D3', '#F7E3C8', 0, 0, 1080, 1300);
  s += `<path d="M0,1100 Q200,960 420,1060 Q640,940 860,1050 Q980,1000 1080,1040 L1080,1300 L0,1300 Z" fill="#9CC9A0"/>`;
  s += tree(80, 1300, 1.1) + tree(1000, 1300, 1.0) + `<rect x="0" y="${FLOOR}" width="1080" height="700" fill="#D9CDB8"/><path d="M380,${FLOOR} L700,${FLOOR} L820,2100 L260,2100 Z" fill="#C4B79F"/>`;
  s += sakeBarrels(820, FLOOR) + torii(540, FLOOR, 1.15);
  for (let i = 0; i < 6; i++) s += lantern(120 + i * 168, 880 + (i % 2) * 30, 0.9, lt, i);
  return s + petals(lt, 18);
}
function bgMaison(lt, FLOOR, nuit) {
  let s = `<rect x="0" y="0" width="1080" height="${FLOOR}" fill="#EBDCC0"/><rect x="0" y="1252" width="1080" height="10" fill="#8A6A4A"/>`;
  s += `<rect x="40" y="420" width="420" height="840" fill="#FBF6EA" stroke="#8A6A4A" stroke-width="16"/>`;
  for (let i = 1; i < 4; i++) s += `<line x1="${40 + i * 105}" y1="420" x2="${40 + i * 105}" y2="1260" stroke="#8A6A4A" stroke-width="6"/>`;
  for (let j = 1; j < 8; j++) s += `<line x1="40" y1="${420 + j * 105}" x2="460" y2="${420 + j * 105}" stroke="#8A6A4A" stroke-width="6"/>`;
  s += `<rect x="620" y="480" width="220" height="170" rx="6" fill="#8A6A4A"/><rect x="636" y="496" width="188" height="138" fill="#FFE4EE"/><g transform="translate(730 630) scale(0.35)">${character({ age: 'adulte', expr: 'joie', outfit: OUT.mariage })}</g>`;
  s += tatami(FLOOR) + `<rect x="700" y="1300" width="300" height="24" rx="6" fill="#8A5A3A"/><path d="M710,1324 L990,1324 Q1010,1380 1000,1420 L700,1420 Q690,1380 710,1324 Z" fill="#E07A5F"/><circle cx="780" cy="1284" r="14" fill="#FF9A2E"/><circle cx="806" cy="1286" r="14" fill="#FF9A2E"/>`;
  s += maneki(1000, 1250, 0.6, lt);
  if (nuit) s += `<rect x="0" y="0" width="1080" height="2100" fill="#141238" opacity=".62"/><circle cx="250" cy="600" r="46" fill="#FFF3C4" opacity=".8"/><rect x="560" y="300" width="160" height="60" rx="8" fill="#1A1428"/><text x="640" y="342" text-anchor="middle" font-size="36" font-weight="700" fill="#FF5A5A" font-family="JetBrains Mono">3:0${Math.floor(lt * 2) % 10}</text>`;
  return s;
}
function bgSalon(lt, FLOOR) {
  let s = `<rect x="0" y="0" width="1080" height="${FLOOR}" fill="#D9C7A8"/>` + tatami(FLOOR);
  s += `<rect x="640" y="760" width="340" height="230" rx="12" fill="#1A1428"/><rect x="656" y="776" width="308" height="198" fill="#4B8BE0" opacity="${0.5 + 0.2 * Math.sin(lt * 9)}"/><rect x="780" y="990" width="80" height="60" fill="#3A3A44"/>`;
  s += `<rect x="120" y="460" width="220" height="280" rx="8" fill="#F4F1EA" stroke="#8A6A4A" stroke-width="8"/><rect x="120" y="460" width="220" height="60" fill="#E94B5A"/>`;
  const page = Math.floor(lt * 6);
  s += `<text x="230" y="505" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">${['月', '火', '水', '木', '金', '土', '日'][page % 7]}</text><text x="230" y="680" text-anchor="middle" font-size="140" font-weight="900" fill="#1A1428">${(page % 30) + 1}</text>`;
  s += `<path d="M120,520 L340,520 L${340 - (lt * 6 % 1) * 220},${520 + (lt * 6 % 1) * 120} Z" fill="#E6E0D2" opacity=".9"/>`;
  s += `<rect x="180" y="1200" width="520" height="140" rx="40" fill="#7A9A6A"/><rect x="160" y="1150" width="560" height="80" rx="40" fill="#8AAE7A"/><rect x="200" y="1340" width="20" height="80" fill="#5A3A2A"/><rect x="660" y="1340" width="20" height="80" fill="#5A3A2A"/>`;
  return s;
}
function bgKonbini(lt, FLOOR) {
  let s = vgrad('#F4A04A', '#FFD98A', 0, 0, 1080, 1300) + `<circle cx="200" cy="560" r="90" fill="#FFF0B0" opacity=".9"/>` + birds(lt, 420);
  for (let i = 0; i < 7; i++) s += building(i * 160 - 20, 700 + rnd(i + 70) * 160, 150, 700, '#D98B5A', '#FFE2B8', 70 + i, 0.35);
  s += `<rect x="60" y="560" width="18" height="860" fill="#6E5A4A"/><rect x="980" y="540" width="18" height="880" fill="#6E5A4A"/>`;
  for (let i = 0; i < 3; i++) s += `<path d="M${30 + i * 40},605 Q540,${700 + i * 20} ${950 + i * 40},585" stroke="#3A3030" stroke-width="3" fill="none"/>`;
  s += `<rect x="560" y="880" width="500" height="540" fill="#F4F1EA"/><rect x="560" y="950" width="500" height="16" fill="#2E9E5B"/><rect x="560" y="966" width="500" height="12" fill="#FF8A3D"/><rect x="560" y="978" width="500" height="10" fill="#4B8BE0"/><text x="810" y="932" text-anchor="middle" font-size="46" font-weight="900" fill="#2E9E5B">コンビニ 24h</text><rect x="590" y="1010" width="440" height="300" fill="#BFE3F2"/>`;
  for (let r = 0; r < 3; r++) for (let i = 0; i < 13; i++) s += `<rect x="${614 + i * 30}" y="${1050 + r * 80}" width="22" height="30" rx="4" fill="${['#E94B5A', '#F2C230', '#4B8BE0', '#2E9E5B', '#FF8A3D'][(i + r * 2) % 5]}"/>`;
  s += `<rect x="0" y="${FLOOR}" width="1080" height="700" fill="#6B6E78"/><g transform="translate(70 ${FLOOR})"><rect x="0" y="-150" width="300" height="50" fill="#F2C230"/>`;
  for (let i = 0; i < 6; i++) s += `<path d="M${i * 60 + 30},-150 l30,0 l-30,50 l-30,0 Z" fill="#1A1A1A"/>`;
  s += `<rect x="10" y="-100" width="14" height="100" fill="#8F98A6"/><rect x="276" y="-100" width="14" height="100" fill="#8F98A6"/><circle cx="150" cy="-170" r="18" fill="#FF4A1A" opacity="${Math.sin(lt * 8) > 0 ? 1 : 0.3}"/></g>`;
  s += bonsai(1010, FLOOR) + cat(220, FLOOR - 150, lt);
  return s;
}
function bgParc(lt, FLOOR) {
  let s = vgrad('#F7B267', '#F79D84', 0, 0, 1080, 1300) + `<circle cx="300" cy="900" r="120" fill="#FFE5A0"/>`;
  s += `<path d="M120,1150 L470,780 Q540,740 610,780 L960,1150 Z" fill="#6A6F9E"/><path d="M470,780 Q540,740 610,780 L660,840 Q620,820 600,850 Q570,820 540,850 Q510,820 480,850 Q460,820 420,840 Z" fill="#fff"/>`;
  s += pagoda(930, 1090, 0.9, '#7A5A7E') + `<path d="M0,1080 Q270,1010 540,1080 Q810,1020 1080,1070 L1080,1300 L0,1300 Z" fill="#8FB07A"/>` + birds(lt, 560);
  s += `<rect x="0" y="1220" width="1080" height="200" fill="#7DBF6E"/><rect x="0" y="${FLOOR}" width="1080" height="700" fill="#6FA85E"/>`;
  for (let i = 0; i < 40; i++) { const x = rnd(i) * 1080, y = FLOOR + 20 + rnd(i + 9) * 400; s += `<path d="M${x},${y} l-6,-18 M${x},${y} l6,-18 M${x},${y} l0,-22" stroke="#4E8A42" stroke-width="4"/>`; }
  s += `<path d="M960,${FLOOR} Q940,1000 920,820" stroke="#6B4A3A" stroke-width="34" fill="none" stroke-linecap="round"/>`;
  [[920, 700, 120], [800, 760, 90], [1040, 720, 90], [860, 600, 90]].forEach(([x, y, r]) => s += sakura(x, y, r, 6));
  s += `<g transform="translate(110 1420)"><rect x="-14" y="-110" width="28" height="110" fill="#9A9690"/><rect x="-30" y="-190" width="60" height="60" fill="#9A9690"/><rect x="-16" y="-176" width="32" height="32" fill="#FFE5A0" opacity="${0.6 + 0.3 * Math.sin(lt * 3)}"/><path d="M-56,-190 L0,-236 L56,-190 Z" fill="#8A8680"/></g>`;
  return s + petals(lt, 22);
}

function scene(sc, t) {
  const lt = t - sc.t0;
  GID = 0;
  let s = `<rect width="${W}" height="${H}" fill="${sc.bg}"/><defs><radialGradient id="spot" cx="50%" cy="55%" r="55%"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>`;
  if (sc.kind === 'roue' || sc.kind === 'fin') {
    s += vgrad('#2A2458', '#141128') + rays(540, 980, lt * 20, '#fff', 0.05);
    for (let i = 0; i < 40; i++) s += `<circle cx="${rnd(i) * 1080}" cy="${rnd(i + 50) * 1920}" r="${2 + rnd(i + 9) * 4}" fill="#fff" opacity="${0.2 + 0.6 * Math.abs(Math.sin(lt * 3 + i))}"/>`;
    if (sc.kind === 'roue') {
      const p = clamp(lt / 2.3), rot = 1800 * easeOut(p), shake = p >= 1 ? Math.sin(lt * 40) * Math.max(0, 1 - (lt - 2.3) * 3) * 4 : 0;
      s += wheel(rot + shake);
      if (lt > 2.3) s += confetti(lt - 2.3) + bigText('JAPON', 1400, 150, lt, 2.3);
      s += bigText('⚠ RIEN NE SE PASSERA COMME PRÉVU', 1490, 46, lt, at(sc, 'rien'), { fill: '#FFE14F' });
    } else {
      s += wheel(-360 * easeIn(lt / 5) * 6, 540, 990, 290);
      [['🇲🇦', 'Maroc !!', 120, 1.0], ['🇧🇷', 'Le Brésil 🔥', 700, 1.5], ['🇩🇿', 'Algérie svp', 160, 2.1], ['🇮🇳', 'Inde !', 760, 2.6], ['🇸🇳', 'Sénégal', 240, 3.1]].forEach(([f, txt, x, t0], i) => {
        if (lt < t0) return;
        const k = 1.25 * back((lt - t0) / 0.35), y = 340 + i * 62 - (lt - t0) * 20, w = txt.length * 22 + 90;
        s += `<g transform="translate(${x} ${y}) scale(${k})" opacity="${clamp(2.5 - (lt - t0))}"><rect x="0" y="-40" width="${w}" height="62" rx="31" fill="#fff"/><path d="M24,18 L14,40 L44,20 Z" fill="#fff"/><text x="20" y="4" font-size="34">${f}</text><text x="66" y="2" font-size="30" font-weight="800" fill="#1A1428">${esc(txt)}</text></g>`;
      });
      s += bigText('COMMENTE TON PAYS 👇', 1385, 80, lt, 0.3) + chip('LE PLUS COMMENTÉ = ÉPISODE 2', 540, 1470, lt, 1.4, ORANGE, '#1A1428', 46);
    }
    return s;
  }
  const FLOOR = 1420; SHIFT = 110;
  const B = BEATS[sc.idx], dur = sc.t1 - sc.t0, kP = at(sc, B.P), kS = at(sc, B.S), kN = B.N.map(w => at(sc, w));
  // caméra : entrée en glissant, zoom lent, coups de zoom, secousses
  let z = 1 + 0.06 * lt / dur, dim = 0;
  for (const k of [kP, kS, ...kN]) if (lt > k) { z += 0.03 * easeOut((lt - k) / 0.2); dim = Math.max(dim, 0.28 * Math.exp(-(lt - k) / 0.6) * clamp((lt - k) / 0.08)); }
  let shake = lt > kP ? 16 * Math.exp(-(lt - kP) / 0.25) : 0;
  if (sc.idx === 0 && lt > kP && lt < kS) shake = 26; // le séisme
  const sx = Math.sin(lt * 61) * shake, sy = Math.cos(lt * 47) * shake * 0.7;
  const slide = 260 * (1 - easeOut(lt / 0.3)) * (sc.idx % 2 ? -1 : 1);
  const fx = B.x, fy = 760;
  const ob = bigText, oc = chip;
  OVER = []; bigText = (...a) => over(ob(...a)); chip = (...a) => over(oc(...a));
  s += `<g transform="translate(${sx + slide} ${sy}) translate(${fx} ${fy}) scale(${z}) translate(${-fx} ${-fy})"><g transform="translate(0 ${-SHIFT})">`;
  const P = lt > kP, S = lt > kS;
  switch (sc.idx) {
    case 0: { // naissance : la terre tremble
      s += bgMaternite(lt, FLOOR);
      const q = P && !S ? Math.sin(lt * 40) * 6 : 0;
      s += `<g transform="rotate(${q} 380 1420)"><rect x="180" y="1080" width="400" height="24" rx="10" fill="#fff"/><rect x="180" y="1080" width="24" height="340" rx="10" fill="#fff"/><rect x="556" y="1080" width="24" height="340" rx="10" fill="#fff"/><rect x="204" y="1240" width="352" height="40" rx="12" fill="#E9E3FF"/>`;
      s += hero(character({ age: 'bebe', expr: P && !S ? 'surpris' : 'joie' }), 380, 1260, 2.6, lt);
      for (let i = 0; i < 9; i++) s += `<rect x="${222 + i * 38}" y="1150" width="12" height="230" rx="6" fill="#fff"/>`;
      s += `<rect x="180" y="1150" width="400" height="20" rx="10" fill="#fff"/><rect x="180" y="1370" width="400" height="24" rx="10" fill="#fff"/></g>`;
      if (P && !S) for (let i = 0; i < 5; i++) { const p = ((lt - kP) * 1.5 + i / 5) % 1; s += `<rect x="${100 + i * 200}" y="${300 + p * 1100}" width="14" height="14" fill="#B9AEF0" transform="rotate(${p * 300} ${107 + i * 200} ${307 + p * 1100})"/>`; }
      s += bigText('1 GRAND SÉISME SUR 5', 560, 72, lt, kN[0], { fill: '#FFE14F' }) + bigText('EST AU JAPON', 650, 60, lt, kN[0] + 0.2);
      s += chip('BÉBÉS : 2× PLUS SÛR QU\'EN 🇫🇷', 540, 1560, lt, kS + 0.2, '#fff', '#1A1428', 40);
      break;
    }
    case 1: { // 6 ans : le corbeau
      s += bgRue(lt, FLOOR);
      const kO = at(sc, 'onigiri'), kM = kN[0];
      const big = lt > kS ? 1300 - 470 * easeOut((lt - kS) / 0.6) : 1400;
      s += `<g transform="translate(${big} ${FLOOR}) scale(1.5)">${character({ age: 'ado', expr: 'joie', outfit: OUT.ecolier })}</g>`;
      s += hero(character({ age: 'enfant', expr: S ? 'joie' : (P ? 'surpris' : 'fier'), outfit: OUT.ecolier }), 540, FLOOR, 2.0, lt);
      s += `<ellipse cx="540" cy="${FLOOR - 276 * 2.0 * HS + 16 * HS}" rx="${128 * HS}" ry="${44 * HS}" fill="#F7D53B" transform="translate(0 ${Math.sin(lt * 5.2) * 6})"/>`;
      s += `<rect x="300" y="${FLOOR - 120}" width="110" height="120" rx="18" fill="#D8322E"/><rect x="300" y="${FLOOR - 120}" width="110" height="34" rx="14" fill="#B02522"/>`;
      const hand = [623, 1275];
      if (lt < kP) s += onigiri(hand[0] + 10, hand[1], 1.1);
      if (lt >= kP && lt < kO + 2.2) { // le corbeau plonge, attrape, repart
        let cx, cy;
        if (lt < kO) { const p = easeIn((lt - kP) / Math.max(0.3, kO - kP)); cx = 1180 - (1180 - hand[0]) * p; cy = 420 + (hand[1] - 70 - 420) * p; s += onigiri(hand[0] + 10, hand[1], 1.1); }
        else { const p = easeIn(clamp((lt - kO - 0.25) / 1.9)); cx = hand[0] - 40 - 900 * p; cy = hand[1] - 70 - 1000 * p; s += onigiri(cx + 20, cy + 80, 0.9); }
        s += crow(cx, cy, lt, 2.2, -1);
        if (lt > kO && lt < kO + 1.0) s += `<text x="${cx + 200}" y="${cy - 40}" text-anchor="middle" font-size="72" stroke="#fff" stroke-width="8" paint-order="stroke" font-weight="900" fill="#1A1428">カー!</text>`;
      }
      if (lt > kM) { const p = easeOut((lt - kM) / 0.5); s += onigiri(big - 70 - (big - 70 - hand[0] - 10) * p, hand[1] - 60 * Math.sin(p * Math.PI), 1.1); }
      s += bigText("À L'ÉCOLE SANS LES PARENTS", 560, 62, lt, 0.2);
      s += chip('ON MARCHE EN GROUPE DE QUARTIER', 540, 1560, lt, kS + 0.2, ORANGE, '#1A1428', 40);
      break;
    }
    case 2: { // 15 ans : endormi au juku, KitKat, admis
      s += bgJuku(lt, FLOOR);
      const kA = kN[1], sleep = P && !S;
      const lean = sleep ? 7 * easeOut((lt - kP) / 0.4) : (S ? 7 * (1 - easeOut((lt - kS) / 0.3)) : 0);
      s += `<g transform="rotate(${lean} 400 ${FLOOR})">` + hero(character({ age: 'ado', expr: lt > kA ? 'fier' : (sleep ? 'epuise' : 'neutre'), outfit: OUT.ado }), 400, FLOOR, 1.75, lt) + `</g>`;
      s += `<rect x="190" y="${FLOOR - 250}" width="420" height="30" rx="8" fill="#B58A5A"/><rect x="190" y="${FLOOR - 220}" width="420" height="220" fill="#8A6A4A"/><path d="M300,${FLOOR - 250} l50,-50 l60,0 l-50,50 Z" fill="#F4F1EA"/>`;
      if (sleep) s += zzz(500, 860, lt);
      if (S) { const p = easeOut((lt - kS) / 0.4); s += kitkat(1200 - 680 * p, FLOOR - 290, -10 * (1 - p)); s += `<path d="M${1300 - 680 * p},${FLOOR - 300} L${1150 - 680 * p + 60},${FLOOR - 300}" stroke="#E6B48C" stroke-width="34" stroke-linecap="round"/>`; }
      s += chip('JUKU : 1 COLLÉGIEN SUR 2', 540, 1560, lt, kN[0], ORANGE, '#1A1428', 42);
      if (S && lt < kA) s += chip('« KITTO KATSU » = TU VAS GAGNER', 540, 650, lt, kS + 0.3, '#D8231F', '#fff', 40);
      s += hanko(lt, kA);
      if (lt > kA) s += confetti(lt - kA, 40);
      break;
    }
    case 3: { // 25 ans : endormi dans le métro
      s += bgMetro(lt, FLOOR);
      const sleep = P && !S, sway = Math.sin(lt * 3.4) * (sleep ? 6 : 2);
      s += `<g transform="rotate(${sway} 480 ${FLOOR})">` + hero(character({ age: 'adulte', expr: S ? 'joie' : (sleep ? 'epuise' : 'neutre'), outfit: OUT.costume }), 480, FLOOR, 1.75, lt) + `</g>`;
      if (sleep) s += zzz(560, 760, lt);
      const k17 = kN[0], k11 = kN[1];
      if (lt > k17 && lt < kS + 0.2) {
        s += bigText('17 JOURS', 560, 150, lt, k17, { fill: lt > k11 ? '#9FB4D9' : '#fff' });
        if (lt > k11) { const p = easeOut((lt - k11) / 0.25); s += over(`<line x1="300" y1="${510 + SHIFT}" x2="${300 + 480 * p}" y2="${510 + SHIFT - 40 * p}" stroke="#E94B5A" stroke-width="20" stroke-linecap="round"/>`); }
        s += chip('11 PRIS', 540, 650, lt, k11 + 0.1, ORANGE, '#1A1428', 60);
      }
      s += chip('LOI 2019 : 5 JOURS MINIMUM', 540, 600, lt, kN[2], '#2E9E5B', '#fff', 52);
      break;
    }
    case 4: { // 31 ans : mariage, bébé qui ne dort pas, congé papa
      const kB = at(sc, 'bébé');
      if (lt < kB) {
        s += bgTorii(lt, FLOOR) + hero(character({ age: 'adulte', expr: 'joie', outfit: OUT.mariage }), 460, FLOOR, 1.75, lt);
        s += bigText('MARIAGE !', 560, 110, lt, 0.1);
      } else if (!S) {
        s += bgMaison(lt, FLOOR, true);
        s += hero(character({ age: 'adulte', expr: 'epuise', outfit: OUT.costume }), 400, FLOOR, 1.75, lt);
        const cry = Math.sin(lt * 14) * 6;
        s += `<g transform="translate(${720 + cry} ${FLOOR - 60})">` + character({ age: 'bebe', expr: 'triste' }).replace('<g>', '<g transform="scale(1.4)">') + `</g>`;
        s += `<text x="760" y="${FLOOR - 330}" text-anchor="middle" font-size="64" font-weight="900" fill="#FFE14F" transform="rotate(${cry} 760 ${FLOOR - 330})">OUIIIN !</text>`;
      } else {
        s += bgMaison(lt, FLOOR, false);
        s += hero(character({ age: 'adulte', expr: 'joie', outfit: { top: '#F2C230', topSh: '#D6A41C', pants: '#3A4256', shoes: '#F4F1EA' } }), 400, FLOOR, 1.75, lt);
        s += `<g transform="translate(560 ${FLOOR - 250 + Math.sin(lt * 5.2) * 6}) scale(1.1)">${character({ age: 'bebe', expr: 'joie' })}</g>`;
        s += chip('CONGÉ PAPA N°1 MONDIAL (UNICEF)', 540, 600, lt, kN[0], '#2E9E5B', '#fff', 40);
        s += chip('1 PAPA SUR 2 LE PREND', 540, 1560, lt, kN[1], ORANGE, '#1A1428', 48);
      }
      break;
    }
    case 5: { // 67 ans : retraite, ennui, retour au travail
      if (!P) {
        s += bgSalon(lt, FLOOR) + `<rect x="0" y="0" width="1080" height="${FLOOR}" fill="#FFE5A0" opacity=".5"/>`;
        s += `<path d="M120,420 Q540,500 960,420" stroke="#8A6A4A" stroke-width="4" fill="none"/>` + [...'おつかれさま'].map((c, i) => `<g transform="translate(${190 + i * 140} ${450 + Math.sin(i / 5 * Math.PI) * 30}) rotate(${Math.sin(lt * 3 + i) * 5})"><path d="M-50,0 L50,0 L0,90 Z" fill="${['#E94B5A', '#F2C230', '#4B8BE0', '#2E9E5B', '#FF8A3D', '#9B5DE5'][i]}"/><text y="44" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">${c}</text></g>`).join('');
        s += hero(noCane(character({ age: 'vieux', expr: 'joie', outfit: OUT.costume })), 540, FLOOR, 1.75, lt) + confetti(lt, 40);
        s += bigText('LA RETRAITE !', 560, 100, lt, 0.1, { fill: '#FFE14F' });
      } else if (!S) {
        s += bgSalon(lt, FLOOR);
        s += `<g transform="rotate(-8 440 ${FLOOR})">` + hero(noCane(character({ age: 'vieux', expr: 'epuise', outfit: OUT.vieux })), 440, FLOOR, 1.75, lt) + `</g>`;
        s += `<text x="560" y="860" font-size="54" font-weight="900" fill="#1A1428" opacity="${0.5 + 0.5 * Math.sin(lt * 4)}">...</text>`;
        s += bigText('1 SEMAINE PLUS TARD', 560, 66, lt, at(sc, 'semaine'));
      } else {
        s += bgKonbini(lt, FLOOR);
        s += hero(noCane(character({ age: 'vieux', expr: 'fier', outfit: OUT.gilet })), 540, FLOOR, 1.75, lt);
        const cs = 1.75 * HS, headTop = FLOOR - 362 * cs + Math.sin(lt * 5.2) * 6;
        s += `<g transform="translate(540 ${headTop}) scale(${HS})"><path d="M-112,64 Q0,-40 112,64 Z" fill="#2F5FA8"/><rect x="40" y="52" width="110" height="24" rx="12" fill="#2F5FA8"/></g>`;
        s += `<g transform="rotate(${Math.sin(lt * 4) * 25} 640 1110)"><rect x="632" y="960" width="16" height="150" rx="8" fill="#FF3A1A"/></g>`;
        s += chip('PLUS D\'1 SUR 2 TRAVAILLE (65-69 ANS)', 540, 1560, lt, kN[0], ORANGE, '#1A1428', 38);
      }
      break;
    }
    case 6: { // 81 ans : la course
      s += bgParc(lt, FLOOR);
      const wx = Math.min(820, 260 + 95 * lt), hx = Math.min(560, 120 + 62 * lt);
      const hop = Math.abs(Math.sin(lt * 9)) * 22;
      s += `<g transform="translate(${wx} ${FLOOR - hop}) scale(${1.6 * HS})">${wife()}</g>`;
      s += `<g transform="translate(${hx} ${FLOOR - Math.abs(Math.sin(lt * 5)) * 8}) scale(${1.6 * HS}) rotate(4)">${character({ age: 'vieux', expr: S ? 'joie' : (P ? 'epuise' : 'surpris'), outfit: OUT.vieux })}</g>`;
      for (let i = 0; i < 3; i++) s += `<line x1="${wx - 120 - i * 30}" y1="${FLOOR - 300 + i * 50}" x2="${wx - 200 - i * 30}" y2="${FLOOR - 300 + i * 50}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".7"/>`;
      s += bigText('87 ANS', 540, 210, lt, kN[0], { fill: '#FFE14F' }) + chip('RECORD DU MONDE 🏆', 540, 650, lt, kN[0] + 0.25, '#fff', '#1A1428', 48);
      s += chip('LUI : 81 ANS · 🇫🇷 80', 540, 1560, lt, kN[0] + 0.6, ORANGE, '#1A1428', 44);
      break;
    }
  }
  s += stamp('PROBLÈME !', '#E94B5A', lt, kP) + stamp('SOLUTION ✓', '#2E9E5B', lt, kS);
  bigText = ob; chip = oc;
  s += `</g></g><rect width="${W}" height="${H}" fill="#0E0A1E" opacity="${dim}"/>`;
  s += `<g transform="translate(0 ${-SHIFT})">${OVER.join('')}</g>`;
  OVER = null; SHIFT = 0;
  return s;
}
