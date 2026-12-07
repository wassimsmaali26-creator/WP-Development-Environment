// Personnage récurrent de « La roue de la vie » — dessiné en SVG.
// character({age, expr, outfit}) renvoie un <g> SVG, pieds en (0,0).
(function (root) {
  const SKIN = '#E6B48C', SKIN_SH = '#D39C74', CHEEK = '#F08A7E';
  const HAIR = '#3A2A22', HAIR_OLD = '#C9C4BE';
  const SCARF = '#FF9A2E', SCARF_SH = '#E07A12';
  const AGES = {
    bebe:   { r: 54, torsoH: 52,  torsoW: 74,  legH: 30,  legW: 22, armL: 42, neck: 2 },
    enfant: { r: 60, torsoH: 82,  torsoW: 78,  legH: 78,  legW: 24, armL: 70, neck: 4 },
    ado:    { r: 60, torsoH: 112, torsoW: 88,  legH: 124, legW: 26, armL: 100, neck: 8 },
    adulte: { r: 60, torsoH: 128, torsoW: 104, legH: 142, legW: 30, armL: 114, neck: 10 },
    vieux:  { r: 60, torsoH: 120, torsoW: 104, legH: 130, legW: 30, armL: 108, neck: 6 },
  };
  const OUTFITS = {
    defaut: { top: '#4C78C8', topSh: '#3C63A8', pants: '#2E3550', shoes: '#F2EEE8' },
    bebe:   { top: '#8FC3F0', topSh: '#76ACDA', pants: '#8FC3F0', shoes: '#8FC3F0' },
  };
  function face(r, expr, age) {
    const ex = 0.36 * r, ey = 0.02 * r, erx = 0.19 * r, ery = 0.23 * r, pr = 0.12 * r;
    let s = '';
    const old = age === 'vieux';
    // joues
    s += `<ellipse cx="${-0.55*r}" cy="${0.32*r}" rx="${0.15*r}" ry="${0.09*r}" fill="${CHEEK}" opacity=".45"/>`;
    s += `<ellipse cx="${0.55*r}" cy="${0.32*r}" rx="${0.15*r}" ry="${0.09*r}" fill="${CHEEK}" opacity=".45"/>`;
    const closed = expr === 'fier';
    for (const sx of [-1, 1]) {
      const x = sx * ex;
      if (closed) {
        s += `<path d="M${x-erx},${ey+2} Q${x},${ey-ery} ${x+erx},${ey+2}" stroke="#2A1E18" stroke-width="${0.06*r}" fill="none" stroke-linecap="round"/>`;
        if (old) s += `<circle cx="${x}" cy="${ey}" r="${0.27*r}" fill="none" stroke="#5A4A40" stroke-width="${0.04*r}"/>`;
        continue;
      }
      const k = expr === 'surpris' ? 1.1 : 1;
      s += `<ellipse cx="${x}" cy="${ey}" rx="${erx*k}" ry="${ery*k}" fill="#fff"/>`;
      const p = expr === 'surpris' ? pr*0.75 : pr;
      const py = expr === 'triste' ? ey + 0.05*r : ey + 0.02*r;
      s += `<circle cx="${x + sx*0.01*r}" cy="${py}" r="${p}" fill="#2A1E18"/>`;
      s += `<circle cx="${x + 0.04*r}" cy="${py - 0.05*r}" r="${p*0.38}" fill="#fff"/>`;
      if (expr === 'epuise') { // paupières lourdes + cernes
        s += `<path d="M${x-erx-1},${ey+0.02*r} A${erx+1} ${ery+1} 0 0 1 ${x+erx+1},${ey+0.02*r} Z" fill="${SKIN_SH}"/>`;
        s += `<path d="M${x-erx-2},${ey+0.02*r} L${x+erx+2},${ey+0.02*r}" stroke="#2A1E18" stroke-width="${0.045*r}" stroke-linecap="round"/>`;
        s += `<path d="M${x-erx},${ey+ery+0.04*r} Q${x},${ey+ery+0.12*r} ${x+erx},${ey+ery+0.04*r}" stroke="#9C6E5A" stroke-width="${0.03*r}" fill="none" opacity=".6"/>`;
      }
      if (old) s += `<circle cx="${x}" cy="${ey}" r="${0.27*r}" fill="none" stroke="#5A4A40" stroke-width="${0.04*r}"/>`;
    }
    if (old) s += `<path d="M${-0.09*r},${ey-0.02*r} Q0,${ey-0.08*r} ${0.09*r},${ey-0.02*r}" stroke="#5A4A40" stroke-width="${0.04*r}" fill="none"/>`;
    // sourcils
    const bc = old ? '#9A948E' : HAIR, by = ey - ery - 0.1*r, bw = 0.15*r, bt = 0.055*r;
    const tilt = { neutre: 0, joie: -0.04, triste: 0.1, surpris: -0.12, epuise: 0.02, fier: -0.06 }[expr] || 0;
    const lift = { surpris: -0.08, joie: -0.03, fier: -0.04 }[expr] || 0;
    for (const sx of [-1, 1]) {
      const x = sx * ex, inner = x - sx*bw, outer = x + sx*bw;
      const yi = by + lift*r - (expr==='triste' ? tilt*r : 0) + (expr==='epuise'? 0.03*r:0);
      const yo = by + lift*r + (expr==='triste' ? 0.03*r : -tilt*r*0.3);
      s += `<path d="M${inner},${yi} Q${x},${Math.min(yi,yo)-0.05*r} ${outer},${yo}" stroke="${bc}" stroke-width="${bt}" fill="none" stroke-linecap="round"/>`;
    }
    // nez
    s += `<path d="M${-0.05*r},${0.2*r} Q0,${0.25*r} ${0.05*r},${0.2*r}" stroke="${SKIN_SH}" stroke-width="${0.04*r}" fill="none" stroke-linecap="round"/>`;
    // bouche
    const my = 0.42 * r;
    if (expr === 'joie') {
      s += `<path d="M${-0.2*r},${my-0.03*r} Q0,${my-0.06*r} ${0.2*r},${my-0.03*r} Q${0.17*r},${my+0.22*r} 0,${my+0.22*r} Q${-0.17*r},${my+0.22*r} ${-0.2*r},${my-0.03*r} Z" fill="#7A2E2A"/>`;
      s += `<ellipse cx="0" cy="${my+0.14*r}" rx="${0.09*r}" ry="${0.06*r}" fill="#E8706A"/>`;
      s += `<path d="M${-0.16*r},${my-0.02*r} L${0.16*r},${my-0.02*r} L${0.14*r},${my+0.03*r} L${-0.14*r},${my+0.03*r} Z" fill="#fff"/>`;
    } else if (expr === 'triste') {
      s += `<path d="M${-0.12*r},${my+0.06*r} Q0,${my-0.06*r} ${0.12*r},${my+0.06*r}" stroke="#7A2E2A" stroke-width="${0.05*r}" fill="none" stroke-linecap="round"/>`;
      s += `<path d="M${0.42*r},${0.22*r} q${0.05*r},${0.1*r} 0,${0.15*r} q${-0.05*r},${-0.05*r} 0,${-0.15*r} Z" fill="#7CC8FF"/>`;
    } else if (expr === 'surpris') {
      s += `<ellipse cx="0" cy="${my+0.03*r}" rx="${0.08*r}" ry="${0.11*r}" fill="#7A2E2A"/>`;
    } else if (expr === 'epuise') {
      s += `<path d="M${-0.12*r},${my} q${0.06*r},${-0.04*r} ${0.12*r},0 t${0.12*r},0" stroke="#7A2E2A" stroke-width="${0.045*r}" fill="none" stroke-linecap="round"/>`;
      s += `<path d="M${0.78*r},${-0.45*r} q${0.07*r},${0.13*r} 0,${0.2*r} q${-0.07*r},${-0.07*r} 0,${-0.2*r} Z" fill="#9ED8FF"/>`;
    } else if (expr === 'fier') {
      s += `<path d="M${-0.17*r},${my-0.02*r} Q0,${my+0.16*r} ${0.17*r},${my-0.04*r}" stroke="#7A2E2A" stroke-width="${0.055*r}" fill="none" stroke-linecap="round"/>`;
    } else {
      s += `<path d="M${-0.13*r},${my} Q0,${my+0.1*r} ${0.13*r},${my}" stroke="#7A2E2A" stroke-width="${0.05*r}" fill="none" stroke-linecap="round"/>`;
    }
    if (old) {
      s += `<path d="M${-0.62*r},${-0.05*r} q${0.06*r},${0.05*r} ${0.12*r},0" stroke="${SKIN_SH}" stroke-width="${0.025*r}" fill="none"/>`;
      s += `<path d="M${0.5*r},${-0.05*r} q${0.06*r},${0.05*r} ${0.12*r},0" stroke="${SKIN_SH}" stroke-width="${0.025*r}" fill="none"/>`;
    }
    return s;
  }
  function hair(r, age) {
    const c = age === 'vieux' ? HAIR_OLD : HAIR;
    if (age === 'bebe') // petit épi seulement
      return `<path d="M-4,${-r+2} q-6,-22 10,-30 q-10,14 4,28 Z" fill="${c}"/>`;
    let s = '';
    if (age === 'vieux') {
      s += `<path d="M${-r*0.98},${-0.05*r} Q${-r*1.05},${-0.6*r} ${-0.6*r},${-0.75*r} L${-0.45*r},${-0.55*r} Q${-0.8*r},${-0.4*r} ${-0.8*r},${0.05*r} Z" fill="${c}"/>`;
      s += `<path d="M${r*0.98},${-0.05*r} Q${r*1.05},${-0.6*r} ${0.6*r},${-0.75*r} L${0.45*r},${-0.55*r} Q${0.8*r},${-0.4*r} ${0.8*r},${0.05*r} Z" fill="${c}"/>`;
      s += `<path d="M-2,${-r+3} q-5,-18 9,-24 q-8,12 3,23 Z" fill="${c}"/>`;
      return s;
    }
    // casque de cheveux + frange + épi
    s += `<path d="M${-r*1.02},${-0.05*r} Q${-r*1.1},${-r*1.12} 0,${-r*1.1} Q${r*1.1},${-r*1.12} ${r*1.02},${-0.05*r} Q${r*0.92},${-0.42*r} ${r*0.55},${-0.5*r} Q${r*0.3},${-0.36*r} ${r*0.05},${-0.48*r} Q${-r*0.25},${-0.34*r} ${-r*0.5},${-0.5*r} Q${-r*0.92},${-0.42*r} ${-r*1.02},${-0.05*r} Z" fill="${c}"/>`;
    s += `<path d="M${-0.05*r},${-r*1.06} q${-0.12*r},${-0.38*r} ${0.18*r},${-0.5*r} q${-0.14*r},${0.22*r} ${0.06*r},${0.5*r} Z" fill="${c}"/>`;
    return s;
  }
  function scarf(cx, y, w, age) {
    const h = age === 'bebe' ? 14 : 20;
    let s = `<rect x="${cx - w/2}" y="${y - h/2}" width="${w}" height="${h}" rx="${h/2}" fill="${SCARF}"/>`;
    const tx = cx + w*0.18, tl = age === 'bebe' ? 30 : (age === 'enfant' ? 48 : 70);
    s += `<path d="M${tx-9},${y} L${tx+9},${y} L${tx+12},${y+tl} L${tx-6},${y+tl} Z" fill="${SCARF_SH}"/>`;
    for (let i = 0; i < 3; i++) s += `<rect x="${tx-5+i*6}" y="${y+tl}" width="3" height="9" rx="1.5" fill="${SCARF_SH}"/>`;
    s += `<rect x="${cx - w/2}" y="${y - h/2 + h*0.62}" width="${w}" height="${h*0.18}" fill="#fff" opacity=".35"/>`;
    return s;
  }
  function character({ age = 'adulte', expr = 'neutre', outfit } = {}) {
    const a = AGES[age], o = outfit || (age === 'bebe' ? OUTFITS.bebe : OUTFITS.defaut);
    const hunch = age === 'vieux' ? 6 : 0;
    const legTop = -a.legH, torsoTop = legTop - a.torsoH, neckTop = torsoTop - a.neck;
    const headCy = neckTop - a.r * 0.86 + hunch;
    let s = `<g>`;
    // ombre au sol
    s += `<ellipse cx="0" cy="4" rx="${a.torsoW*0.8}" ry="10" fill="#000" opacity=".25"/>`;
    // jambes
    const lg = a.torsoW * 0.22;
    for (const sx of [-1, 1]) {
      s += `<rect x="${sx*lg - a.legW/2}" y="${legTop - 6}" width="${a.legW}" height="${a.legH + 6}" rx="${a.legW*0.35}" fill="${o.pants}"/>`;
      s += `<ellipse cx="${sx*lg + sx*4}" cy="-4" rx="${a.legW*0.75}" ry="9" fill="${o.shoes}"/>`;
    }
    // bras
    for (const sx of [-1, 1]) {
      const ax = sx * (a.torsoW/2 + 2);
      s += `<rect x="${ax - 12}" y="${torsoTop + 8}" width="24" height="${a.armL}" rx="12" fill="${o.topSh}" transform="rotate(${sx*-6} ${ax} ${torsoTop+8})"/>`;
      const hx = ax + sx * Math.sin(6*Math.PI/180) * a.armL, hy = torsoTop + 8 + a.armL;
      s += `<circle cx="${hx}" cy="${hy}" r="13" fill="${SKIN}"/>`;
    }
    // canne
    if (age === 'vieux') {
      const hx = a.torsoW/2 + 14, hy = torsoTop + 8 + a.armL;
      s += `<path d="M${hx+4},${hy-6} q14,-8 18,6 L${hx+22},0" stroke="#7A4E2E" stroke-width="7" fill="none" stroke-linecap="round"/>`;
    }
    // torse
    const tw = a.torsoW;
    s += `<path d="M${-tw/2},${legTop + 4} L${-tw/2},${torsoTop + tw*0.28} Q${-tw/2},${torsoTop} ${-tw/2 + tw*0.28},${torsoTop} L${tw/2 - tw*0.28},${torsoTop} Q${tw/2},${torsoTop} ${tw/2},${torsoTop + tw*0.28} L${tw/2},${legTop + 4} Q0,${legTop + 12} ${-tw/2},${legTop + 4} Z" fill="${o.top}"/>`;
    s += `<rect x="${-tw*0.22}" y="${torsoTop + a.torsoH*0.55}" width="${tw*0.44}" height="${a.torsoH*0.22}" rx="8" fill="${o.topSh}" opacity="${age==='bebe'?0:1}"/>`;
    // cou
    s += `<rect x="-11" y="${neckTop - 4}" width="22" height="${a.neck + 8}" fill="${SKIN_SH}"/>`;
    // écharpe
    s += scarf(0, torsoTop + 2, tw * 0.62, age);
    // tête
    const r = a.r;
    s += `<g transform="translate(0 ${headCy})">`;
    s += `<ellipse cx="${-r*1.0}" cy="${0.08*r}" rx="${0.16*r}" ry="${0.2*r}" fill="${SKIN_SH}"/>`;
    s += `<ellipse cx="${r*1.0}" cy="${0.08*r}" rx="${0.16*r}" ry="${0.2*r}" fill="${SKIN_SH}"/>`;
    s += `<ellipse cx="0" cy="0" rx="${r*1.02}" ry="${r}" fill="${SKIN}"/>`;
    s += hair(r, age) + face(r, expr, age) + `</g>`;
    return s + `</g>`;
  }
  root.character = character; root.CHAR_AGES = AGES; root.CHAR_OUTFITS = OUTFITS;
  if (typeof module !== 'undefined') module.exports = { character, AGES, OUTFITS };
})(typeof window !== 'undefined' ? window : globalThis);
