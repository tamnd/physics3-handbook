/* A1, chapter 5, fig:spc-hydrogen-levels. The levels of hydrogen in the Bohr model of the text, E_n = -13.6 eV/n^2
   (eq:spc-levels), to scale on the energy axis, as figs/A1/a1-05-hydrogen-levels.py with level and HC_EV_NM of
   figs/A1/_a1_05.py: the levels n = 1 to 6 in ink and n = infinity dashed at 0, and the jumps of the still, down to
   n = 1 (Lyman), 2 (Balmer, in the colour of each line) and 3 (Paschen). The reader picks the upper level n, 2 to
   12, and the lower level, 1 to 3. An upper level that is not above the lower one is taken as the next level up,
   and the words say so. The jump is drawn in the accent colour: in place of its arrow in the still when the still
   has it, else to the right of the arrows of its series, 0.12 apart. The still arrows stay, faded. The model gives
   the two levels, the energy of the photon E = E_upper - E_lower (eq:spc-photon-energy), its wavelength in vacuum
   hc/E with hc = 1239.84198 eV nm, and the wavelength that NIST measures (data/Q1/nist-h-lines): in vacuum for the
   Lyman lines, in air for the others. The line is placed on a log axis of wavelength from 80 to 2000 nm below the
   diagram, with the visible band, 400 to 700 nm, in the colours of spectrum_colour of _a1_05.py, the other NIST
   lines up to n = 12 as faint ticks, and the limit of each series, hc/(13.6 eV/n_lower^2), dashed. The words name
   the series and the band: ultraviolet below 400 nm, visible from 400 to 700 nm, infrared above, by the NIST
   wavelength. At the start values, 3 to 2, the jump is the red Balmer arrow of the still, H-alpha at 656 nm
   (ex:spc-h-alpha). */
phbFigure("spc-hydrogen", (function () {
  var W = 600, H = 420;
  var RY = 13.6, HC = 1239.84198;                          // eV, eV nm (_a1_05.RYDBERG_EV, HC_EV_NM)
  var NIST = {                                             // nm, by the lower and the upper level, n up to 12
    1: [121.56701, 102.5728, 97.2517, 94.9742, 93.7814, 93.0751, 92.6249, 92.3148, 92.0947, 91.9342, 91.8125],
    2: [656.279, 486.135, 434.0472, 410.1734, 397.0075, 388.9064, 383.5397, 379.7909, 377.0633, 375.0151],
    3: [1875.13, 1281.8072, 1093.817, 1004.98, 954.62, 922.97, 901.53, 886.289, 875.046],
  };
  var SER = { 1: "Lyman", 2: "Balmer", 3: "Paschen" };
  var JUMPS = { 1: [2, 5, 1.2], 2: [3, 6, 3.4], 3: [4, 6, 5.6] };   // the still: lowest and highest upper level, x
  var GX0 = 64, GK = 40, GY0 = 300, GE = 18.4;            // the diagram: x = GX0 + GK u, y of -14.5 eV, px per eV
  var LX0 = 40, LX1 = 580, LLO = Math.log10(80), LHI = Math.log10(2000), LY = 350, LH = 16;   // the axis of lambda

  function level(n) { return -RY / (n * n); }
  function GX(u) { return GX0 + GK * u; }
  function GY(e) { return GY0 - GE * (e + 14.5); }
  function LX(nm) { return LX0 + (LX1 - LX0) * (Math.log10(nm) - LLO) / (LHI - LLO); }
  function hex2(v) { var s = Math.round(255 * Math.min(1, Math.max(0, v))).toString(16).toUpperCase(); return s.length < 2 ? "0" + s : s; }
  // the colour of a wavelength (_a1_05.spectrum_colour)
  function wlColour(x) {
    if (x < 380 || x > 750) return "#9CA3AF";
    var r, g, b;
    if (x < 440) { r = (440 - x) / 60; g = 0; b = 1; }
    else if (x < 490) { r = 0; g = (x - 440) / 50; b = 1; }
    else if (x < 510) { r = 0; g = 1; b = (510 - x) / 20; }
    else if (x < 580) { r = (x - 510) / 70; g = 1; b = 0; }
    else if (x < 645) { r = 1; g = (645 - x) / 65; b = 0; }
    else { r = 1; g = 0; b = 0; }
    var k = x < 420 ? 0.3 + 0.7 * (x - 380) / 40 : x > 700 ? 0.3 + 0.7 * (750 - x) / 50 : 1;
    return "#" + hex2(r * k) + hex2(g * k) + hex2(b * k);
  }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // an arrow down from (x, y1) to (x, y2) in the colour col, with the width w
  function down(x, y1, y2, col, w, op) {
    var hd = 3 + w;
    return '<g opacity="' + op + '"><line x1="' + f(x) + '" y1="' + f(y1) + '" x2="' + f(x) + '" y2="' + f(y2 - hd) +
      '" stroke="' + col + '" stroke-width="' + w + '"/><polygon points="' + f(x) + "," + f(y2) + " " + f(x - hd / 2 - 0.5) +
      "," + f(y2 - hd - 1) + " " + f(x + hd / 2 + 0.5) + "," + f(y2 - hd - 1) + '" fill="' + col + '"/></g>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var nl = v.nl, n = Math.max(v.nu, nl + 1), El = level(nl), Eu = level(n), E = Eu - El, nist = NIST[nl][n - nl - 1];
      return {
        n: n, nl: nl, nu: v.nu, El: El, Eu: Eu, E: E, lam: HC / E, nist: nist, lim: HC / (RY / (nl * nl)), ser: SER[nl],
        med_en: nl === 1 ? "in vacuum" : "in air", med_vi: nl === 1 ? "trong chân không" : "trong không khí",
        say: v.nu <= nl ? "up" : nist < 400 ? "uv" : nist > 700 ? "ir" : "vis",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, k, n, nl = v.nl;

      // the energy axis and the levels
      out.push(ln("axis", GX0, GY(-14.5), GX0, GY(0.6) - 6));
      out.push('<polygon class="dot" points="' + GX0 + "," + f(GY(0.6) - 10) + " " + (GX0 - 3) + "," + f(GY(0.6) - 3) + " " +
        (GX0 + 3) + "," + f(GY(0.6) - 3) + '"/>');
      out.push(tx("lab", GX0 + 8, GY(0.6) - 4, it("E") + " (eV)", "start"));
      [[-13.6, 1], [-3.4, 2], [-1.51, 2], [0, 0]].forEach(function (e) {
        out.push(ln("tick", GX0 - 4, GY(e[0]), GX0, GY(e[0])), tx("num", GX0 - 7, GY(e[0]) + 3.5, t.num(e[0], e[1]), "end"));
      });
      for (n = 1; n <= 12; n++) {
        var lv = n <= 6 || n === m.n || n === nl;
        out.push(ln(lv ? "line" : "muted", GX(0.3), GY(level(n)), GX(7), GY(level(n)), lv ? ' style="stroke-width:1"' : ""));
      }
      out.push(ln("ref", GX(0.3), GY(0), GX(7), GY(0)));
      [1, 2, 3, 4].forEach(function (n) { out.push(tx("num", GX(7) + 4, GY(level(n)) + 3.5, it("n") + " = " + n, "start")); });
      out.push(tx("num", GX(7) + 4, GY(0) + 3.5, it("n") + " = ∞", "start"));

      // the arrows of the still, faded, and the names of the series
      var xs = {};
      [1, 2, 3].forEach(function (lo) {
        var j = JUMPS[lo];
        for (n = j[0]; n <= j[1]; n++) {
          var x = j[2] + 0.32 * (n - j[0]), col = lo === 2 ? wlColour(HC / (level(n) - level(lo))) : "#1a1a1a";
          out.push(down(GX(x), GY(level(n)), GY(level(lo)), col, 1, 0.3));
        }
        var sx = j[2] + 0.16 * (j[1] - j[0]);
        out.push(tx(lo === nl ? "lab a" : "lab", GX(sx), GY(level(lo)) + 15, (vi ? "dãy " : "") + SER[lo]));
        xs[lo] = j;
      });
      // the jump of the reader
      var jj = xs[nl], kk = m.n - jj[0], xu = jj[2] + (m.n <= jj[1] ? 0.32 * kk : 0.32 * (jj[1] - jj[0]) + 0.12 * (m.n - jj[1]));
      out.push(down(GX(xu), GY(m.Eu), GY(m.El), "#a1381b", 2.2, 1));

      // the numbers of the jump
      var px = 430, py = 52;
      out.push(tx("lab", px, py, it("n") + " = " + m.n + " → " + it("n") + " = " + nl, "start"));
      out.push(tx("lab a", px, py + 18, (vi ? "dãy " : "") + m.ser, "start"));
      out.push(tx("lab", px, py + 44, it("E") + " = " + t.num(m.E, 3) + " eV", "start"));
      out.push(tx("lab", px, py + 62, it("λ") + " = " + it("hc") + "/" + it("E") + " = " + t.num(m.lam, 1) + " nm", "start"));
      out.push(tx("lab", px, py + 88, vi ? "NIST, " + m.med_vi + ":" : "NIST, " + m.med_en + ":", "start"));
      out.push(tx("lab", px, py + 106, it("λ") + " = " + t.num(m.nist, 2) + " nm", "start"));
      var band = m.nist < 400 ? (vi ? "tử ngoại" : "ultraviolet") : m.nist > 700 ? (vi ? "hồng ngoại" : "infrared") :
        (vi ? "nhìn thấy" : "visible");
      out.push(tx("lab a", px, py + 132, band, "start"));
      if (m.say === "up") {
        out.push(tx("num", px, py + 156, vi ? "mức trên phải cao hơn mức dưới:" : "the upper level must lie above", "start"),
          tx("num", px, py + 169, vi ? "hình lấy n = " + m.n : "the lower one: n = " + m.n + " is taken", "start"));
      }

      // the axis of wavelength, log scale: grey outside 400 to 700 nm, the visible band in colour
      out.push('<rect x="' + LX0 + '" y="' + LY + '" width="' + (LX1 - LX0) + '" height="' + LH + '" fill="#E5E7EB" stroke="none"/>');
      for (k = 400; k < 700; k += 2) {
        out.push('<rect x="' + f(LX(k)) + '" y="' + LY + '" width="' + f(LX(k + 2.6) - LX(k)) + '" height="' + LH + '" fill="' +
          wlColour(k + 1) + '" stroke="none"/>');
      }
      out.push('<rect class="muted" x="' + LX0 + '" y="' + LY + '" width="' + (LX1 - LX0) + '" height="' + LH + '"/>');
      // the NIST lines up to n = 12, faint, and the limit of each series, dashed
      [1, 2, 3].forEach(function (lo) {
        NIST[lo].forEach(function (w) { out.push(ln("muted", LX(w), LY, LX(w), LY + LH)); });
        var lim = HC / (RY / (lo * lo));
        out.push(ln("ref", LX(lim), LY - 3, LX(lim), LY + LH + 3));
      });
      for (i = 0; i < 5; i++) {
        var tk = [100, 200, 500, 1000, 2000][i];
        out.push(ln("tick", LX(tk), LY + LH, LX(tk), LY + LH + 4), tx("num", LX(tk), LY + LH + 15, String(tk)));
      }
      [[1, 105], [2, 480], [3, 1250]].forEach(function (s) {
        out.push(tx(s[0] === nl ? "num a" : "num", LX(s[1]), LY + LH + 30, SER[s[0]]));
      });
      out.push(tx("lab", LX1, LY + LH + 46, it("λ") + (vi ? " (nm, thang logarit)" : " (nm, log scale)"), "end"));
      // the line of the reader
      var xl = LX(m.nist);
      out.push(ln("force", xl, LY - 6, xl, LY + LH + 2, ' style="stroke-width:2.4"'));
      out.push(tx("lab a", Math.min(Math.max(xl, LX0 + 30), LX1 - 30), LY - 10, t.num(m.nist, 2) + " nm"));
      return out.join("");
    },
  };
})());
