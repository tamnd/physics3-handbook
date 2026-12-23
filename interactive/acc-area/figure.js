/* S14, chapter 3, fig:acc-trapezoid (sec:acc-area). A cart with a constant acceleration a and the velocity v0 at
   t = 0. (a) The velocity-time graph v = v0 + a t, with the area between it and the time axis from 0 to the time t.
   While v keeps its sign, the area is cut as in the still figs/S14/s14-03-trapezoid.py: a grey rectangle v0 t under
   the height v0 and a light accent triangle (1/2) a t^2 between v0 and v. When a < 0 makes the speed fall, the
   triangle lies inside the rectangle and counts against it. When the graph crosses the time axis inside the interval,
   the area above the axis is light accent and counts as positive, and the area below is grey and counts as negative,
   as in figs/S14/s14-03-area-below.py. (b) The position-time graph x = v0 t + (1/2) a t^2, drawn up to the time t.
   In both panels a dashed line shows the rest of the motion up to 6 s. The ranges of the axes come from the whole
   6 s, so they do not move while the reader changes t. At the start values, 4 m/s, 2 m/s^2 and 6 s, the figure is
   the still: 24 m + 36 m = 60 m. */
phbFigure("acc-area", (function () {
  var W = 600, H = 286, TOL = 1e-9, TMAX = 6, TAX = 6.5, PW = 200, PT = 40, PB = 250, PA = [64, 364];
  var STEPS = [0.5, 1, 2, 4, 5, 10, 20, 25, 50, 100];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  function path(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function v0sym() { return it("v") + '<tspan class="sub" dy="3">0</tspan><tspan dy="-3">\u200b</tspan>'; }
  // a range of round numbers that holds lo and hi and 0, with its step
  function nice(lo, hi) {
    lo = Math.min(lo, 0); hi = Math.max(hi, 0);
    if (hi - lo < TOL) hi = 1;
    var span = Math.max(hi - lo, 2), st = STEPS[STEPS.length - 1];
    for (var i = 0; i < STEPS.length; i++) if (span / STEPS[i] <= 6) { st = STEPS[i]; break; }
    var top = hi > TOL ? st * Math.ceil(hi / st + 0.1) : 0, bot = lo < -TOL ? -st * Math.ceil(-lo / st + 0.1) : 0;
    return { lo: bot, hi: top, st: st };
  }
  // the digits of an area: as few as show it exactly, at most 2
  function nd(x) {
    if (Math.abs(x - Math.round(x)) < 1e-6) return 0;
    return Math.abs(x * 10 - Math.round(x * 10)) < 1e-6 ? 1 : 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var V0 = v.v0, A = v.a, T = v.t, vT = V0 + A * T, rect = V0 * T, tri = 0.5 * A * T * T, dx = rect + tri;
      var cross = 0, tz = 0, A1 = 0, A2 = 0, say;
      if (A !== 0 && V0 !== 0) {
        tz = -V0 / A;
        if (tz > TOL && tz < T - TOL) { cross = 1; A1 = 0.5 * V0 * tz; A2 = 0.5 * (T - tz) * vT; }
      }
      var dist = cross ? Math.abs(A1) + Math.abs(A2) : Math.abs(dx);
      if (T <= TOL) say = "zero";
      else if (V0 === 0 && A === 0) say = "rest";
      else if (A === 0) say = "steady";
      else if (V0 === 0) say = "fromrest";
      else if (cross) say = "back";
      else if (V0 * A > 0) say = "up";
      else say = "down";
      return { v: vT, rect: rect, tri: tri, dx: dx, dist: dist, cross: cross, tz: tz, A1: A1, A2: A2, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var V0 = v.v0, A = v.a, T = v.t, k;
      function vOf(s) { return V0 + A * s; }
      function xOf(s) { return V0 * s + 0.5 * A * s * s; }
      function area(x) { return t.num(x, nd(x)) + " m"; }
      function signed(x) { return (x > 0 ? "+" : "") + area(x); }
      // the ranges of the two graphs, over the whole 6 s
      var rv = nice(Math.min(V0, vOf(TMAX)), Math.max(V0, vOf(TMAX)));
      var xs = [0, xOf(TMAX)], tv = A !== 0 ? -V0 / A : -1;
      if (tv > 0 && tv < TMAX) xs.push(xOf(tv));
      var rx = nice(Math.min.apply(null, xs), Math.max.apply(null, xs));
      function frame(i, r, name, unit) {
        var X = function (s) { return PA[i] + s * PW / TAX; };
        var Y = function (q) { return PB - (q - r.lo) * (PB - PT) / (r.hi - r.lo); };
        var g = [];
        for (k = 0; k <= TMAX; k++) g.push(ln("grid", X(k), PT, X(k), PB));
        for (var q = r.lo; q <= r.hi + TOL; q += r.st) {
          g.push(ln("grid", PA[i], Y(q), PA[i] + PW, Y(q)));
          g.push(tx("num", PA[i] - 5, Y(q) + 3.5, t.num(q, r.st < 1 ? 1 : 0), "end"));
        }
        for (k = 0; k <= TMAX; k += 2) g.push(tx("num", X(k), PB + 14, t.num(k, 0), "middle"));
        g.push(ln("axis", PA[i], PT - 6, PA[i], PB), ln("axis", PA[i], Y(0), PA[i] + PW + 4, Y(0)));
        g.push(tx("lab", PA[i] + PW + 8, Y(0) + 4, it("t") + " (s)"));
        g.push(tx("lab", PA[i], PT - 12, it(name) + " (" + unit + ")", "middle"));
        g.push(tx("lab", PA[i] - 50, 18, i ? "(b)" : "(a)"));
        return { X: X, Y: Y, g: g };
      }
      // (a) the velocity-time graph and the area under it
      var a = frame(0, rv, "v", "m/s"), X = a.X, Y = a.Y;
      out.push(a.g.join(""));
      var xT = X(T), x0 = X(0), yv0 = Y(V0), yvT = Y(vOf(T)), y0 = Y(0);
      if (T > TOL && !m.cross) {
        if (V0 !== 0) out.push(poly("fill-grid", [[x0, y0], [xT, y0], [xT, yv0], [x0, yv0]]));
        if (A !== 0) out.push(poly("fill-soft", [[x0, yv0], [xT, yv0], [xT, yvT]]));
        if (V0 !== 0 && A !== 0) out.push(ln("line", x0, yv0, xT, yv0));
        if (V0 !== 0 && Math.abs(yv0 - y0) > 16 && xT - x0 > 36)
          out.push(tx("lab", X(T / 2), (yv0 + y0) / 2 + 4, area(m.rect), "middle"));
        if (A !== 0 && Math.abs(yvT - yv0) > 22 && xT - x0 > 44)
          out.push(tx("lab", X(T * 2 / 3), Y(V0 + (vOf(T) - V0) / 3) + 4, area(m.tri), "middle"));
      } else if (m.cross) {
        var xz = X(m.tz);
        out.push(poly(V0 > 0 ? "fill-soft" : "fill-grid", [[x0, y0], [x0, yv0], [xz, y0]]));
        out.push(poly(V0 > 0 ? "fill-grid" : "fill-soft", [[xz, y0], [xT, y0], [xT, yvT]]));
        if (Math.abs(yv0 - y0) > 34 && xz - x0 > 30)
          out.push(tx("lab", X(m.tz / 3), Y(V0 / 3) + 4, signed(m.A1), "middle"));
        if (Math.abs(yvT - y0) > 34 && xT - xz > 30)
          out.push(tx("lab", X(m.tz + 2 * (T - m.tz) / 3), Y(vOf(T) / 3) + 4, signed(m.A2), "middle"));
      }
      out.push(ln("axis", x0, y0, X(TMAX) + 4, y0));
      out.push(ln("alt", X(T), Y(vOf(T)), X(TMAX), Y(vOf(TMAX))));
      if (T > TOL) out.push(ln("path", x0, yv0, xT, yvT), ln("ref", xT, y0, xT, yvT));
      out.push(circ("dot-a", xT, yvT, 2.6));
      out.push(tx("lab", x0 + 5, yv0 + (A > 0 ? 14 : -6), v0sym()));
      out.push(tx("lab", xT + 6, yvT + (A > 0 ? (T < TMAX - TOL ? 13 : -2) : -6), it("v")));   // away from the dashed rest
      // (b) the position-time graph, drawn up to the time t
      var b = frame(1, rx, "x", "m");
      out.push(b.g.join(""));
      var ghost = [], pts = [];
      for (k = 0; k <= 120; k++) {
        var s = TMAX * k / 120;
        if (s >= T) ghost.push([b.X(s), b.Y(xOf(s))]);
        if (s <= T) pts.push([b.X(s), b.Y(xOf(s))]);
      }
      ghost.unshift([b.X(T), b.Y(xOf(T))]);
      pts.push([b.X(T), b.Y(xOf(T))]);
      out.push(path("alt", ghost));
      if (T > TOL) out.push(path("path", pts));
      out.push(ln("ref", b.X(0), b.Y(xOf(T)), b.X(T), b.Y(xOf(T))));
      out.push(circ("dot-a", b.X(T), b.Y(xOf(T)), 2.6));
      return out.join("");
    }
  };
})());
