/* M2, chapter 10, fig:dsp-kelvin-wake. The Kelvin wake behind a boat at the speed U on deep water, at one scale in
   metres (x along the track, the boat at x = 0, moving to the right). The crest number n is, by stationary phase
   (_m2_10c.kelvin_crest), x = -C cos(psi)(1 + sin^2 psi), y = C cos^2(psi) sin(psi), C = n lambda, psi from -pi/2 to
   pi/2, with lambda = 2 pi U^2/g. The wave of the angle psi at that point was made at the distance 2 C cos(psi) behind
   the boat, and its energy moved half way, so the crest across the track at n lambda appears once the boat has moved
   2 n lambda = U t. The figure draws the crests n with 2 n lambda <= U t that fit in the picture (their cusps, at
   x = -1.0887 n lambda, inside 212 m), the edges of the wedge at arcsin(1/3) = 19.47 deg (dashed), the track
   (dotted), a ring at the start point x = -U t, a hull that grows as sqrt(lambda) and a bracket of one lambda. The
   grey crests are the two panels of the still picture, figs/M2/m2-10-kelvin-wake.py (U = 5 and 10 m/s at
   t = 40 s); at the start values the red crests replace the first. The names sit above the upper edge, outside the
   wedge where no crest is, at the outer cusp of each pattern or nearer the boat if that place is taken. */
phbFigure("dsp-wake", (function () {
  var W = 340, H = 236, X0 = 8, S = 1.45, XL = -212, XR = 12, YC = 118, G = 9.81;
  var TH = Math.asin(1 / 3), TN = Math.tan(TH), CUSP = Math.sqrt(2 / 3) * 4 / 3, M = 121;
  var HULL = [[-0.6, -0.25], [0.4, -0.25], [0.8, 0], [0.4, 0.25], [-0.6, 0.25]];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return X0 + S * (x - XL); }
  function Y(y) { return YC - S * y; }
  function lam(U) { return 2 * Math.PI * U * U / G; }
  function count(U, tt) {
    var l = lam(U), formed = Math.floor(U * tt / (2 * l) + 1e-9), fit = Math.floor(-XL / (CUSP * l));
    return [Math.min(formed, fit), formed > fit];
  }
  function crests(c, U, n) {
    var l = lam(U), s = "";
    for (var j = 1; j <= n; j++) {
      var pts = [], C = j * l;
      for (var i = 0; i < M; i++) {
        var p = -Math.PI / 2 + Math.PI * i / (M - 1), cs = Math.cos(p), sn = Math.sin(p);
        pts.push(f(X(-C * cs * (1 + sn * sn))) + "," + f(Y(C * cs * cs * sn)));
      }
      s += '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
    }
    return s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = count(v.U, v.t), half = TH * 180 / Math.PI;
      return { lam: lam(v.U), half: half, full: 2 * half, n: c[0], L: v.U * v.t, x5: (v.U / 5) * (v.U / 5),
        say: c[0] === 0 ? "none" : c[1] ? "full" : "wake" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], boxes = [], l = m.lam;
      // the track, the edges of the wedge and the arc of the half-angle
      out.push(ln("muted", X(XL), YC, X(0), YC, ' stroke-dasharray="1.2 2.4"'));
      [1, -1].forEach(function (s) { out.push(ln("alt", X(0), YC, X(XL), Y(-s * TN * XL))); });
      var R = 46;
      out.push('<path class="muted" d="M' + f(X(0) - R) + "," + f(YC) + " A" + R + "," + R + " 0 0 1 " +
        f(X(0) - R * Math.cos(TH)) + "," + f(YC - R * Math.sin(TH)) + '"/>');
      // the grey crests of the still, without the pattern that the red one replaces
      var refs = [5, 10].filter(function (U) { return !(v.U === U && v.t === 40); });
      refs.forEach(function (U) { out.push(crests("muted", U, count(U, 40)[0])); });
      out.push(crests("path", v.U, m.n));
      if (m.L > 0 && -m.L >= XL) out.push('<circle class="body" cx="' + f(X(-m.L)) + '" cy="' + f(YC) + '" r="3"/>');
      var hs = 4 * Math.sqrt(l / 16), hull = HULL.map(function (p) { return f(X(p[0] * hs)) + "," + f(Y(p[1] * hs)); });
      out.push('<polygon class="body" points="' + hull.join(" ") + '"/>');
      // the bracket of one wavelength under the lower edge
      if (m.n >= 2) {
        var yb = Y(-(TN * 2 * l + 0.25 * l));
        [-l, -2 * l].forEach(function (x) { out.push(ln("muted", X(x), YC, X(x), yb, ' stroke-dasharray="1.2 2.4"')); });
        var a = X(-2 * l), b = X(-l);
        out.push(ln("vel", a + 3, yb, b - 3, yb), '<path class="vel head" d="M' + f(a) + "," + f(yb) + " L" + f(a + 5) +
          "," + f(yb - 3) + " L" + f(a + 5) + "," + f(yb + 3) + ' Z"/>', '<path class="vel head" d="M' + f(b) + "," +
          f(yb) + " L" + f(b - 5) + "," + f(yb - 3) + " L" + f(b - 5) + "," + f(yb + 3) + ' Z"/>');
        out.push(tx("lab a", (a + b) / 2, yb + 13, '<tspan class="it">λ</tspan> = ' + t.num(l, 1) + " m"));
      }
      // the names above the upper edge: each box hugs the edge at its left end, from x0 toward the boat
      function above(c, s, w, x0) {
        for (var x = x0; x <= X(0) - 20; x += 6) {
          var bx = Math.max(X(XL) + 1, x - w / 2), base = YC - TN * (X(0) - bx) - 5, b = [bx, base - 9, bx + w, base + 2];
          if (b[1] < 2 || b[2] > W - 2) continue;
          var ok = boxes.every(function (o) { return b[2] < o[0] - 4 || b[0] > o[2] + 4 || b[3] < o[1] - 2 || b[1] > o[3] + 2; });
          if (ok) { boxes.push(b); out.push(tx(c, bx, base, s, "start")); return; }
        }
      }
      above("lab", "19.47°".replace(".", t.lang === "vi" ? "," : "."), 36, X(0) - R - 34);
      if (m.n > 0) above("lab a", '<tspan class="it">U</tspan> = ' + t.num(v.U, 1) + " m/s", 62, X(-CUSP * m.n * l));
      refs.forEach(function (U) { above("lab", t.num(U, 0) + " m/s", 36, X(-CUSP * count(U, 40)[0] * lam(U))); });
      return out.join("");
    },
  };
})());
