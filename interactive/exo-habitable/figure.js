/* A1, chapter 13, fig:exo-hz, moving: the habitable zone of a star of the luminosity L that you set, on one
   logarithmic scale of distance, by eq:exo-hz: the edges are 0.99 au and 1.70 au for the Sun (kopparapu2013, as the
   text gives them), times sqrt(L / L_sun). You set log10(L / L_sun) from -4 to 2. Two rows of dots mark the
   distances of the planets of the Sun (data/A1/planet-orbits, the semi-major axes of figs/A1/_a1_13.py) and of the
   planets b to h of TRAPPIST-1 (agol2021, TR1 in figs/A1/_a1_13.py); the dots at distances inside the zone are
   drawn in the accent colour. At the start, L = L_sun, the zone holds the Earth and Mars; at log10 L = -3.26, the
   luminosity 0.000553 L_sun of TRAPPIST-1 to two decimals, it runs from 0.0232 au to 0.0399 au and holds e and f,
   as in the text. */
phbFigure("exo-habitable", (function () {
  var W = 640, H = 290;
  var X0 = 40, X1 = 610, LD0 = -2.2, LD1 = 1.6;            // the scale: 0.0063 au to 40 au
  var IN = 0.99, OUT = 1.70;                                 // the edges for the Sun, au
  var ROW = [84, 184];                                       // the heights of the two rows of dots
  var SUN = [["Me", "Mercury", "Sao Thủy", 0.38709927], ["V", "Venus", "Sao Kim", 0.72333566],
    ["E", "Earth", "Trái Đất", 1.00000261], ["Ma", "Mars", "Sao Hỏa", 1.52371034],
    ["J", "Jupiter", "Sao Mộc", 5.20288700], ["S", "Saturn", "Sao Thổ", 9.53667594],
    ["U", "Uranus", "Sao Thiên Vương", 19.18916464], ["N", "Neptune", "Sao Hải Vương", 30.06992276]];
  var TR1 = [["b", 0.01154], ["c", 0.01580], ["d", 0.02227], ["e", 0.02925], ["f", 0.03849], ["g", 0.04683],
    ["h", 0.06189]];

  function f2(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f2(x) + '" cy="' + f2(y) + '" r="' + f2(r) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" width="' + f2(w) + '" height="' + f2(h) + '"/>';
  }
  function X(d) { return X0 + (Math.log10(d) - LD0) / (LD1 - LD0) * (X1 - X0); }
  function sig3(x, vi) { var s = Number(x.toPrecision(3)).toString(); return vi ? s.replace(".", ",") : s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L = Math.pow(10, v.lL), inner = IN * Math.sqrt(L), outer = OUT * Math.sqrt(L), en = [], vi = [];
      SUN.forEach(function (p) { if (p[3] >= inner && p[3] <= outer) { en.push(p[1]); vi.push(p[2]); } });
      TR1.forEach(function (p) {
        if (p[1] >= inner && p[1] <= outer) { en.push("TRAPPIST-1 " + p[0]); vi.push("TRAPPIST-1 " + p[0]); }
      });
      return {
        L: L, inner: inner, outer: outer, count: en.length,
        L_en: sig3(L, false), L_vi: sig3(L, true), list_en: en.join(", "), list_vi: vi.join(", "),
        say: en.length ? "some" : "none",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect("bg", 0, 0, W, H)], e, k;
      // the zone, in each row
      var a = Math.max(X0, X(m.inner)), b = Math.min(X1, X(m.outer));
      ROW.forEach(function (y) { if (b > a) out.push(rect("fill-soft", a, y - 32, b - a, 44)); });
      // the rows
      out.push(tx("lab", X0, ROW[0] - 46, vi ? "các hành tinh của Mặt Trời" : "the planets of the Sun", "start"));
      out.push(tx("lab", X0, ROW[1] - 46, vi ? "các hành tinh của TRAPPIST-1" : "the planets of TRAPPIST-1", "start"));
      ROW.forEach(function (y) { out.push(ln("grid", X0, y, X1, y)); });
      SUN.forEach(function (p) {
        var x = X(p[3]), on = p[3] >= m.inner && p[3] <= m.outer;
        out.push(circ(on ? "dot-a" : "dot", x, ROW[0], 4), tx(on ? "lab a" : "lab", x, ROW[0] - 12, p[0]));
      });
      TR1.forEach(function (p) {
        var x = X(p[1]), on = p[1] >= m.inner && p[1] <= m.outer;
        out.push(circ(on ? "dot-a" : "dot", x, ROW[1], 3), tx(on ? "lab a" : "lab", x, ROW[1] - 11, p[0]));
      });
      // the scale of distance
      var y0 = 226;
      out.push(ln("axis", X0, y0, X1, y0));
      for (e = -3; e <= 1; e++) {
        for (k = 1; k <= 9; k++) {
          var d = k * Math.pow(10, e);
          if (Math.log10(d) < LD0 - 1e-9 || Math.log10(d) > LD1 + 1e-9) continue;
          out.push(ln("tick", X(d), y0, X(d), y0 + (k === 1 ? 6 : 3)));
          if (k === 1) out.push(tx("num", X(d), y0 + 18, vi ? String(d).replace(".", ",") : String(d)));
        }
      }
      out.push(tx("lab", (X0 + X1) / 2, y0 + 42, vi ? "khoảng cách tới ngôi sao (au)" : "distance from the star (au)"));
      return out.join("");
    },
  };
})());
