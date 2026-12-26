/* A1, chapter 3, fig:kep-third-law. The period against the semi-major axis, on logarithmic scales, as
   figs/A1/a1-03-third-law.py: the eight planets (filled; the mean elements of J2000 of the helper _a1_03, Standish
   and Williams, JPL), the dwarf planets Ceres, Pluto and Eris, comet 1P/Halley and Sedna (hollow; the osculating a
   and period of the JPL Small-Body Database, read on 22 December 2026), and the dashed line
   T/(1 yr) = (a/(1 au))^(3/2) of eq:kep-third-years, with the slope 3/2. The periods in days are turned into years
   of 365.25 days, as the still. The reader sets lg(a/1 au), from -0.6 (so that T stays on the scale) to 3, and a
   ring moves along the line, with accent marks at a and T on the two axes. The model gives a, the period
   T = a^(3/2) in years and T over the period of Jupiter, which places the gaps of Kirkwood (eq:kep-resonance).
   When the ring is on a body (within 0.0015 in lg a, so that a step of the slider always reaches it) the model also
   names the body and gives its a and its period from the data, the period by the law at that a, and T^2 and a^3.
   The small bodies get a note: the database computes their periods from a with the third law, so their points test
   the units, not the law. At the start value, lg(a/1 au) = 0, the ring sits on the Earth, and the picture is the
   still, with the ring and the two marks added. */
phbFigure("third-law", (function () {
  var S = 1.375;                                          // px of this drawing in a point of the still
  var W = 374.08 * S, H = 182.3 * S, YR = 365.25;
  // the frame of the still (pt): lg a from -1 to 3 across, lg T from -1 to 4.5 up
  function X(la) { return S * (22.745 + 75.35 * (la + 1)); }
  function Y(lt) { return S * (165.57 - 27.445 * (lt + 1)); }
  // name, vi name, a (au), period (days), planet
  var B = [
    ["Mercury", "Sao Thủy", 0.38710, 87.969, 1], ["Venus", "Sao Kim", 0.72334, 224.701, 1],
    ["Earth", "Trái Đất", 1.00000, 365.256, 1], ["Mars", "Sao Hỏa", 1.52371, 686.980, 1],
    ["Jupiter", "Sao Mộc", 5.20289, 4332.59, 1], ["Saturn", "Sao Thổ", 9.53668, 10759.22, 1],
    ["Uranus", "Sao Thiên Vương", 19.18916, 30685.4, 1], ["Neptune", "Sao Hải Vương", 30.06992, 60189.0, 1],
    ["Ceres", "Ceres", 2.765552595, 1679.853, 0], ["Pluto", "Pluto", 39.58862939, 90981.716, 0],
    ["Eris", "Eris", 67.93394688, 204516.66, 0], ["Halley", "Halley", 17.92863505, 27728.046, 0],
    ["Sedna", "Sedna", 543.7195289, 4630851.18, 0],
  ];
  var TJ = 4332.59 / YR;                                  // the period of Jupiter (yr)
  var amin = Infinity, amax = 0, tmin = Infinity, tmax = 0;
  B.forEach(function (b) {
    amin = Math.min(amin, b[2]); amax = Math.max(amax, b[2]);
    tmin = Math.min(tmin, b[3] / YR); tmax = Math.max(tmax, b[3] / YR);
  });

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function sw(w, dash) { return ' style="stroke-width:' + f(w * S) + (dash ? ";stroke-dasharray:" + dash : "") + '"'; }
  // four significant digits, without an exponent; a space between the thousands from 10 000 up
  function sig(x, vi) {
    var s = x >= 1000 ? String(Math.round(x)) : x.toPrecision(4);
    if (x >= 10000) s = s.replace(/\B(?=(\d{3})+$)/g, "\u00a0");
    return vi ? s.replace(".", ",") : s;
  }
  function arrow(x, y, ux, uy) {
    var l = 3.4 * S, w = 0.94 * S;
    return '<polygon class="fill-ink" points="' + f(x) + "," + f(y) + " " +
      f(x - l * ux * 0.76 - w * uy) + "," + f(y - l * uy * 0.76 + w * ux) + " " + f(x - 0.5 * l * ux) + "," +
      f(y - 0.5 * l * uy) + " " + f(x - l * ux * 0.76 + w * uy) + "," + f(y - l * uy * 0.76 - w * ux) + '"/>';
  }

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var a = Math.pow(10, v.lga), T = Math.pow(a, 1.5), m = { a: a, T: T, rJ: T / TJ, spanA: amax / amin,
        spanT: tmax / tmin, say: "line" }, k;
      for (k = 0; k < B.length; k++) {
        var b = B[k];
        if (Math.abs(v.lga - Math.log10(b[2])) < 0.0015) {
          var bT = b[3] / YR, bL = Math.pow(b[2], 1.5);
          m.name_en = b[0]; m.name_vi = b[1]; m.bA = b[2]; m.bT = bT; m.bL = bL; m.bT2 = bT * bT;
          m.bA3 = Math.pow(b[2], 3);
          m.bA_en = sig(b[2], false); m.bA_vi = sig(b[2], true); m.bT_en = sig(bT, false); m.bT_vi = sig(bT, true);
          m.bL_en = sig(bL, false); m.bL_vi = sig(bL, true);
          m.bT2_en = sig(bT * bT, false); m.bT2_vi = sig(bT * bT, true);
          m.bA3_en = sig(m.bA3, false); m.bA3_vi = sig(m.bA3, true);
          m.say = b[4] ? "planet" : "small";
          break;
        }
      }
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'], i;
      var XT = [t.num(0.1, 1), "1", "10", "100", "1000"], YT = [t.num(0.1, 1), "1", "10", "100", "1000", '10<tspan class="sup" dy="' +
        f(-3 * S) + '">4</tspan>'];
      // the grid, the axes with their arrows, the ticks and their numbers
      for (i = -1; i <= 3; i++) out.push(ln("grid", X(i), Y(-1), X(i), Y(4.5), sw(0.4)));
      for (i = -1; i <= 4; i++) out.push(ln("grid", X(-1), Y(i), X(3), Y(i), sw(0.4)));
      out.push(ln("axis", X(-1), Y(-1), S * 340.4, Y(-1), sw(0.5)), arrow(S * 341.84, Y(-1), 1, 0));
      out.push(ln("axis", X(-1), Y(-1), X(-1), S * 10.35, sw(0.5)), arrow(X(-1), S * 8.96, 0, -1));
      for (i = -1; i <= 3; i++) {
        out.push(ln("tick", X(i), Y(-1) - 1.5 * S, X(i), Y(-1) + 1.5 * S, sw(0.5)));
        out.push(tx("num", X(i), 174.7 * S, XT[i + 1]));
      }
      for (i = -1; i <= 4; i++) {
        out.push(ln("tick", X(-1) - 1.5 * S, Y(i), X(-1) + 1.5 * S, Y(i), sw(0.5)));
        out.push(tx("num", X(-1) - 3.7 * S, Y(i) + 2.4 * S, YT[i + 1], "end"));
      }
      out.push(tx("lab", 347.72 * S, 168.03 * S, '<tspan class="it">a</tspan> (au)', "start"));
      out.push(tx("lab", 28.42 * S, 10.0 * S, '<tspan class="it">T</tspan> (' + (vi ? "năm" : "yr") + ")", "start"));
      // the law: T/(1 yr) = (a/(1 au))^(3/2)
      out.push(ln("path", X(-1), Y(-1.5), X(3), Y(4.5), sw(0.6, f(2.39 * S) + " " + f(1.79 * S))));
      // the orbit of the reader: a ring on the line and marks on the two axes (lines across the plot
      // would cross the names)
      var x = X(v.lga), y = Y(1.5 * v.lga);
      out.push(ln("path", x, Y(-1) - 6 * S, x, Y(-1), sw(1.2)));
      out.push(ln("path", X(-1), y, X(-1) + 6 * S, y, sw(1.2)));
      // the bodies
      B.forEach(function (b) {
        var px = X(Math.log10(b[2])), py = Y(Math.log10(b[3] / YR)), name = vi ? b[1] : b[0];
        out.push(b[4] ? circ("dot", px, py, 1.79 * S) :
          circ("line", px, py, 1.79 * S, ' style="fill:var(--paper, #fff);stroke-width:' + f(0.6 * S) + '"'));
        // the planets above left, as the still, and the Earth and the small bodies below right
        if (b[4] && b[0] !== "Earth") {
          out.push(tx("lab", px - 3.2 * S, py - (/[gjpqy]/.test(name) ? 5.5 : 3.55) * S, name, "end"));
        } else {
          out.push(tx("lab", px + 3.45 * S, py + 9.5 * S, name, "start"));
        }
      });
      out.push(circ("path", x, y, 4.6 * S, sw(0.7)));
      return out.join("");
    },
  };
})());
