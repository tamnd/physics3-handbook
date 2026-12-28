/* Q1, chapter 11, fig:dbw-orbit-waves. De Broglie's wave wrapped round a circular orbit of hydrogen. You set
   the radius r in units of the Bohr radius a_0. On a Coulomb orbit v = v_1 sqrt(a_0/r), so the wavelength is lambda
   = h/(m_e v) = 2 pi sqrt(a_0 r) and the circle holds N = 2 pi r/lambda = sqrt(r/a_0) wavelengths
   (eq:dbw-orbit-count). The wave is drawn as R (1 + 0.16 cos(N phi)) for phi from 0 to 2 pi, measured from the
   right, as in the still picture figs/Q1/q1-11-orbit-waves.py. The circle keeps its size on the screen; the true
   radius grows with r. The two ends of the wave, marked by dots, meet at the right: they join only when N is a whole
   number n, at r = n^2 a_0 (eq:bhr-radius). The figure calls the wave closed when N lies within 0.02 of a whole
   number. On the right a scale of N from 0 to 4.2 marks the whole numbers. a_0 = 5.29177210544e-11 m (CODATA 2022). */
phbFigure("orbit-wave", (function () {
  var A0 = 0.0529177210544, W = 420, H = 240, CX = 120, CY = 120, R = 76, AMP = 0.16;
  var SX = 250, SW = 150, SY = 200, NMAX = 4.2;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function at(n, p) {
    var rr = R * (1 + AMP * Math.cos(n * p));
    return [CX + rr * Math.cos(p), CY - rr * Math.sin(p)];
  }
  function sx(n) { return SX + n / NMAX * SW; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.sqrt(v.r), k = Math.round(n);
      return { N: n, lam: 2 * Math.PI * Math.sqrt(A0 * A0 * v.r), n: k, gap: Math.abs(n - k),
        say: Math.abs(n - k) < 0.02 && k >= 1 ? "closed" : "open" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var pts = [], i, p, k, a, b;
      out.push('<circle class="muted" cx="' + f(CX) + '" cy="' + f(CY) + '" r="' + f(R) + '"/>');
      out.push('<circle class="dot" cx="' + f(CX) + '" cy="' + f(CY) + '" r="3"/>');
      for (i = 0; i <= 360; i += 1) {
        p = 2 * Math.PI * i / 360;
        a = at(m.N, p);
        pts.push(f(a[0]) + "," + f(a[1]));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      a = at(m.N, 0);
      b = at(m.N, 2 * Math.PI);
      out.push('<circle class="dot-a" cx="' + f(a[0]) + '" cy="' + f(a[1]) + '" r="3"/>');
      if (m.say === "open") {
        out.push('<circle class="dot" cx="' + f(b[0]) + '" cy="' + f(b[1]) + '" r="3"/>');
        out.push(tx("lab a", CX + R * 1.16 + 14, CY + 4, vi ? "lệch pha" : "out of step", "start"));
      }
      out.push(tx("num", CX, CY + R * 1.16 + 22, (vi ? "vòng tròn không theo tỉ lệ" : "circle not to scale")));
      // the readings, on the right
      out.push(tx("lab", SX, 40, it("r") + " = " + t.num(v.r, 2) + " " + it("a") + sub("0"), "start"));
      out.push(tx("lab", SX, 62, it("λ") + " = " + t.num(m.lam, 3) + " nm", "start"));
      out.push(tx("lab a", SX, 84, it("N") + " = 2π" + it("r") + "/" + it("λ") + " = " + t.num(m.N, 2), "start"));
      if (m.say === "closed") {
        out.push(tx("lab", SX, 112, (vi ? "khép kín: quỹ đạo " : "closed: orbit ") + it("n") + " = " + t.num(m.n, 0),
          "start"));
      }
      // the scale of N
      out.push(ln("axis", SX, SY, SX + SW, SY));
      for (k = 0; k <= 4; k += 1) {
        out.push(ln("axis", sx(k), SY - 4, sx(k), SY + 4), tx("num", sx(k), SY + 16, t.num(k, 0)));
      }
      out.push(tx("lab", SX + SW + 8, SY + 4, it("N"), "start"));
      out.push(ln("path", sx(m.N), SY - 18, sx(m.N), SY - 6) + '<polygon class="fill-a head" points="' +
        f(sx(m.N)) + "," + f(SY - 1) + " " + f(sx(m.N) - 3) + "," + f(SY - 7) + " " + f(sx(m.N) + 3) + "," +
        f(SY - 7) + '"/>');
      return out.join("");
    },
  };
})());
