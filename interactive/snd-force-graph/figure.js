/* S14, chapter 7, fig:snd-force-graph (sec:snd-changing). A cart of mass m on a level floor with no friction. The push
   grows in a straight line from 0 to F in the time r, stays at F for the time h, and falls in a straight line back to
   0 in the time f; then it stops. Three graphs share the time axis from 0 to 6 s: the force (accent), the
   acceleration a = F/m and the velocity v, which is the area under the acceleration graph from 0 to t. The area up to
   the cursor time t is shaded under the acceleration graph, and dots mark the three values at t. Dashed lines join
   the graphs at the times where the push changes its shape. The top of each axis is a round number a little above
   the largest value, so the shapes stay large for any push and mass. At the start values, 4.0 N, 2.0 s, 2.0 s, 0 s
   and 2.0 kg, the graphs are the still figs/S14/s14-07-force-graph.py. */
phbFigure("snd-force-graph", (function () {
  var W = 560, H = 380, TOL = 1e-9, TMAX = 6, XL = 70, XS = 75, ROWS = [30, 148, 266], RH = 76;
  var TOPS = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 70];
  var STEPS = [0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20];
  var CUR = ' style="stroke:var(--accent, #a1381b);stroke-width:1"';
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  var HALO = ' style="paint-order:stroke;stroke:#fff;stroke-width:3px;stroke-linejoin:round"';
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function path(c, p) { return '<polyline class="' + c + '" points="' + pts(p) + '"/>'; }
  function poly(c, p) { return '<polygon class="' + c + '" points="' + pts(p) + '"/>'; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(s) { return XL + s * XS; }
  // the top of an axis and its tick step, for the largest value hi
  function scale(hi) {
    var top = TOPS[TOPS.length - 1], st = STEPS[STEPS.length - 1], i;
    if (hi < TOL) hi = 0.8;
    for (i = 0; i < TOPS.length; i++) if (TOPS[i] >= 1.15 * hi - TOL) { top = TOPS[i]; break; }
    for (i = 0; i < STEPS.length; i++) if (STEPS[i] >= top / 3.5 - TOL) { st = STEPS[i]; break; }
    return { top: top, st: st, nd: st < 0.1 - TOL ? 2 : (st < 1 - TOL ? 1 : 0) };
  }
  // the push, the acceleration and the velocity at the time s
  function motion(v, s) {
    var F = v.F, r = v.rise, h = v.hold, d = v.fall, A = F / v.m;
    var v1 = A * r / 2, v2 = v1 + A * h, vend = v2 + A * d / 2, Fs, vs, ph;
    if (r + h + d < TOL) return { F: 0, v: 0, vend: 0, ph: "none" };
    if (s < r - TOL) { Fs = F * s / r; vs = A * s * s / (2 * r); ph = "growing"; }
    else if (s < r + h - TOL) { Fs = F; vs = v1 + A * (s - r); ph = "steady"; }
    else if (s < r + h + d - TOL) {
      var u = s - r - h;
      Fs = F * (1 - u / d); vs = v2 + A * u - A * u * u / (2 * d); ph = "dying";
    } else { Fs = 0; vs = vend; ph = "after"; }
    return { F: Fs, v: vs, vend: vend, ph: ph };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = motion(v, v.t);
      return { Ft: q.F, a: q.F / v.m, v: q.v, vend: q.vend, say: q.ph };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var F = v.F, r = v.rise, h = v.hold, d = v.fall, M = v.m, T = v.t, none = r + h + d < TOL, k;
      var sc = [scale(none ? 0 : F), scale(none ? 0 : F / M), scale(m.vend)];
      var names = [it("F") + " (N)", it("a") + " (m/s²)", it("v") + " (m/s)"];
      function Y(i, q) { return ROWS[i] + RH - q * RH / sc[i].top; }
      // the frames of the three graphs
      for (var i = 0; i < 3; i++) {
        var top = ROWS[i], bot = ROWS[i] + RH;
        for (k = 0; k <= TMAX; k++) out.push(ln("grid", X(k), top, X(k), bot));
        for (var q = 0; q <= sc[i].top + TOL; q += sc[i].st) {
          out.push(ln("grid", XL, Y(i, q), X(TMAX), Y(i, q)));
          out.push(tx("num", XL - 5, Y(i, q) + 3.5, t.num(q, sc[i].nd), "end"));
        }
        out.push(ln("axis", XL, top - 4, XL, bot), ln("axis", XL, bot, X(TMAX) + 6, bot));
      }
      for (k = 0; k <= TMAX; k++) out.push(tx("num", X(k), ROWS[2] + RH + 14, t.num(k, 0), "middle"));
      out.push(tx("lab", X(TMAX) + 10, ROWS[2] + RH + 4, it("t") + " (s)"));
      // dashed lines where the push changes its shape
      var marks = [r, r + h, r + h + d], last = -1;
      if (!none) for (k = 0; k < 3; k++) {
        if (marks[k] > TOL && marks[k] - last > TOL) out.push(ln("ref", X(marks[k]), ROWS[0], X(marks[k]), ROWS[2] + RH));
        last = marks[k];
      }
      // the area under the acceleration graph up to the time t
      var area = [[X(0), Y(1, 0)]];
      for (k = 0; k <= 240; k++) {
        var s = TMAX * k / 240;
        if (s > T + TOL) break;
        area.push([X(s), Y(1, motion(v, s).F / M)]);
      }
      area.push([X(T), Y(1, m.a)], [X(T), Y(1, 0)]);
      if (T > TOL && !none) out.push(poly("fill-soft", area));
      // the force and the acceleration: straight pieces, broken where the push drops at once
      var segs = [], cur;
      if (none) segs = [[[0, 0], [TMAX, 0]]];
      else {
        cur = r > TOL ? [[0, 0], [r, F]] : [[0, F]];
        cur.push([r + h, F]);
        if (d > TOL) cur.push([r + h + d, 0]);
        else { segs.push(cur); cur = [[r + h, 0]]; }
        if (r + h + d < TMAX - TOL) cur.push([TMAX, 0]);
        if (cur.length > 1) segs.push(cur);
      }
      segs.forEach(function (sg) {
        out.push(path("path", sg.map(function (p) { return [X(p[0]), Y(0, p[1])]; })));
        out.push(path("line", sg.map(function (p) { return [X(p[0]), Y(1, p[1] / M)]; })));
      });
      // the velocity, smooth
      var vp = [];
      for (k = 0; k <= 240; k++) vp.push([X(TMAX * k / 240), Y(2, motion(v, TMAX * k / 240).v)]);
      out.push(path("line", vp));
      // the cursor at the time t, with the three values
      out.push(ln("line", X(T), ROWS[0] - 2, X(T), ROWS[2] + RH, CUR));
      out.push(circ("dot-a", X(T), Y(0, m.Ft), 3), circ("dot", X(T), Y(1, m.a), 3), circ("dot", X(T), Y(2, m.v), 3));
      // the axis titles, left of the axis top and drawn last with a white halo, so the cursor never covers them
      for (i = 0; i < 3; i++) out.push(tx(i ? "lab" : "lab a", XL - 4, ROWS[i] - 12, names[i], "end", HALO));
      // the name of the shaded area, when it has room
      var xm = T / 2, am = motion(v, xm).F / M;
      if (!none && T * XS > 96 && am * RH / sc[1].top > 34)
        out.push(tx("lab", X(xm), ROWS[1] + RH - 9, (vi ? "diện tích = " : "area = ") + it("v"), "middle"));
      return out.join("");
    }
  };
})());
