/* E3, chapter 10, fig:dif-rayleigh. Two equal stars seen through a round opening (eq:dif-airy, eq:dif-rayleigh),
   computed, not simulated. The stars are incoherent, so their irradiances add. Each makes the Airy pattern
   A(x) = [2 J_1(u) / u]^2 with u = j_11 x, where x is the angle in units of theta_R and j_11 = 3.8317 is the first
   zero of J_1, so the first dark ring lies at x = 1. J_1 comes from its power series, which is good to about 1e-11 at
   the largest u drawn (14.4). The reader sets the separation s of the stars, in units of theta_R (0.3 to 2.5), and
   the diameter D of the opening (0.005 to 2.4 m); lambda = 550 nm is fixed, and theta_R = 1.22 lambda / D is printed
   in seconds of arc.
   The sum is I(x) = A(x - s/2) + A(x + s/2). Its peak is found on a grid of x from 0 to s/2 + 0.5 and refined by a
   golden-section search. The dip is I(0) divided by the peak. The midpoint stops being a minimum where the second
   derivative of I there is zero, that is where s/2 is the inflection point of A: s_c = 0.77657 theta_R (Python, from
   the Bessel series). Below s_c the sum has one peak, at the midpoint, and the dip is set to 1.
   The plot: x from -2.5 to 2.5, the two Airy patterns thin, their sum thick in the accent colour, a dashed line at
   the peak of the sum and the dip printed above the midpoint. At the start values, s = 1.0 and D = 2.4 m, the dip is
   0.735 and theta_R = 0.058 arcsec, panel (b) of the still figure e3-10-rayleigh. */
phbFigure("dif-rayleigh", (function () {
  var W = 400, H = 250, J11 = 3.8317059702075123, LAM = 550e-9, SC = 0.77656688870597610, XR = 2.5;
  var ARC = 180 / Math.PI * 3600;
  var PX = [40, 385], PT = 40, PB = 196, YM = 2;
  var WORDS = {
    en: { irr: "irradiance", one: "one peak", dip: "dip" },
    vi: { irr: "độ rọi năng lượng", one: "một đỉnh", dip: "chỗ lõm" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function neg(s) { return String(s).replace("-", "\u2212"); }   // a true minus sign
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) { return { s: clamp(v.s, 0.3, 2.5), D: clamp(v.D, 0.005, 2.4) }; }
  // J_1 by its power series: sum of (-1)^k (u/2)^(2k+1) / (k! (k+1)!)
  function j1(u) {
    var h = u / 2, term = h, sum = 0, k = 0;
    while (Math.abs(term) > 1e-17 * Math.max(1, Math.abs(sum)) || k < 2) {
      sum += term;
      k += 1;
      term = -term * h * h / (k * (k + 1));
    }
    return sum;
  }
  // the Airy pattern of one star, 1 at its centre, 0 at x = 1 (the first dark ring)
  function airy(x) {
    var u = J11 * x;
    if (Math.abs(u) < 1e-8) return 1;
    var g = 2 * j1(u) / u;
    return g * g;
  }
  function pair(x, s) { return airy(x - s / 2) + airy(x + s / 2); }
  // the peak of the sum for x >= 0, and where it lies
  function peak(s) {
    var n = 400, top = s / 2 + 0.5, i, best = 0, bx = 0;
    for (i = 0; i <= n; i++) {
      var x = top * i / n, y = pair(x, s);
      if (y > best) { best = y; bx = x; }
    }
    var lo = Math.max(0, bx - top / n), hi = bx + top / n, g = (Math.sqrt(5) - 1) / 2;
    var c = hi - g * (hi - lo), d = lo + g * (hi - lo), fc = pair(c, s), fd = pair(d, s);
    for (i = 0; i < 80; i++) {
      if (fc > fd) { hi = d; d = c; fd = fc; c = hi - g * (hi - lo); fc = pair(c, s); }
      else { lo = c; c = d; fc = fd; d = lo + g * (hi - lo); fd = pair(d, s); }
    }
    var xm = (lo + hi) / 2, ym = pair(xm, s);
    return ym >= best ? [xm, ym] : [bx, best];
  }

  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], k, s = v.s;
    function X(q) { return x0 + (x1 - x0) * (q + XR) / (2 * XR); }
    function Y(q) { return PB - (PB - PT) * q / YM; }
    function curve(fn, c, extra) {
      var p = [], i;
      for (i = 0; i <= 500; i++) { var q = -XR + 2 * XR * i / 500; p.push(f(X(q)) + "," + f(Y(fn(q)))); }
      return '<polyline class="' + c + '"' + (extra || "") + ' points="' + p.join(" ") + '"/>';
    }
    out.push(tx("num", 10, 14, w.irr));
    out.push(tx("num", x1 - 64, 14, it("s") + " = " + t.num(s, 2) + " " + sym("θ", "R")));
    out.push(tx("num", x1 - 64, 28, it("D") + " = " + t.num(v.D, 3) + " m"));
    for (k = 0; k <= 4; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k / 2), x1, Y(k / 2)));
      out.push(tx("num", x0 - 4, Y(k / 2) + 3.5, t.num(k / 2, k % 2 ? 1 : 0), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = -2 * XR; k <= 2 * XR; k++) {
      out.push(ln("tick", X(k / 2), PB, X(k / 2), PB - (k % 2 ? 2.5 : 4)));
      if (k % 2 === 0) out.push(tx("num", X(k / 2), PB + 13, neg(t.num(k / 2, 0)), "middle"));
    }
    // text with a tspan is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("num", (x0 + x1) / 2 - 12, PB + 30, it("θ") + "/" + sym("θ", "R")));
    out.push(curve(function (q) { return airy(q - s / 2); }, "line", ' style="stroke-width:.8"'));
    out.push(curve(function (q) { return airy(q + s / 2); }, "line", ' style="stroke-width:.8"'));
    out.push(curve(function (q) { return pair(q, s); }, "path"));
    // the centres of the two stars
    out.push('<circle class="dot" cx="' + f(X(-s / 2)) + '" cy="' + f(PB) + '" r="2.5"/>');
    out.push('<circle class="dot" cx="' + f(X(s / 2)) + '" cy="' + f(PB) + '" r="2.5"/>');
    if (m.one) {
      out.push('<circle class="dot-a" cx="' + f(X(0)) + '" cy="' + f(Y(m.mid)) + '" r="3"/>');
      out.push(tx("num", X(0), Y(m.mid) - 8, w.one, "middle"));
    } else {
      var xa = X(-m.xp), xb = X(m.xp), yp = Y(m.peak);
      out.push(ln("ref", xa, yp, xb, yp));
      out.push('<circle class="dot-a" cx="' + f(X(0)) + '" cy="' + f(Y(m.mid)) + '" r="3"/>');
      out.push(tx("num", X(0), yp - 6, w.dip + " " + t.num(m.dip, 3), "middle"));
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), s = v.s, mid = pair(0, s), one = s < SC, p = one ? [0, mid] : peak(s);
      var dip = one ? 1 : mid / p[1], tR = 1.22 * LAM / v.D;
      var say = one ? "one" : s < 1 ? "close" : s < 1.005 ? "rayleigh" : "apart";
      return { s: s, D: v.D, mid: mid, peak: p[1], xp: p[0], dip: dip, one: one, tR: tR * ARC, sep: s * tR * ARC,
        say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + plot(v, m, t, w);
    },
  };
})());
