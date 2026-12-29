/* S15, chapter 12, fig:amo-kepler (04-amo-earth.md, eq:amo-kepler, Kepler's second law), the moving version of the
   still figs/S15/s15-12-kepler.py. A planet goes counterclockwise round the Sun on an ellipse with the eccentricity
   e that the reader sets (0 to 0.80; the still has 0.5, the Earth 0.0167), with the Sun at a focus and the nearest
   point on the right. The time t is a fraction of the period T (0 to 1); the play button runs it at a twelfth of the
   period each second, round and round.
   The method: the place of the planet at the time t comes from Kepler's equation, E - e sin E = 2 pi t/T (Newton's
   method, as kepler_pos() of _s15_12b.py), in units of half the long axis of the ellipse; its velocity is the change
   of that place with the time. The areas are not drawn by eye: each one is the sum of 240 thin triangles from the
   Sun to places of the planet at equal steps of time across a twelfth of the period. Three such areas are shown, as
   shares of the area of the ellipse: the twelfth with the planet at its middle (in colour), and, as in the still, the
   twelfth round the nearest point and the twelfth round the furthest point (grey). All three are 8.33 %.
   The distance r and the speed v of the planet are given in units of the distance r1 and the speed v1 at the nearest
   point; r2 and v2 are those at the furthest point, with v1 r1 = v2 r2 (eq:amo-kepler). The product v r_perp, with
   r_perp the lever arm of the velocity about the Sun, is v1 r1 at every place (L = m v r_perp stays the same).
   The drawing (125 px for half the long axis): the ellipse, the Sun, the dots that split the period into twelfths,
   the three areas, the arrows v1 and v2 of the still at the nearest and furthest points, the planet with its arrow
   of velocity (55 px for v1, so its length follows the speed), the line r from the Sun, and r1 and r2 under the
   ellipse. On the right: e, t, r and v, r2 and v1/v2, v2 r2, the three areas, and the play button. At the start
   (e = 0.5, t = 0) the planet sits at the nearest point and the drawing shows the still: r2 = 3.00 r1, v1 = 3.00 v2. */
phbFigure("amo-kepler", (function () {
  var TOL = 1e-9, PI = Math.PI, N = 12, NS = 240, RATE = 1 / 12;
  var SW = 560, SH = 330, S = 125, CX = 152, CY = 150, VP = 55, PX = 334;
  var WORDS = {
    sun: ["Sun", "M\u1eb7t Tr\u1eddi"],
    area: ["area swept in a twelfth of the period:", "di\u1ec7n t\u00edch qu\u00e9t trong 1/12 chu k\u00ec:"],
    now: ["round the planet", "quanh h\u00e0nh tinh"],
    near: ["round the nearest point", "quanh \u0111i\u1ec3m g\u1ea7n nh\u1ea5t"],
    far: ["round the furthest point", "quanh \u0111i\u1ec3m xa nh\u1ea5t"],
    of: [" of the ellipse", " di\u1ec7n t\u00edch elip"],
    play: ["\u25b6 play", "\u25b6 ch\u1ea1y"],
    pause: ["\u275a\u275a pause", "\u275a\u275a t\u1ea1m d\u1eebng"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  // Kepler's equation E - e sin E = M by Newton's method, from Danby's start
  function anomaly(e, M) {
    var E = M + 0.85 * e * (Math.sin(M) >= 0 ? 1 : -1);
    for (var k = 0; k < 30; k++) E -= (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E));
    return E;
  }
  // the place (x, y) of the planet at the time tau (in periods), the Sun at the origin, and its velocity (vx, vy),
  // in units of half the long axis and of that length per radian of 2 pi tau
  function state(e, tau) {
    var E = anomaly(e, 2 * PI * tau), b = Math.sqrt(1 - e * e), c = Math.cos(E), s = Math.sin(E), d = 1 - e * c;
    return { x: c - e, y: b * s, vx: -s / d, vy: b * c / d };
  }
  // the area swept from tau0 to tau1: the sum of NS thin triangles from the Sun to places at equal steps of time
  function swept(e, tau0, tau1) {
    var A = 0, p = state(e, tau0), q, i;
    for (i = 1; i <= NS; i++) {
      q = state(e, tau0 + (tau1 - tau0) * i / NS);
      A += 0.5 * (p.x * q.y - q.x * p.y);
      p = q;
    }
    return A;
  }
  function share(e, tc) { return 100 * swept(e, tc - 0.5 / N, tc + 0.5 / N) / (PI * Math.sqrt(1 - e * e)); }

  // the play button (in a browser only): it runs the time slider t at a twelfth of the period each second, by an
  // input event on that slider once a frame, round and round. The reset button of the figure stops the play.
  var live = { on: false, t: 0, shown: -1, prev: 0, input: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function frame(now) {
      if (!live.on || !live.input) return;
      var dt = live.prev ? Math.min(0.1, (now - live.prev) / 1000) : 0;
      live.prev = now;
      var cur = Number(live.input.value);
      if (Math.abs(cur - live.shown) > 0.003) live.t = cur;
      live.t += RATE * dt;
      if (live.t >= 1) live.t -= 1;
      live.input.value = live.t.toFixed(3);
      live.shown = Number(live.input.value);
      fire();
      window.requestAnimationFrame(frame);
    }
    document.addEventListener("pointerdown", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".amo-play") : null;
      var svg = b ? b.closest("svg.fig-amo-kepler") : null;
      var fig = svg ? svg.closest("figure") : null;
      var input = fig ? fig.querySelector('.fig-controls input[data-key="t"]') : null;
      if (!input) return;
      e.preventDefault();
      live.input = input;
      live.on = !live.on;
      if (live.on) {
        if (Number(input.value) >= 1 - 0.003) input.value = "0";
        live.t = Number(input.value); live.shown = live.t; live.prev = 0;
        window.requestAnimationFrame(frame);
      }
      fire();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="amo-kepler"]') : null;
      if (!fig || !live.on) return;
      live.on = false;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var e = v.e, tau = v.t, p = state(e, tau), b = Math.sqrt(1 - e * e);
      var r = Math.hypot(p.x, p.y), sp0 = Math.hypot(p.vx, p.vy);
      var r1 = 1 - e, r2 = 1 + e, v1 = b / (1 - e), v2 = b / (1 + e);
      var m = { e: e, t: tau, rr: r / r1, vv: sp0 / v1, q: r2 / r1, p: v1 / v2, P2: (v2 * r2) / (v1 * r1),
        h: Math.abs(p.x * p.vy - p.y * p.vx) / (v1 * r1), A: share(e, tau), A1: share(e, 0), A2: share(e, 0.5),
        x: p.x, y: p.y, vx: p.vx, vy: p.vy, b: b };
      m.say = e < 0.005 ? "circle" : (r < 1 - TOL ? "near" : "far");
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', k;
      var e = m.e, b = m.b, FX = CX + S * e, v1 = b / (1 - e);
      function P(x, y) { return [FX + S * x, CY - S * y]; }
      function sector(tc, cls, extra) {
        var q = [P(0, 0)];
        for (var i = 0; i <= 60; i++) { var s = state(e, tc - 0.5 / N + i / (60 * N)); q.push(P(s.x, s.y)); }
        return pg(cls, q, extra);
      }
      // an arrow from (x1, y1) to (x2, y2), with a head that shrinks for a short arrow
      function arrow(lc, hc, x1, y1, x2, y2, extra) {
        var L = Math.hypot(x2 - x1, y2 - y1);
        if (L < 0.5) return "";
        var ux = (x2 - x1) / L, uy = (y2 - y1) / L, hl = Math.min(7, Math.max(4.5, 0.6 * L), 0.85 * L), hw = hl * 0.5;
        return ln(lc, x1, y1, x2 - ux * hl, y2 - uy * hl, extra) +
          pg(hc, [[x2, y2], [x2 - ux * hl - uy * hw, y2 - uy * hl + ux * hw], [x2 - ux * hl + uy * hw, y2 - uy * hl - ux * hw]]);
      }
      // the twelfths round the nearest and the furthest point, as in the still, and the twelfth round the planet
      out.push(sector(0, "fill-grid", ' style="stroke:var(--ink-3, #888);stroke-width:0.6"'));
      out.push(sector(0.5, "fill-grid", ' style="stroke:var(--ink-3, #888);stroke-width:0.6"'));
      out.push(sector(m.t, "soft", ' style="fill:var(--accent, #a1381b);fill-opacity:0.35;stroke:var(--accent, #a1381b);stroke-width:0.8"'));
      // the ellipse and the dots between the twelfths of the period
      out.push('<ellipse class="path" cx="' + CX + '" cy="' + CY + '" rx="' + S + '" ry="' + f(S * b) +
        '" style="fill:none;stroke-width:1.4"/>');
      for (k = 0; k < N; k++) {
        var d = state(e, (k + 0.5) / N), pd = P(d.x, d.y);
        out.push(circ("dot", pd[0], pd[1], 1.6));
      }
      // the sense of the motion, on the top of the ellipse
      var g0 = P(-e + Math.cos(1.45), b * Math.sin(1.45)), g1 = P(-e + Math.cos(1.6), b * Math.sin(1.6));
      out.push(arrow("line", "fill-ink head", g0[0], g0[1], g1[0], g1[1], ' style="stroke-width:1.2"'));
      // the arrows v1 and v2 of the still, at the nearest and the furthest point
      var n1 = P(1 - e, 0), n2 = P(-1 - e, 0), l2 = VP * (1 - e) / (1 + e);
      out.push(circ("dot", n1[0], n1[1], 2), circ("dot", n2[0], n2[1], 2));
      out.push(arrow("line", "fill-ink head", n1[0], n1[1], n1[0], n1[1] - VP, ' style="stroke-width:1.3"'));
      out.push(arrow("line", "fill-ink head", n2[0], n2[1], n2[0], n2[1] + l2, ' style="stroke-width:1.3"'));
      out.push(tx("lab", n1[0] + 6, n1[1] - VP + 8, sym("lab", "v", "1"), "start"));
      out.push(tx("lab", n2[0] - 6, n2[1] + Math.max(l2, 10) - 1, sym("lab", "v", "2"), "end"));
      // r1 and r2 under the ellipse
      var yd = CY + S * b + 14, sx = FX;
      out.push(ln("line", sx, CY + 4, sx, yd + 4, ' style="stroke-dasharray:2 2;stroke-width:0.6"'));
      out.push(ln("line", n1[0], CY + 4, n1[0], yd + 4, ' style="stroke-dasharray:2 2;stroke-width:0.6"'));
      out.push(ln("line", n2[0], CY + 4, n2[0], yd + 4, ' style="stroke-dasharray:2 2;stroke-width:0.6"'));
      out.push(arrow("tick", "fill-ink head", (sx + n1[0]) / 2, yd, n1[0], yd), arrow("tick", "fill-ink head", (sx + n1[0]) / 2, yd, sx, yd));
      out.push(arrow("tick", "fill-ink head", (sx + n2[0]) / 2, yd, n2[0], yd), arrow("tick", "fill-ink head", (sx + n2[0]) / 2, yd, sx, yd));
      out.push(tx("lab", (sx + n1[0]) / 2, yd + 14, sym("lab", "r", "1")), tx("lab", (sx + n2[0]) / 2, yd + 14, sym("lab", "r", "2")));
      // the line r from the Sun to the planet, the Sun, and the planet with its velocity
      var pp = P(m.x, m.y);
      out.push(ln("line", FX, CY, pp[0], pp[1], ' style="stroke-width:1"'));
      out.push(circ("body", FX, CY, 6, ' style="fill:var(--accent, #a1381b);stroke-width:1"'));
      // the name of the Sun on the side of the long axis away from the planet
      out.push(tx("lab", FX - 9, m.y > 0.02 ? CY + 19 : CY - 10, WORDS.sun[vi], "end"));
      var rl = Math.hypot(pp[0] - FX, pp[1] - CY);
      if (rl > 30) {
        var nx = -(pp[1] - CY) / rl, ny = (pp[0] - FX) / rl;
        if (ny > 0) { nx = -nx; ny = -ny; }
        out.push(tx("lab", (FX + pp[0]) / 2 + 9 * nx, (CY + pp[1]) / 2 + 9 * ny + 4, it("lab", "r")));
      }
      var sv = Math.hypot(m.vx, m.vy), lv = VP * sv / v1, ux = m.vx / sv, uy = -m.vy / sv;
      var ex = pp[0] + (5 + lv) * ux, ey = pp[1] + (5 + lv) * uy;
      var apsis = Math.min(m.t, 1 - m.t, Math.abs(m.t - 0.5)) < 0.03;
      if (!apsis) out.push(arrow("vel", "vel head", pp[0] + 5 * ux, pp[1] + 5 * uy, ex, ey, ' style="stroke-width:2"'));
      out.push(circ("planet", pp[0], pp[1], 5));
      if (!apsis && lv > 6) out.push(tx("lab vel", ex + 7 * m.vx / sv + 8 * (pp[0] - FX) / rl, ey - 7 * m.vy / sv + 8 * (pp[1] - CY) / rl + 4, it("lab", "v")));
      // the numbers on the right
      var y = 30, dy = 19;
      out.push(tx(A, PX, y, it(A, "e") + sp(A, " = " + t.num(e, 2) + ",  ") + it(A, "t") + sp(A, " = " + t.num(m.t, 3) + " ") +
        it(A, "T"), "start", big));
      out.push(tx(A, PX, y + dy, it(A, "r") + sp(A, " = " + t.num(m.rr, 2) + " ") + sym(A, "r", "1") + sp(A, ",  ") +
        it(A, "v") + sp(A, " = " + t.num(m.vv, 2) + " ") + sym(A, "v", "1"), "start", big));
      out.push(tx(A, PX, y + 2 * dy, sym(A, "r", "2") + sp(A, " = " + t.num(m.q, 2) + " ") + sym(A, "r", "1") + sp(A, ",  ") +
        sym(A, "v", "1") + sp(A, " = " + t.num(m.p, 2) + " ") + sym(A, "v", "2"), "start", big));
      out.push(tx(A, PX, y + 3 * dy, sym(A, "v", "2") + sym(A, "r", "2") + sp(A, " = (" + t.num(1 / m.p, 3) + " ") + sym(A, "v", "1") +
        sp(A, ")(" + t.num(m.q, 2) + " ") + sym(A, "r", "1") + sp(A, ") = ") + sym(A, "v", "1") + sym(A, "r", "1"), "start", big));
      out.push(tx(A, PX, y + 4.8 * dy, WORDS.area[vi], "start", big));
      out.push(tx(A, PX + 8, y + 5.8 * dy, sp(A, WORDS.now[vi] + ": " + t.num(m.A, 2) + " %"), "start", big));
      out.push(tx(A, PX + 8, y + 6.8 * dy, sp(A, WORDS.near[vi] + ": " + t.num(m.A1, 2) + " %"), "start", big));
      out.push(tx(A, PX + 8, y + 7.8 * dy, sp(A, WORDS.far[vi] + ": " + t.num(m.A2, 2) + " %"), "start", big));
      out.push(rect0(PX, y + 5.8 * dy - 9, "soft", ' style="fill:var(--accent, #a1381b);fill-opacity:0.35"'));
      out.push(rect0(PX, y + 6.8 * dy - 9, "fill-grid", ' style="stroke:var(--ink-3, #888);stroke-width:0.6"'),
        rect0(PX, y + 7.8 * dy - 9, "fill-grid", ' style="stroke:var(--ink-3, #888);stroke-width:0.6"'));
      function rect0(x, y0, c, extra) {
        return '<rect class="' + c + '" x="' + f(x - 2) + '" y="' + f(y0 + 2) + '" width="6" height="6"' + extra + "/>";
      }
      // the play button
      var bw = vi ? 92 : 70, by0 = SH - 34;
      out.push('<g class="amo-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
