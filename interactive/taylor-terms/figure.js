/* F3, chapter 2, fig:ser-sin-taylor. sin x (ink) and its Taylor polynomials P_n(x) of eq:ser-sin, for x from -2 pi
   to 2 pi, cut where they leave the band |y| <= 3, as in the still program figs/F3/f3-02-sin-taylor.py. The orders
   below the slider are grey, the order of the slider is in the accent colour. A label n = ... marks where each
   polynomial first leaves the band for x > 0. The polynomials come from the WebAssembly bundle of F3 (sims/web/F3),
   which runs the model of sims/F3/taylor: phbSim.taylor.sum and phbSim.taylor.poly sum the terms, and
   phbSim.taylor.reach gives the reach, the first x > 0 where |P_n - sin| = 0.01, found on a grid of 0.001 and then by
   bisection. At the order 7 it is the still picture. */
phbFigure("taylor-terms", (function () {
  var TAU = 2 * Math.PI, YL = 3, NS = 801;
  var W = 490, H = 236, GX0 = 36, GX1 = 444, YT = 28, YB = 196;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  var SIN = 0;
  function need(x, what) {
    if (x === null) throw new Error("the bundle F3 refuses " + what);
    return x;
  }
  function P(x, n) { return need(phbSim.taylor.sum(SIN, 0, n, x), "the order " + n + " at " + x); }
  function reach(n) { return need(phbSim.taylor.reach(SIN, 0, n, 0.01, 1e-3, TAU), "the reach of the order " + n); }
  function exit(n) {                       // the first x > 0 where |P_n| = 3, or null inside 2 pi
    var m = Math.ceil(TAU / 1e-3), ys = need(phbSim.taylor.poly(SIN, 0, n, 0, m * 1e-3, m + 1), "the order " + n);
    var i, lo, hi, mid, k;
    for (i = 1; i < m; i++) {
      if (Math.abs(ys[i]) > YL) {
        lo = (i - 1) * 1e-3; hi = i * 1e-3;
        for (k = 0; k < 50; k++) { mid = (lo + hi) / 2; if (Math.abs(P(mid, n)) > YL) hi = mid; else lo = mid; }
        return hi;
      }
    }
    return null;
  }
  function X(x) { return GX0 + (GX1 - GX0) * (x + TAU) / (2 * TAU); }
  function Y(y) { return YB - (YB - YT) * (y + YL) / (2 * YL); }
  function pieces(n) {                     // the polylines of P_n inside the band
    var out = [], cur = [], i, x, y, xp, yp, b, s;
    var ys = need(phbSim.taylor.poly(SIN, 0, n, -TAU, TAU, NS), "the order " + n);
    for (i = 0; i < NS; i++) {
      x = -TAU + 2 * TAU * i / (NS - 1); y = ys[i];
      if (Math.abs(y) <= YL) {
        if (!cur.length && i > 0) {
          b = yp > YL ? YL : -YL; s = (b - yp) / (y - yp); cur.push(f(X(xp + s * (x - xp))) + "," + f(Y(b)));
        }
        cur.push(f(X(x)) + "," + f(Y(y)));
      } else if (cur.length) {
        b = y > YL ? YL : -YL; s = (b - yp) / (y - yp); cur.push(f(X(xp + s * (x - xp))) + "," + f(Y(b)));
        out.push(cur); cur = [];
      }
      xp = x; yp = y;
    }
    if (cur.length > 1) out.push(cur);
    return out;
  }
  var cache = {};
  function curve(n) { if (!cache[n]) cache[n] = { p: pieces(n), e: exit(n) }; return cache[n]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { n: v.n, k: (v.n + 1) / 2, reach: reach(v.n), p2: P(2, v.n), say: v.n === 1 ? "one" : "more" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, n, c, pts = [], x;
      // the axes, the grid and the ticks
      out.push(ln("grid", GX0, Y(0), GX1, Y(0)), ln("grid", X(0), YB, X(0), YT));
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT));
      [[-TAU, "−2π"], [-Math.PI, "−π"], [0, "0"], [Math.PI, "π"], [TAU, "2π"]].forEach(function (p) {
        out.push(ln("tick", X(p[0]), YB, X(p[0]), YB + 4), tx("num", X(p[0]), YB + 15, p[1]));
      });
      [-3, -2, -1, 0, 1, 2, 3].forEach(function (y) {
        out.push(ln("tick", GX0 - 4, Y(y), GX0, Y(y)), tx("num", GX0 - 6, Y(y) + 3.5, y < 0 ? "−" + (-y) : String(y), "end"));
      });
      out.push(tx("lab it", GX1, YB + 30, "x", "end"), tx("lab it", GX0 - 6, YT - 10, "y", "end"));
      // the polynomials, the grey ones first
      for (n = 1; n <= v.n; n += 2) {
        c = curve(n);
        c.p.forEach(function (p) { out.push('<polyline class="' + (n === v.n ? "path" : "muted") + '" points="' + p.join(" ") + '"/>'); });
      }
      // sin x
      for (i = 0; i <= 400; i++) { x = -TAU + 2 * TAU * i / 400; pts.push(f(X(x)) + "," + f(Y(Math.sin(x)))); }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", X(-1.5 * Math.PI), Y(1) - 8, 'sin <tspan class="it">x</tspan>'));
      // where each leaves the band: above the top edge, or inside at the bottom edge
      for (n = 1; n <= v.n; n += 2) {
        c = curve(n);
        var cl = n === v.n ? "lab a" : "num", lb = '<tspan class="it">n</tspan> = ' + n;
        if (c.e === null) {
          out.push(tx(cl, GX1 + 5, Y(P(TAU, n)) + 4, lb, "start"));
        } else if (P(c.e + 1e-6, n) > 0) out.push(tx(cl, X(c.e), YT - 4, lb));
        else if (n === 11) out.push(tx(cl, GX1 + 5, Y(-YL + 0.25) + 3, lb, "start"));
        else out.push(tx(cl, X(c.e) + (n === 7 ? 4 : -4), Y(-YL + 0.25) + 3, lb, n === 7 ? "start" : "end"));
      }
      return out.join("");
    },
  };
})());
