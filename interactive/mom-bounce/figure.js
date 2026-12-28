/* S15, chapter 7, fig:mom-bounce (04-mom-restitution.md, ex:mom-tennis-e), the moving version of the still
   figs/S15/s15-07-bounce.py. A ball let go from rest at h_0 = 1.00 m above a hard floor, g = 9.81 m/s^2 and no air
   drag; the reader sets the coefficient of restitution e. The ball reaches the floor at v_0 = sqrt(2 g h_0) and
   leaves bounce n at e^n v_0, so the flight after bounce n lasts t_n = 2 e^n v_0 / g and rises to h_n = e^(2n) h_0.
   The drawing is the still: the height h against the time t from 0 to 2.7 s, the drop and the flights after the
   first five bounces (cut at 2.7 s), a dot at each click, dashed lines at the tops h_1 and h_2 of the first two
   flights and double arrows for the times t_1 and t_2. A label of h_1 or h_2 moves aside, with a short leader to
   its tick, when it would touch another; a double arrow too short to read is left out. At the start (e = 0.75) it is the still: t_1 = 0.677 s, t_2 = 0.508 s, h_1 = 0.5625 m, h_2 = 0.3164 m. */
phbFigure("mom-bounce", (function () {
  var TOL = 1e-9, G = 9.81, H0 = 1.0, V0 = Math.sqrt(2 * G * H0), T0 = V0 / G, TEND = 2.7, NB = 5;
  var SW = 560, SH = 250, X0 = 40, Y0 = 222, KT = 168, KH = 150, LIFT = 0.12, GAP = 12;
  var WORDS = {
    none: ["no bounce: the ball stops at the first click", "kh\u00f4ng n\u1ea3y: qu\u1ea3 b\u00f3ng d\u1eebng \u1edf ti\u1ebfng c\u1ed9p \u0111\u1ea7u ti\u00ean"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p) { return '<polygon class="' + c + '" points="' + pts(p) + '"/>'; }
  function pl(c, p) { return '<polyline class="' + c + '" points="' + pts(p) + '" style="fill:none"/>'; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + (i !== undefined ?
      '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>' : "");
  }
  function X(t) { return X0 + KT * t; }
  function Y(h) { return Y0 - KH * h; }
  // the clicks: c[0] ends the drop, c[n] ends the flight after bounce n
  function clicks(e) {
    var c = [T0], n;
    for (n = 1; n <= NB; n++) c.push(c[n - 1] + 2 * Math.pow(e, n) * V0 / G);
    return c;
  }
  // a double arrow from x1 to x2 at height y, with thin lines down to the time axis and its label above
  function dim(x1, x2, y, label) {
    var out = ln("muted", x1, Y0, x1, y - 6) + ln("muted", x2, Y0, x2, y - 6) + ln("muted", x1 + 5, y, x2 - 5, y);
    out += pg("fill-ink head", [[x1, y], [x1 + 6, y - 2.6], [x1 + 6, y + 2.6]]);
    out += pg("fill-ink head", [[x2, y], [x2 - 6, y - 2.6], [x2 - 6, y + 2.6]]);
    return out + tx("num", (x1 + x2) / 2, y - 5, label);
  }
  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var e = v.e, t1 = 2 * e * V0 / G, t2 = 2 * e * e * V0 / G, h1 = e * e * H0, h2 = Math.pow(e, 4) * H0;
      return {
        h0: H0, t1: t1, t2: t2, et: t1 > TOL ? t2 / t1 : null, h1: h1, h2: h2, hr: h1 > TOL ? h2 / h1 : null,
        eh: Math.sqrt(h1 / H0), say: e < TOL ? "none" : (e > 1 - TOL ? "elastic" : "bounce")
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, e = v.e, c = clicks(e), out = [], n, k, s, p, i;
      // the axes, with the ticks of the still
      out.push(ln("axis", X0, Y0, X(2.85), Y0), pg("fill-ink head", [[X(2.85) + 6, Y0], [X(2.85), Y0 - 2.6],
        [X(2.85), Y0 + 2.6]]));
      out.push(ln("axis", X0, Y0, X0, Y(1.32)), pg("fill-ink head", [[X0, Y(1.32) - 6], [X0 - 2.6, Y(1.32)],
        [X0 + 2.6, Y(1.32)]]));
      out.push(tx("num", X(2.85) + 10, Y0 + 4, it("num", "t") + '<tspan class="num"> (s)</tspan>', "start"));
      out.push(tx("num", X0 + 7, Y(1.32) - 1, sym("num", "h"), "start"));
      [0, 0.5, 1, 1.5, 2, 2.5].forEach(function (q) {
        out.push(ln("axis", X(q), Y0, X(q), Y0 + 3));
        out.push(tx("num", X(q), Y0 + 15, t.num(q, q % 1 ? 1 : 0)));
      });
      // the drop and the flights, cut at TEND
      p = [];
      for (k = 0; k <= 40; k++) { s = T0 * k / 40; p.push([X(s), Y(H0 - G * s * s / 2)]); }
      out.push(pl("path", p));
      for (n = 1; n <= NB && e > TOL; n++) {
        var u = Math.pow(e, n) * V0, a = c[n - 1], b = Math.min(c[n], TEND);
        if (a >= TEND) break;
        p = [];
        for (k = 0; k <= 40; k++) {
          s = (b - a) * k / 40;
          p.push([X(a + s), Y(Math.max(0, u * s - G * s * s / 2))]);
        }
        out.push(pl("path", p));
      }
      c.forEach(function (q, j) { if (q <= TEND + TOL && (j === 0 || e > TOL)) out.push(circ("dot", X(q), Y0, 2.6)); });
      if (e < TOL) {
        out.push(tx("lab", X(1.5), Y(0.6), WORDS.none[vi]));
      } else {
        // the dashed lines at the tops of the first two flights, and the times between the first three clicks
        var hs = [m.h1, m.h2], ts = [m.t1, m.t2];
        for (i = 0; i < 2; i++) {
          var top = c[i] + ts[i] / 2;
          out.push(ln("alt", X0, Y(hs[i]), X(top), Y(hs[i])));
          if (KT * ts[i] >= [14, 20][i]) out.push(dim(X(c[i]), X(c[i + 1]), Y(hs[i] + LIFT), sym("num", "t", i + 1)));
        }
      }
      // the names on the height axis at their lines; when h_1 or h_2 must move apart to at least GAP, all three
      // stand a little to the left, joined to their ticks by short leaders
      var want = [Y(H0)].concat(e > TOL ? [Y(m.h1), Y(m.h2)] : []), y = want.slice(), lim = Y0 - 7;
      for (i = 1; i < y.length; i++) y[i] = Math.max(y[i], y[i - 1] + GAP);
      for (i = y.length - 1; i > 0; i--) { y[i] = Math.min(y[i], lim); lim = y[i] - GAP; }
      var moved = y.some(function (q, j) { return Math.abs(q - want[j]) > 0.5; });
      for (i = 0; i < y.length; i++) {
        out.push(ln("axis", X0 - 3, want[i], X0, want[i]));
        if (moved) out.push(ln("muted", X0 - 13, y[i], X0 - 3, want[i]));
        out.push(tx("num", X0 - (moved ? 15 : 5), y[i] + 4, sym("num", "h", i), "end"));
      }
      return out.join("");
    }
  };
})());
