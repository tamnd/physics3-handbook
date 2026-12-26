/* R1, chapter 3, fig:tdl-survival. The fraction of muons left after a fall from the summit of Mount Washington,
   1907 m above sea level, against the height h, as figs/R1/r1-03-survival.py and eq:tdl-decay-moving. A muon at h
   has fallen 1907 - h metres in the time t = (1907 - h)/(beta c) of the ground. The solid curve is e^{-t/(gamma tau)}
   and the dashed curve e^{-t/tau}, with tau = 2.197 us. The dot with its bar is the measured fraction 0.722 +- 0.021
   of Frisch and Smith, which does not move. The reader sets gamma; the start value 9 is the still picture. */
phbFigure("tdl-muon-fall", (function () {
  var W = 470, H = 260, C = 299.792458, TAU = 2.197, HS = 1907, N0 = 563, M = 0.1056584;   // m/us, us, m, GeV
  var X0 = 62, X1 = 442, Y0 = 214, Y1 = 34, HMIN = -100, HMAX = 2000;
  function f(x) { return Number(x).toFixed(2); }
  function X(h) { return X0 + (h - HMIN) / (HMAX - HMIN) * (X1 - X0); }
  function Y(q) { return Y0 - q * (Y0 - Y1); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function left(h, b, g) { return Math.exp(-(HS - h) / (b * C) / (g * TAU)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = v.gamma, b = Math.sqrt(1 - 1 / (g * g)), t = HS / (b * C);
      var sd = Math.exp(-t / (g * TAU)), sn = Math.exp(-t / TAU);
      return { beta: b, t: t, sdil: sd, sno: sn, nsea: N0 * sd, energy: g * M,
               say: Math.abs(g - 9) < 0.25 ? "fs" : "fall" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = t.num, g = v.gamma, b = m.beta, out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 500, 1000, 1500, 2000].forEach(function (h) {
        out.push(ln("grid", X(h), Y0, X(h), Y1), ln("tick", X(h), Y0, X(h), Y0 + 4));
        out.push(tx("num", X(h), Y0 + 16, n(h, 0)));
      });
      [0, 0.25, 0.5, 0.75, 1].forEach(function (q) {
        out.push(ln("grid", X0, Y(q), X1, Y(q)), ln("tick", X0 - 4, Y(q), X0, Y(q)));
        out.push(tx("num", X0 - 7, Y(q) + 3.5, n(q, 2), "end"));
      });
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 12));
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 36, it("h") + " (m)"));
      out.push(tx("lab", X0 + 6, Y1 - 14, it("N") + "/" + it("N") + sub("0"), "start"));
      var pd = [], pn = [];
      for (var k = 0; k <= 120; k++) {
        var h = HS * k / 120;
        pd.push([X(h), Y(left(h, b, g))]);
        pn.push([X(h), Y(left(h, b, 1))]);
      }
      out.push(poly("alt", pn), poly("path", pd));
      out.push(circ("dot", X(HS), Y(1), 3));
      out.push(tx("lab", X(HS) - 4, Y(1) - 8, vi ? "đỉnh núi" : "summit", "end"));
      // the measurement of Frisch and Smith, with its error bar
      out.push(ln("line", X(0), Y(0.743), X(0), Y(0.701)), circ("dot", X(0), Y(0.722), 3.2));
      out.push(tx("lab", X(0) + 8, Y(0.722) + 16, vi ? "đo được" : "measured", "start"));
      // the key
      var kx = X(1250), ky = Y(0.2);
      out.push(ln("path", kx, ky, kx + 22, ky),
        tx("lab a", kx + 28, ky + 4, vi ? "có giãn thời gian" : "with dilation", "start"));
      out.push(ln("alt", kx, ky + 18, kx + 22, ky + 18),
        tx("lab", kx + 28, ky + 22, vi ? "không giãn thời gian" : "without dilation", "start"));
      out.push(tx("lab", X(0) + 40, Y(1) - 6, it("γ") + " = " + n(g, 1), "start"));
      return out.join("");
    },
  };
})());
