/* F4, chapter 2, fig:ctr-response. The poles and the response of a damped oscillator,
   chi = 1/(m(omega_0^2 - omega^2 + 2 i gamma omega)), in units of omega_0. The reader sets g = gamma/omega_0.
   (a) The plane of a complex omega/omega_0, the lower half, where chi is analytic, shaded. The poles (dots) sit at
   +-sqrt(1 - g^2) + i g for g < 1, on the circle |omega| = omega_0, and at i(g -+ sqrt(g^2 - 1)) for g > 1, on the
   imaginary axis; the ink paths are the ones they follow as g grows from 0 to 2, as in the still picture.
   (b) m omega_0^2 chi' (ink) and m omega_0^2 chi'' (accent) against omega/omega_0 from 0 to 3; the vertical scale
   grows with the peak, whose height at omega_0 is 1/(2g). (c) The answer to a kick of impulse J at t = 0,
   x m omega_0/J = e^(-g tau) sin(w tau)/w with tau = omega_0 t and w = sqrt(1 - g^2) (eq:ctr-kick-response); it is
   e^(-g tau) sinh(k tau)/k with k = sqrt(g^2 - 1) above critical damping and tau e^(-tau) at it. It is zero before the
   kick. The dashed envelopes are +-e^(-g tau)/w. At the start value, g = 0.2, panels (a) and (b) are the still
   picture figs/F4/f4-02-response.py: the poles at +-0.979796 + 0.2 i, chi'' = 2.5 at omega_0. */
phbFigure("response", (function () {
  var W = 400, H = 312;
  var AX = 72, AY = 146, AS = 32;                            // (a): the origin and px per omega_0
  var BX0 = 186, BX1 = 388, BT = 22, BB = 172;               // (b): omega/omega_0 from 0 to 3
  var CX0 = 36, CX1 = 388, CT = 212, CB = 286, TLO = -3, THI = 30;   // (c): omega_0 t from -3 to 30
  var LO = 2 - Math.sqrt(3), HI = 2 + Math.sqrt(3);

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function sp(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function head(c, x, y, ux, uy) {
    var bx = x - 5 * ux, by = y - 5 * uy;
    return '<polygon class="' + c + ' head" points="' + f(x) + "," + f(y) + " " + f(bx - 2.5 * uy) + "," +
      f(by + 2.5 * ux) + " " + f(bx + 2.5 * uy) + "," + f(by - 2.5 * ux) + '"/>';
  }
  function ZX(x) { return AX + AS * x; }
  function ZY(y) { return AY - AS * y; }
  function parts(u, g) {
    var d = (1 - u * u) * (1 - u * u) + 4 * g * g * u * u;
    return [(1 - u * u) / d, 2 * g * u / d];
  }
  function kick(tau, g) {                                    // x m omega_0/J at tau = omega_0 t
    if (tau <= 0) return 0;
    var q = 1 - g * g, e = Math.exp(-g * tau);
    if (Math.abs(q) < 1e-12) return tau * e;
    if (q > 0) { var w = Math.sqrt(q); return e * Math.sin(w * tau) / w; }
    var k = Math.sqrt(-q);
    return e * Math.sinh(k * tau) / k;
  }
  // the frequencies of panel (b): even over 0 to 3, with more near the line when it is narrow
  function grid(g) {
    var us = [], k;
    for (k = 0; k <= 300; k++) us.push(3 * k / 300);
    for (k = 0; k <= 200; k++) {
      var u = 1 + 8 * g * (k / 100 - 1);
      if (u > 0 && u < 3) us.push(u);
    }
    return us.sort(function (a, b) { return a - b; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = v.g, q = 1 - g * g, under = q > 1e-12;
      var r = Math.sqrt(Math.abs(q));
      return { wd: under ? r : 0, slow: under ? g : g - r, fast: under ? g : g + r, pk: 1 / (2 * g),
               say: under ? "ring" : "creep" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a, g = v.g;
      // (a) the plane, the lower half shaded, and the paths of the poles as g grows from 0 to 2
      out.push('<rect class="fill-grid" x="' + f(ZX(-1.55)) + '" y="' + f(AY) + '" width="' + f(AS * 3.1) +
        '" height="' + f(AS * 0.9) + '"/>');
      out.push(ln("axis", ZX(-1.55), AY, ZX(1.55), AY), ln("axis", AX, ZY(-0.9), AX, ZY(4.1)));
      [-1, 1].forEach(function (x) {
        out.push(ln("tick", ZX(x), AY - 3, ZX(x), AY + 3), tx("num", ZX(x), AY + 13, x < 0 ? "−1" : "1"));
      });
      [2, 3].forEach(function (y) {
        out.push(ln("tick", AX - 3, ZY(y), AX + 3, ZY(y)), tx("num", AX - 5, ZY(y) + 3.5, String(y), "end"));
      });
      var right = [], left = [];
      for (k = 0; k <= 60; k++) {
        a = Math.PI / 2 * k / 60;
        right.push(f(ZX(Math.cos(a))) + "," + f(ZY(Math.sin(a))));
        left.push(f(ZX(-Math.cos(a))) + "," + f(ZY(Math.sin(a))));
      }
      out.push(poly("line", right), poly("line", left), ln("line", AX, ZY(LO), AX, ZY(HI)));
      a = 0.55 * Math.PI / 2;
      out.push(head("vel", ZX(Math.cos(a)), ZY(Math.sin(a)), -Math.sin(a), -Math.cos(a)));
      out.push(head("vel", ZX(-Math.cos(a)), ZY(Math.sin(a)), Math.sin(a), -Math.cos(a)));
      out.push(head("vel", AX, ZY(2.6), 0, -1), head("vel", AX, ZY(0.55), 0, 1));
      out.push(dot("dot-a", ZX(m.wd), ZY(m.fast), 3.5), dot("dot-a", ZX(-m.wd), ZY(m.slow), 3.5));
      out.push(tx("lab", ZX(1.6), AY + 4, "Re " + it("ω"), "start"), tx("lab", AX + 6, ZY(4.1) + 4, "Im " + it("ω"),
        "start"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 30, 14, "(b)", "start"), tx("lab", 8, CT - 6,
        "(c)", "start"));
      // (b) the two parts; the vertical scale follows the peak
      var us = grid(g), p1 = [], p2 = [], c1 = [], c2 = [], hi = 0, lo = 0;
      us.forEach(function (u) {
        var c = parts(u, g);
        c1.push(c[0]); c2.push(c[1]);
        hi = Math.max(hi, c[0], c[1]); lo = Math.min(lo, c[0]);
      });
      var yhi = Math.max(2.6, 1.05 * hi), ylo = Math.min(-1.5, 1.1 * lo);
      var step = yhi - ylo > 16 ? 5 : yhi - ylo > 7 ? 2 : 1;
      function PX(u) { return BX0 + (BX1 - BX0) * u / 3; }
      function PY(y) { return BB - (BB - BT) * (y - ylo) / (yhi - ylo); }
      for (k = Math.ceil(ylo / step); k * step <= yhi; k++) {
        if (k) out.push(ln("grid", PX(0), PY(k * step), PX(3), PY(k * step)));
        out.push(tx("num", PX(0) - 4, PY(k * step) + 3.5, k < 0 ? "−" + String(-k * step) : String(k * step), "end"));
      }
      out.push(ln("tick", PX(0), PY(0), PX(3), PY(0)));
      for (k = 0; k <= 3; k++) out.push(tx("num", PX(k), BB + 12, String(k)));
      out.push(ln("axis", PX(0), BB, PX(3), BB), ln("axis", PX(0), BB, PX(0), BT));
      out.push(tx("lab", PX(3), BB + 26, it("ω") + "/" + it("ω") + sb("0"), "end"));
      us.forEach(function (u, i) {
        p1.push(f(PX(u)) + "," + f(PY(c1[i])));
        p2.push(f(PX(u)) + "," + f(PY(c2[i])));
      });
      out.push(poly("line", p1), poly("path", p2));
      out.push(tx("lab", PX(3), BT + 6, it("mω") + sb("0") + sp("2") + it("χ") + "′", "end"));
      out.push(tx("lab a", PX(3), BT + 21, it("mω") + sb("0") + sp("2") + it("χ") + "″", "end"));
      out.push(dot("dot-a", PX(1), PY(m.pk), 2.6));
      // (c) the answer to a kick at t = 0
      function QX(s) { return CX0 + (CX1 - CX0) * (s - TLO) / (THI - TLO); }
      function QY(y) { return (CT + CB) / 2 - (CB - CT) / 2 * y; }
      out.push(ln("grid", QX(TLO), QY(1), QX(THI), QY(1)), ln("grid", QX(TLO), QY(-1), QX(THI), QY(-1)));
      out.push(ln("axis", QX(TLO), QY(0), QX(THI), QY(0)), ln("axis", QX(0), CB + 4, QX(0), CT - 4));
      [[1, "1"], [-1, "−1"]].forEach(function (p) { out.push(tx("num", QX(0) - 4, QY(p[0]) + 3.5, p[1], "end")); });
      for (k = 10; k <= 30; k += 10) {
        out.push(ln("tick", QX(k), QY(0) - 3, QX(k), QY(0) + 3), tx("num", QX(k), QY(0) + 13, String(k)));
      }
      out.push(tx("lab", QX(THI), CB + 18, it("ω") + sb("0") + it("t"), "end"));
      out.push(tx("lab", QX(0) + 6, CT - 6, it("xmω") + sb("0") + "/" + it("J"), "start"));
      var xs = [], up = [], dn = [], n = 600;
      for (k = 0; k <= n; k++) {
        var s = TLO + (THI - TLO) * k / n;
        xs.push(f(QX(s)) + "," + f(QY(kick(s, g))));
      }
      if (m.wd > 0.05) {
        for (k = 0; k <= 120; k++) {
          var e = Math.exp(-g * THI * k / 120) / m.wd;
          if (e <= 1.15) {
            up.push(f(QX(THI * k / 120)) + "," + f(QY(e)));
            dn.push(f(QX(THI * k / 120)) + "," + f(QY(-e)));
          }
        }
        if (up.length > 1) out.push(poly("ref", up), poly("ref", dn));
      }
      out.push(poly("path", xs));
      out.push(tx("lab a", QX(THI), CT + 2, it("γ") + "/" + it("ω") + sb("0") + " = " + t.num(g, 2), "end"));
      return out.join("");
    },
  };
})());
