/* B1, chapter 2, fig:jmp-impulse-area. The model force plate record of figs/B1/b1-02-impulse-area.py for a person of
   70 kg, as F_N/mg against t from the still start to take-off, with the line of the weight. The force is joined by
   cosine pieces between the knots (0, 1), (0.40, 1), (0.58, dip), (0.74, 1), (0.84, peak), (t_off - 0.05, peak - 0.2)
   and (t_off, 0); the reader sets the dip, the peak and the take-off time t_off. At 0.30, 2.6 and 1.10 s these are
   the knots of the still picture. The areas between the curve and the line, by the trapezoid rule in steps of 0.1 ms,
   give the impulse of the net force (eq:jmp-impulse): the parts below the line are negative (grey), the part above
   is positive (shaded). The take-off speed is v_0 = J/m, and the centre of mass rises h = v_0^2/(2g) after take-off
   (eq:jmp-height-speed). When the net impulse is not positive, the readout gives v_0 = 0 and h = 0. */
phbFigure("jmp-force-plate", (function () {
  var G = 9.81, M = 70, DT = 1e-4;
  var W = 360, H = 214, X0 = 44, X1 = 344, YT = 20, YB = 178, TM = 1.2, FM = 3;
  function PX(t) { return X0 + (X1 - X0) * t / TM; }
  function PY(y) { return YB - (YB - YT) * y / FM; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function knots(v) {
    return [[0, 1], [0.40, 1], [0.58, v.dip], [0.74, 1], [0.84, v.peak], [v.toff - 0.05, v.peak - 0.2], [v.toff, 0]];
  }
  function force(kn, t) {   // a cosine piece between each pair of knots, so the slope is zero at each knot
    for (var i = 0; i < kn.length - 1; i++) {
      if (t <= kn[i + 1][0] + 1e-12) {
        var s = (t - kn[i][0]) / (kn[i + 1][0] - kn[i][0]);
        return kn[i][1] + (kn[i + 1][1] - kn[i][1]) * (1 - Math.cos(Math.PI * s)) / 2;
      }
    }
    return 0;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var kn = knots(v), n = Math.round(v.toff / DT), neg = 0, pos = 0, i, a, b;
      a = M * G * (force(kn, 0) - 1);
      for (i = 1; i <= n; i++) {
        b = M * G * (force(kn, i * DT) - 1);
        neg += DT * (Math.min(a, 0) + Math.min(b, 0)) / 2;
        pos += DT * (Math.max(a, 0) + Math.max(b, 0)) / 2;
        a = b;
      }
      var j = neg + pos, v0 = Math.max(0, j / M), h = v0 * v0 / (2 * G);
      return { jneg: neg, jpos: pos, jnet: j, v0: v0, h: h, v0r: t2(v0), hr: Math.round(100 * h), say: j > 0 ? "jump" : "none" };
      function t2(x) { return Math.round(100 * x) / 100; }
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s, vi = t.lang === "vi";
      var kn = knots(v), n = Math.round(v.toff / 0.002), lo = [], hi = [], cur = [];
      for (k = 0; k <= n; k++) {
        s = k * 0.002;
        var y = force(kn, s);
        cur.push(f(PX(s)) + "," + f(PY(y)));
        lo.push(f(PX(s)) + "," + f(PY(Math.min(y, 1))));
        hi.push(f(PX(s)) + "," + f(PY(Math.max(y, 1))));
      }
      var base = " " + f(PX(n * 0.002)) + "," + f(PY(1)) + " " + f(PX(0)) + "," + f(PY(1));
      out.push('<polygon class="fill-grid" points="' + lo.join(" ") + base + '"/>');
      out.push('<polygon class="fill-soft" points="' + hi.join(" ") + base + '"/>');
      for (k = 1; k <= FM; k++) out.push(ln("grid", X0, PY(k), X1, PY(k)));
      for (k = 0; k <= FM; k++) out.push(tx("num", X0 - 4, PY(k) + 3.5, String(k), "end"));
      for (k = 0; k <= 6; k++) {
        out.push(ln("tick", PX(0.2 * k), YB, PX(0.2 * k), YB + 3), tx("num", PX(0.2 * k), YB + 13, t.num(0.2 * k, 1)));
      }
      out.push(ln("ref", X0, PY(1), X1, PY(1)), tx("num", PX(0.2), PY(1) - 4, vi ? "trọng lượng" : "weight"));
      out.push('<polyline class="line" fill="none" points="' + cur.join(" ") + '"/>');
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("num", X0 + 4, YT - 8, '<tspan class="it">F</tspan><tspan class="sub" dy="3">N</tspan><tspan dy="-3">/</tspan><tspan class="it">mg</tspan>', "start"));
      out.push(tx("lab", X1, YB + 28, '<tspan class="it">t</tspan> (s)', "end"));
      // the impulses: the negative total left of the dip, under the line; the positive part in the push
      out.push(tx("lab", PX(0.30), PY(0.55), t.num(m.jneg, 1).replace("-", "−") + " N s"));
      out.push(tx("lab a", PX(0.93), PY(1 + 0.47 * (v.peak - 1)) + 4, "+" + t.num(m.jpos, 1) + " N s"));
      var right = PX(v.toff) + 52 < W;   // to the right of the drop, as in the still, or to its left, clear of it
      out.push(tx("num", PX(v.toff) + (right ? 4 : -10), PY(0.45), vi ? "rời đất" : "take-off", right ? "start" : "end"));
      return out.join("");
    },
  };
})());
