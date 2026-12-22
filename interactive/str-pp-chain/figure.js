/* A1, chapter 7, fig:str-pp-chain. The proton-proton chain (the ppI branch) step by step, after the still program
   figs/A1/a1-07-pp-chain.py: protons in the accent colour, neutrons in grey. The chain is the five reactions that make
   one helium nucleus, in order (sec:str-fusion, "The proton-proton chain"):
     1, 2  p + p -> d + e+ + nu_e     (twice)
     3, 4  d + p -> He-3 + gamma      (twice)
     5     He-3 + He-3 -> He-4 + p + p (once)
   The reader sets the step, from 0 (before the first reaction) to 5 (the whole chain). The pot starts with the six
   protons that go in; two of them come back at the end, so four make the helium nucleus, as the still program
   counts. The upper part lists the five reactions as in the still: the ones made are drawn in full, the one just
   made is shaded, and the ones still to come are faint. The lower part shows the nuclei present after the step, the
   ones just made ringed, and the running count: positrons, neutrinos and gamma rays given out, protons taken in and
   given back, the mass of the nuclei and the mass they have lost.

   The bookkeeping of the mass: Delta m is the mass of the nuclei only, the six protons at the start less the nuclei
   present now. A positron leaves the count when it is made, so its mass is part of Delta m and of the energy given
   out, as are the energies of the neutrinos and the gamma rays. The neutrinos are taken as massless. After step 5,
   Delta m = 4 m_p - m_alpha = 0.027600 u, 0.00685 of the mass of the four protons used, and Delta m c^2 = 25.71 MeV
   (eq:str-mass-defect). When the two positrons meet two electrons of the gas, the mass of the two electrons adds
   2 m_e c^2 = 1.02 MeV, 26.73 MeV in all, the mass of four hydrogen atoms less that of one helium atom (sec:str-fusion,
   "Four protons and a helium nucleus"); the model gives it as Eall, which counts one electron for each positron made.
   The masses are the nuclear masses of CODATA 2022 [@mohr2025]: proton 1.0072764665789 u, deuteron 2.013553212544 u,
   helion (the helium-3 nucleus) 3.014932246932 u, alpha particle 4.001506179129 u, electron 0.0005485799090441 u;
   1 u = 931.494 MeV, as the text. The text quotes m_p and m_alpha to six decimals, 1.007276 u and 4.001506 u; their
   difference 4 m_p - m_alpha is 0.027598 u, and the text's 0.027600 u is that of the full values, used here. The
   charge (the protons of the nuclei and the positrons) and the number of nucleons stay 6 at every step.
   The start value is step 5, the whole chain, which is the still picture. */
phbFigure("str-pp-chain", (function () {
  var W = 600, H = 400;
  var MP = 1.0072764665789, MD = 2.013553212544, MH = 3.014932246932, MA = 4.001506179129;
  var ME = 0.0005485799090441, UMEV = 931.494;
  // the nuclei: protons and neutrons, the mass in u, the name with the mass number
  var NUC = {
    p: { z: 1, n: 0, m: MP, name: "¹H" }, d: { z: 1, n: 1, m: MD, name: "²H" },
    h3: { z: 2, n: 1, m: MH, name: "³He" }, h4: { z: 2, n: 2, m: MA, name: "⁴He" },
  };
  // the light that a reaction gives out: positrons, neutrinos, gamma rays
  var LIGHT = { pos: "e⁺", nu: "νₑ", gam: "γ" };
  var R = [
    { kind: "pp", ins: ["p", "p"], outs: ["d"], light: ["pos", "nu"] },
    { kind: "pp", ins: ["p", "p"], outs: ["d"], light: ["pos", "nu"] },
    { kind: "dp", ins: ["d", "p"], outs: ["h3"], light: ["gam"] },
    { kind: "dp", ins: ["d", "p"], outs: ["h3"], light: ["gam"] },
    { kind: "hh", ins: ["h3", "h3"], outs: ["h4", "p", "p"], light: [] },
  ];
  var ORDER = ["h4", "h3", "d", "p"];
  // the places of the nucleons in a nucleus, in px for a nucleon of radius 1, y down; protons first as KIND says
  var SPOTS = {
    p: [[0, 0]], d: [[-0.8, 0], [0.8, 0]], h3: [[-0.8, 0.5], [0.8, 0.5], [0, -0.85]],
    h4: [[-0.8, 0.8], [0.8, 0.8], [-0.8, -0.8], [0.8, -0.8]],
  };
  var KIND = { p: "p", d: "pn", h3: "ppn", h4: "pnnp" };

  // the state after k reactions: the nuclei present by kind, the light given out, the protons in and back
  function state(k) {
    var pot = { p: 6, d: 0, h3: 0, h4: 0 }, out = { pos: 0, nu: 0, gam: 0 }, taken = 0, back = 0;
    for (var i = 0; i < k; i++) {
      R[i].ins.forEach(function (n) { pot[n] -= 1; if (n === "p") taken += 1; });
      R[i].outs.forEach(function (n) { pot[n] += 1; if (n === "p") back += 1; });
      R[i].light.forEach(function (l) { out[l] += 1; });
    }
    return { pot: pot, out: out, taken: taken, back: back };
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // a nucleus at (x, y) with nucleons of radius r: protons in the accent colour, neutrons grey
  function nucleus(name, x, y, r) {
    var out = [];
    SPOTS[name].forEach(function (s, i) {
      var cx = x + s[0] * r, cy = y + s[1] * r;
      out.push(circ(KIND[name].charAt(i) === "p" ? "fill-a" : "fill-grid", cx, cy, r), circ("muted", cx, cy, r));
    });
    return out.join("");
  }
  function arrow(x1, x2, y) {
    return ln("line", x1, y, x2 - 5, y) + '<polygon class="fill-ink" points="' + f(x2) + "," + f(y) + " " +
      f(x2 - 7) + "," + f(y - 3.5) + " " + f(x2 - 7) + "," + f(y + 3.5) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.step, s = state(k), M = 0;
      ORDER.forEach(function (n) { M += s.pot[n] * NUC[n].m; });
      var dm = 6 * MP - M, used = s.taken - s.back;
      var Z = s.out.pos, A = 0;
      ORDER.forEach(function (n) { Z += s.pot[n] * NUC[n].z; A += s.pot[n] * (NUC[n].z + NUC[n].n); });
      return {
        M: M, M_en: M.toFixed(6), M_vi: M.toFixed(6).replace(".", ","),
        dm: dm, E: dm * UMEV, Eall: (dm + s.out.pos * ME) * UMEV, frac: used ? dm / (used * MP) : 0,
        used: used, taken: s.taken, back: s.back, pos: s.out.pos, nu: s.out.nu, gam: s.out.gam,
        np: s.pot.p, nd: s.pot.d, nh3: s.pot.h3, nh4: s.pot.h4, Z: Z, A: A, k: k,
        say: k === 0 ? "start" : R[k - 1].kind === "pp" ? "pp" : R[k - 1].kind === "dp" ? "dp" : "end",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k = v.step, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];

      // the five reactions, as the still: made, just made (shaded) or still to come (faint)
      out.push(tx("lab", 20, 22, vi ? "Năm phản ứng của chuỗi" : "The five reactions of the chain", "start"));
      out.push(tx("lab", 590, 22, k === 0 ? (vi ? "trước phản ứng đầu tiên" : "before the first reaction") :
        (vi ? "bước " + k + " trong 5" : "step " + k + " of 5"), "end"));
      R.forEach(function (r, i) {
        var y = 58 + 38 * i, row = [], x;
        if (i + 1 === k) out.push('<rect class="fill-soft" x="8" y="' + f(y - 18) + '" width="584" height="36" rx="3"/>');
        row.push(tx(i + 1 === k ? "lab a" : "lab", 24, y + 4, String(i + 1)));
        r.ins.forEach(function (n, j) {
          x = 62 + 54 * j;
          if (j) row.push(tx("lab", x - 27, y + 4, "+"));
          row.push(nucleus(n, x, y, 7));
        });
        row.push(arrow(136, 176, y));
        x = 204;
        r.outs.forEach(function (n, j) {
          if (j) row.push(tx("lab", x - 21, y + 4, "+"));
          row.push(nucleus(n, x, y, 7));
          x += 42;
        });
        r.light.forEach(function (l) {
          row.push(tx("lab", x - 21, y + 4, "+"), tx("lab", x, y + 4, LIGHT[l]));
          x += 42;
        });
        // the reaction in symbols
        var eq = r.ins.map(function (n) { return NUC[n].name; }).join(" + ") + " → " +
          r.outs.map(function (n) { return NUC[n].name; }).concat(r.light.map(function (l) { return LIGHT[l]; }))
            .join(" + ");
        row.push(tx("lab", 350, y + 4, eq, "start"));
        out.push(i + 1 > k ? '<g opacity="0.3">' + row.join("") + "</g>" : row.join(""));
      });
      out.push(ln("grid", 8, 238, 592, 238));

      // the nuclei present after the step, the ones just made ringed
      out.push(tx("lab", 20, 262, k === 0 ? (vi ? "Lúc đầu: sáu proton" : "At the start: six protons") :
        (vi ? "Các hạt nhân sau bước " + k : "The nuclei after step " + k), "start"));
      var made = {}, x = 40, y = 304;
      if (k > 0) R[k - 1].outs.forEach(function (n) { made[n] = (made[n] || 0) + 1; });
      ORDER.forEach(function (n) {
        var count = { p: m.np, d: m.nd, h3: m.nh3, h4: m.nh4 }[n];
        for (var j = 0; j < count; j++) {
          if (made[n]) { out.push(circ("soft", x, y, 21)); made[n] -= 1; }
          out.push(nucleus(n, x, y, 9));
          out.push(tx("lab", x, y + 38, NUC[n].name));
          x += 50;
        }
      });
      out.push(tx("lab", 20, 372, (vi ? "khối lượng các hạt nhân: " : "mass of the nuclei: ") + t.num(m.M, 6) + " u",
        "start"));
      out.push(tx("lab", 20, 390, (vi ? "lúc đầu: 6" : "at the start: 6") + it("m") + "ₚ = " + t.num(6 * MP, 6) + " u",
        "start"));

      // the running count
      var X = 350;
      out.push(tx("lab", X, 262, vi ? "Đã phát ra" : "Given out so far", "start"));
      out.push(tx("lab", X, 282, (vi ? "positron e⁺: " : "positrons e⁺: ") + m.pos, "start"),
        tx("lab", X + 98, 282, (vi ? "neutrino νₑ: " : "neutrinos νₑ: ") + m.nu, "start"),
        tx("lab", X + 200, 282, "γ: " + m.gam, "start"));
      out.push(tx("lab", X, 306, (vi ? "proton vào: " : "protons in: ") + m.taken +
        (vi ? ", trả lại: " : ", back: ") + m.back + (vi ? ", đã dùng: " : ", used: ") + m.used, "start"));
      out.push(tx("lab", X, 330, (vi ? "điện tích: " : "charge: ") + m.Z + it("e") +
        (vi ? ", số nucleon: " : ", nucleons: ") + m.A, "start"));
      out.push(tx("lab a", X, 354, (vi ? "khối lượng mất: Δ" : "mass lost: Δ") + it("m") + " = " + t.num(m.dm, 6) + " u",
        "start"));
      out.push(tx("lab a", X, 374, "Δ" + it("m") + " " + it("c") + "² = " + t.num(m.E, 2) + " MeV", "start"));
      var alpha = '<tspan style="font-size:9px" dy="3">α</tspan>';
      if (k === 5) out.push(tx("lab", X, 392, "= 4" + it("m") + "ₚ − " + it("m") + alpha, "start"));
      return out.join("");
    },
  };
})());
