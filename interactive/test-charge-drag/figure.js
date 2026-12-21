/* E1, chapter 2, fig:efl-test-charge. A source charge Q = +1 nC at the origin and the point P at the distance r along
   the direction of (2.6, 1.5), as in the still program figs/E1/e1-02-test-charge.py, with 12 faint lines of Q. The
   field at P is E = kQ/r^2 (k = 8.9875517862e9 N m^2/C^2) and points away from Q; a test charge q0 at P feels
   F = q0 E. The arrow E has the length 1.1 of the still picture at r = 3 and grows as 1/r^2; the arrow F has the
   length 0.8 q0/(1 nC) of it. When the longer arrow passes 2 units, both shrink together. At r = 3 and q0 = +1 nC it
   is panel (a) of the still picture; a negative q0 gives panel (b). */
phbFigure("test-charge-drag", (function () {
  var K = 8.9875517862, D = [2.6, 1.5], UL = Math.hypot(D[0], D[1]), U = [D[0] / UL, D[1] / UL], N = [-U[1], U[0]];
  var E0 = K / 9, LE = 1.1, LF = 0.8, MAXL = 2;
  var W = 350, H = 236, S = 56, OX = 46, TOP = 3.2, XR = [-0.8, 5.4], YR = [-1, 3.2];

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + S * x; }
  function Y(y) { return S * (TOP - y); }
  function tx(c, p, s, anchor, dx, dy) {
    return '<text class="' + c + '" x="' + f(X(p[0]) + (dx || 0)) + '" y="' + f(Y(p[1]) + (dy || 0)) +
      '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function arrow(c, p, q, hl) {
    var a = [X(p[0]), Y(p[1])], b = [X(q[0]), Y(q[1])], n = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (n < 1) return "";
    var ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n, h = Math.min(hl || 7, 0.5 * n), w = h * 0.45;
    var bx = b[0] - ux * h, by = b[1] - uy * h;
    return '<line class="' + c + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(bx) + '" y2="' + f(by) +
      '"/><polygon class="' + c + ' head" points="' + f(b[0]) + "," + f(b[1]) + " " + f(bx - uy * w) + "," +
      f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function bold(s) { return '<tspan font-weight="bold">' + s + "</tspan>"; }
  function q0() { return '<tspan class="it">q</tspan><tspan class="sub" dy="3">0</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = K / (v.r * v.r);
      return { E: e, F: Math.abs(v.q) * e, q: v.q, say: v.q > 0 ? "along" : (v.q < 0 ? "against" : "zero") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function at(p, s, n) { return [p[0] + s * U[0] + n * N[0], p[1] + s * U[1] + n * N[1]]; }
      // the faint lines of Q, clipped to the frame
      for (var k = 0; k < 12; k++) {
        var a = 2 * Math.PI * (k + 0.5) / 12, c = Math.cos(a), s = Math.sin(a), e = 8;
        if (c > 1e-9) e = Math.min(e, XR[1] / c); if (c < -1e-9) e = Math.min(e, XR[0] / c);
        if (s > 1e-9) e = Math.min(e, YR[1] / s); if (s < -1e-9) e = Math.min(e, YR[0] / s);
        out.push('<line class="grid" x1="' + f(X(0.35 * c)) + '" y1="' + f(Y(0.35 * s)) + '" x2="' + f(X(e * c)) +
          '" y2="' + f(Y(e * s)) + '"/>');
      }
      // the source charge
      out.push('<circle class="soft" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="' + f(S * 0.24) + '"/>',
        tx("lab a", [0, 0], "+", "middle", 0, 4), tx("lab it", [0, 0], "Q", "end", -15, 15));
      // the arrows E and F at P; both shrink together when the longer one passes MAXL
      var P = [v.r * U[0], v.r * U[1]], le = LE * m.E / E0, lf = LF * Math.abs(v.q) * m.E / E0;
      var sc = Math.min(1, MAXL / Math.max(le, lf)), sg = v.q > 0 ? 1 : -1;
      le *= sc; lf *= sc;
      if (v.q !== 0) out.push(arrow("force", at(P, 0, 0), at(P, sg * lf, 0), 8));
      out.push(arrow("vel", at(P, 0, 0), at(P, le, 0)));
      out.push(tx("lab", at(P, Math.max(0.6 * le, 0.3), 0.2), bold("E"), "end", 0, 0));
      if (v.q !== 0) out.push(tx("lab a", at(P, sg * Math.max(0.6 * lf, 0.3), -0.2), bold("F") + " = " + q0() + bold("E"),
        sg > 0 ? "start" : "end", 0, 8));
      // the test charge at P
      out.push('<circle class="' + (v.q > 0 ? "soft" : "body") + '" cx="' + f(X(P[0])) + '" cy="' + f(Y(P[1])) +
        '" r="' + f(S * 0.12) + '"/>');
      out.push(tx("lab", at(P, 0, 0), q0() + (v.q > 0 ? " &gt; 0" : (v.q < 0 ? " &lt; 0" : " = 0")), "end", -9, -9));
      out.push(tx("lab", at(P, 0, 0), "P", "start", 7, 15));
      return out.join("");
    },
  };
})());
