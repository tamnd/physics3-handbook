/* M2, chapter 8, fig:stw-tube-modes. The air in a tube of length L in one of its modes. (1) Open at both ends: the
   displacement xi = cos(n pi x/L) cos(w t) and the change of the pressure p = sin(n pi x/L) cos(w t), n = 1, 2, 3,
   ... (eq:stw-open-tube). (2) Closed at x = 0 and open at x = L: xi = sin(n pi x/(2L)) cos(w t) and p = cos(n pi
   x/(2L)) cos(w t), n = 1, 3, 5, ... (eq:stw-closed-tube). The size of the pressure is |d(xi)/dx| up to a factor, so
   it is largest where the layers of air bunch together; the signs are those of the still picture,
   figs/M2/m2-08-tube-modes.py. As there, the displacement is in ink, the pressure in the accent, the nodes of the
   displacement are open circles and the dots are layers of air at x_j + 0.06 L xi(x_j); the grey dashed curves are
   the largest displacement. The reader picks the tube, the mode and the phase w t. The frequencies are those of the
   test tube of ex:stw-closed-tube, L = 0.30 m and v = 343 m/s. At the start values, the open tube, its first mode
   and w t = 0, the picture is the first tube of panel (a) of the still picture. */
phbFigure("stw-tube-modes", (function () {
  var W = 340, H = 196, X0 = 30, XS = 240, YC = 78, YS = 38, LT = 0.3, VS = 343;
  var XJ = [];
  for (var j = 0; j < 33; j++) XJ.push(0.02 + 0.96 * j / 32);

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return X0 + XS * x; }
  function Y(y) { return YC - YS * y; }
  function harmonic(v) { return v.kind === 1 ? v.m : 2 * v.m - 1; }
  function xi(kind, n, x) { return kind === 1 ? Math.cos(n * Math.PI * x) : Math.sin(n * Math.PI * x / 2); }
  function pr(kind, n, x) { return kind === 1 ? Math.sin(n * Math.PI * x) : Math.cos(n * Math.PI * x / 2); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = harmonic(v), lam = v.kind === 1 ? 2 * LT / n : 4 * LT / n;
      var f1 = v.kind === 1 ? VS / (2 * LT) : VS / (4 * LT);
      var say = (v.kind === 1 ? "open" : "closed") + (n === 1 ? "1" : "");
      return { n: n, lam: lam, f: n * f1, f1: f1, say: say };
    },
    draw: function (v, m, t) {
      var n = m.n, c = Math.cos(v.phase * Math.PI / 180), out = [], i, k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the walls of the tube, and the closed end
      var top = Y(1.25), bot = 160;
      out.push(ln("line", X(0), top, X(1), top), ln("line", X(0), bot, X(1), bot));
      if (v.kind === 2) out.push('<line class="line" style="stroke-width:3.5" x1="' + f(X(0)) + '" y1="' + f(top) +
        '" x2="' + f(X(0)) + '" y2="' + f(bot) + '"/>');
      out.push(ln("grid", X(0), YC, X(1), YC));
      // the largest displacement (grey), the pressure (accent) and the displacement now (ink)
      function curve(cls, fn) {
        var pts = [];
        for (i = 0; i <= 240; i++) { var x = i / 240; pts.push(f(X(x)) + "," + f(Y(fn(x)))); }
        return '<polyline class="' + cls + '" points="' + pts.join(" ") + '"/>';
      }
      out.push(curve("ref", function (x) { return xi(v.kind, n, x); }), curve("ref", function (x) { return -xi(v.kind, n, x); }));
      out.push(curve("path", function (x) { return c * pr(v.kind, n, x); }));
      out.push(curve("line", function (x) { return c * xi(v.kind, n, x); }));
      var zs = [];
      if (v.kind === 1) for (k = 0; k < n; k++) zs.push((k + 0.5) / n);
      else for (k = 0; 2 * k <= n; k++) zs.push(2 * k / n);
      zs.forEach(function (z) { out.push('<circle class="body" cx="' + f(X(z)) + '" cy="' + f(YC) + '" r="2.6"/>'); });
      // the layers of air
      [134, 142, 150].forEach(function (y) {
        XJ.forEach(function (x) {
          out.push('<circle class="dot" cx="' + f(X(x + 0.06 * c * xi(v.kind, n, x))) + '" cy="' + y + '" r="1.3"/>');
        });
      });
      out.push(tx("num", X(0), bot + 12, "0"), tx("num", X(1), bot + 12, '<tspan class="it">L</tspan>'));
      // the names at the right end, at least 14 px apart
      var names = [{ y: Y(c * xi(v.kind, n, 1)), s: '<tspan class="it">ξ</tspan>', cl: "lab" },
                   { y: Y(c * pr(v.kind, n, 1)), s: 'Δ<tspan class="it">p</tspan>', cl: "lab a" }];
      names.sort(function (a, b) { return a.y - b.y; });
      if (names[1].y - names[0].y < 14) {
        var mid = (names[0].y + names[1].y) / 2;
        names[0].y = mid - 7; names[1].y = mid + 7;
      }
      names.forEach(function (p) { out.push(tx(p.cl, X(1) + 8, p.y + 4, p.s, "start")); });
      out.push(tx("lab", X(0.5), 13, '<tspan class="it">ωt</tspan> = ' + Math.round(v.phase) + "°"));
      return out.join("");
    },
  };
})());
