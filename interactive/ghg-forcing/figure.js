/* B2, chapter 3, fig:ghg-forcing-log. The forcing of carbon dioxide against its amount C, as in
   figs/B2/b2-03-forcing-log.py: dF = 5.35 W/m^2 ln(C/C_0) with C_0 = 278 umol/mol (eq:ghg-forcing-log), on the axis
   on the left. The reader sets C and the climate feedback parameter lambda_c of Section 5; the curve of the
   equilibrium warming dT = dF/lambda_c (eq:ghg-equilibrium) is drawn against the axis on the right, in K, with the
   same numbers as the forcing. The dots mark C on both curves. At the start, 420 umol/mol and lambda_c = 1.16
   W/(m^2 K), the forcing is 2.21 W/m^2 and the warming 1.90 K. */
phbFigure("ghg-forcing", (function () {
  var C0 = 278, K = 5.35, CMIN = 180, CMAX = 1120, YMIN = -3, YMAX = 12;
  var W = 360, H = 230, X0 = 46, X1 = 312, YB = 195, YT = 30;
  var TXT = { en: ["forcing", "warming"], vi: ["cưỡng bức", "độ nóng lên"] };
  function PX(c) { return X0 + (X1 - X0) * (c - CMIN) / (CMAX - CMIN); }
  function PY(y) { return YB - (YB - YT) * (y - YMIN) / (YMAX - YMIN); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function path(c, pts) {
    var s = pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
    return '<polyline class="' + c + '" points="' + s + '"/>';
  }
  function dot(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>';
  }
  function force(c) { return K * Math.log(c / C0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var df = force(v.c);
      return { df: df, doublings: Math.log(v.c / C0) / Math.log(2), dt: df / v.lam, say: v.c < C0 ? "cool" : "warm" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pf = [], pw = [];
      var L = t.lang === "vi" ? "vi" : "en";
      for (k = YMIN; k <= YMAX; k += 3) {
        if (k === 0) out.push(ln("grid", X0, PY(0), X1, PY(0)));
        out.push(ln("tick", X0 - 3, PY(k), X0, PY(k)), tx("num", X0 - 6, PY(k) + 3.5, t.num(k, 0).replace("-", "\u2212"), "end"));
        out.push(ln("tick", X1, PY(k), X1 + 3, PY(k)), tx("num", X1 + 6, PY(k) + 3.5, t.num(k, 0).replace("-", "\u2212"), "start"));
      }
      for (k = 200; k <= 1000; k += 200) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      for (k = CMIN; k <= CMAX; k += 5) {
        pf.push([PX(k), PY(force(k))]);
        var w = force(k) / v.lam;
        if (w <= YMAX && w >= YMIN) pw.push([PX(k), PY(w)]);
      }
      out.push(ln("ref", PX(v.c), YB, PX(v.c), YT));
      out.push(path("line", pf), path("path", pw));
      var x = PX(v.c), yf = PY(m.df), yw = PY(m.dt);
      out.push(dot("dot", x, yf, 3), dot("dot-a", x, yw, 3.5));
      /* The names of the curves sit at their right ends, or at the top where the warming leaves the plot. */
      var wEnd = pw[pw.length - 1], wUp = wEnd[1] < PY(force(CMAX));
      out.push(tx("lab", PX(CMAX) - 4, PY(force(CMAX)) + (wUp ? 24 : -6), TXT[L][0], "end"));
      out.push(tx("lab", wEnd[0] - 4, wEnd[1] + (wUp ? -6 : 24), TXT[L][1], "end"));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8), ln("axis", X1, YB, X1, YT - 8));
      out.push(tx("lab", X0 + 4, YT - 12, 'Δ<tspan class="it">F</tspan> (W/m²)', "start"));
      out.push(tx("lab", X1 - 4, YT - 12, 'Δ<tspan class="it">T</tspan><tspan class="sub" dy="3">∞</tspan>' +
        '<tspan dy="-3"> (K)</tspan>', "end"));
      out.push(tx("lab", X1, YB + 28, '<tspan class="it">C</tspan> (µmol/mol)', "end"));
      return out.join("");
    },
  };
})());
