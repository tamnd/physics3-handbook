/* S14, chapter 2, fig:vel-chords-tangent (sec:vel-instantaneous). A cart rolls from rest down a slope, x = 0.5 t^2
   with x in m and t in s (cart_x of figs/S14/_s14_02b.py). P is the point at the time tP and Q the point at
   tP + dt. The chord PQ has the slope (x(tP + dt) - x(tP)) / dt = tP + dt / 2, the average velocity over the
   interval; the tangent at P, dashed, has the slope tP, the velocity at P. So the chord is steeper than the tangent
   by dt / 2, and it turns into the tangent as dt shrinks. The dashed lines under the chord give dt and dx. The grey
   chords are the longer chords of the table of the text (dt = 2, 1 and 0.5 s) that are longer than the chord of the
   reader. At the start values, P at 2 s and dt = 0.5 s, the picture is the still figs/S14/s14-02-chords-tangent.py:
   the chords to 4 s, 3 s and 2.5 s, with the slopes 3.0, 2.5 and 2.25 m/s, and the tangent of slope 2.0 m/s. */
phbFigure("vel-chord-tangent", (function () {
  var W = 560, H = 300, L = 48, R = 520, TOP = 16, B = 262, TMAX = 4.5, XMAX = 10.5, DTS = [2, 1, 0.5], CLOSE = 0.1;
  var NAMES = {
    chord: ["slope of the chord PQ", "độ dốc của dây cung PQ"],
    tan: ["slope of the tangent at P", "độ dốc của tiếp tuyến tại P"],
    tangent: ["tangent", "tiếp tuyến"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function X(t) { return L + t / TMAX * (R - L); }
  function Y(x) { return B - x / XMAX * (B - TOP); }
  function pos(t) { return 0.5 * t * t; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  // the line through (t0, x0) with this slope from ta to tb, cut to the box of the graph
  function line(c, t0, x0, slope, ta, tb, extra) {
    ta = Math.max(ta, 0, t0 - x0 / slope);
    tb = Math.min(tb, TMAX, t0 + (XMAX - x0) / slope);
    if (tb <= ta) return "";
    return ln(c, X(ta), Y(x0 + (ta - t0) * slope), X(tb), Y(x0 + (tb - t0) * slope), extra);
  }
  // a number with up to three decimals and at least one, as 3.0, 2.25 or 2.005
  function nice(t, x) {
    var s = Number(x).toFixed(3).replace(/0+$/, "").replace(/\.$/, ".0");
    return t.num(Number(s), s.split(".")[1].length);
  }
  var ACC = ' style="stroke:var(--accent, #a1381b);stroke-width:1.5;stroke-dasharray:5 3"';
  var THIN = ' style="stroke-width:0.8"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tP = v.tP, dt = v.dt, t1 = tP + dt, x0 = pos(tP), x1 = pos(t1), dx = x1 - x0, slope = dx / dt;
      return { tP: tP, dt: dt, t1: t1, x0: x0, x1: x1, dx: dx, slope: slope, v: tP, gap: slope - tP,
        say: dt <= CLOSE + 1e-9 ? "close" : "chord" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, k, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var P = [X(m.tP), Y(m.x0)], Q = [X(m.t1), Y(m.x1)];
      // the grid, the axes and their numbers
      for (k = 1; k <= 4; k++) out.push(ln("grid", X(k), B, X(k), TOP));
      for (k = 2; k <= 10; k += 2) out.push(ln("grid", L, Y(k), R, Y(k)));
      for (k = 0; k <= 4; k++) out.push(tx("num", X(k), B + 14, String(k), "middle"));
      for (k = 0; k <= 10; k += 2) out.push(tx("num", L - 6, Y(k) + 3.5, String(k), "end"));
      out.push(ln("axis", L, B, R + 10, B), ln("axis", L, B, L, TOP - 6));
      out.push(tx("lab", R + 10, B - 7, '<tspan class="it">t</tspan> (s)', "end"));
      out.push(tx("lab", L + 7, TOP, '<tspan class="it">x</tspan> (m)'));
      // the position of the cart
      var pts = [];
      for (k = 0; k <= 90; k++) pts.push(f(X(TMAX * k / 90)) + "," + f(Y(pos(TMAX * k / 90))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the longer chords of the table, grey, with their slopes
      DTS.forEach(function (h) {
        if (h <= m.dt + 1e-9 || m.tP + h > TMAX + 1e-9) return;
        var te = m.tP + h, s = (pos(te) - m.x0) / h;
        out.push(ln("muted", P[0], P[1], X(te), Y(pos(te)), ' style="stroke-width:1.1"'));
        out.push(dot("muted", X(te), Y(pos(te)), 2.2));
        out.push(tx("num", X(te) + (h === 2 ? 6 : 9), Y(pos(te)) + (h === 2 ? 4 : h === 1 ? 18 : 14), nice(t, s) + " m/s"));
      });
      // the tangent at P, dashed, with its slope beside it where there is room (it is also at the top left)
      out.push(line("line", m.tP, m.x0, m.v, m.tP - 1.2, TMAX, ACC));
      var yl = Y(m.x0 + (3.7 - m.tP) * m.v) + 16;
      if (m.t1 <= 3.2 && yl < B - 18) {
        out.push(tx("lab a", X(3.7) + 4, yl, NAMES.tangent[vi] + ", " + nice(t, m.v) + " m/s"));
      }
      // the chord PQ, long and thin, then the part from P to Q, with dt and dx under it
      out.push(line("line", m.tP, m.x0, m.slope, m.tP - 0.8, m.t1 + 0.6, THIN));
      out.push(ln("ref", P[0], P[1], Q[0], P[1]), ln("ref", Q[0], P[1], Q[0], Q[1]));
      if (m.dt >= 0.3) {
        out.push(tx("num", (P[0] + Q[0]) / 2, P[1] + 13, '<tspan class="it">Δt</tspan>', "middle"));
        out.push(tx("num", Q[0] + 5, (P[1] + Q[1]) / 2 + 8, '<tspan class="it">Δx</tspan>'));
      }
      out.push(ln("line", P[0], P[1], Q[0], Q[1]));
      out.push(dot("dot", Q[0], Q[1], 2.6));
      if (m.dt >= 0.4) out.push(tx("lab", Q[0] + 7, Q[1] + 4, nice(t, m.slope) + " m/s"));
      out.push(tx("lab", Q[0] - 7, Q[1] - 5, '<tspan class="it">Q</tspan>', "end"));
      out.push(dot("dot-a", P[0], P[1], 3.4));
      out.push(tx("lab", P[0] - 6, P[1] - 8, '<tspan class="it">P</tspan>', "end"));
      // the two slopes, one under the other at the top left
      out.push(ln("line", L + 14, TOP + 22, L + 38, TOP + 22));
      out.push(tx("lab", L + 46, TOP + 26, NAMES.chord[vi] + " = " + nice(t, m.slope) + " m/s"));
      out.push(ln("line", L + 14, TOP + 40, L + 38, TOP + 40, ACC));
      out.push(tx("lab a", L + 46, TOP + 44, NAMES.tan[vi] + " = " + nice(t, m.v) + " m/s"));
      return out.join("");
    }
  };
})());
