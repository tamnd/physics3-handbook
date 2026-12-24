/* E3, chapter 6, fig:frs-ftir. Frustrated total internal reflection (eq:frs-ftir): light in glass with
   n = 1.51509 (N-BK7 at 632.8 nm) meets a gap of air of width d at the angle theta_1, past the critical angle
   41.3 degrees, and a second block of the same glass lies beyond the gap. The field in the gap falls as
   e^(-kappa z), with kappa = (2 pi / lambda_0) sqrt(n^2 sin^2 theta_1 - 1). From the boundary conditions at both
   faces (as ftir in figs/E3/_e3_06b.py),
     T = 1 / (1 + ((q^2 + kappa^2)^2 / (4 q^2 kappa^2)) sinh^2(kappa d)),
   with q = (2 pi / lambda_0) n cos theta_1 for s light and q / n^2 for p light.
   (a) The two blocks seen from the side, not to scale: the gap is drawn wider as d grows, a shaded profile shows
   the evanescent field, and the reflected and the transmitted beams are drawn as bright as R and T, for light with
   equal parts of s and p. (b) T_s and T_p against d from 0 to 1000 nm at the angle of the reader, with dots at d.
   At the start values, theta_1 = 45 degrees and d = 100 nm, T_s = 0.726 and 1/kappa = 262 nm, as in the still
   picture figs/E3/e3-06-ftir.py. */
phbFigure("frs-ftir", (function () {
  var W = 400, H = 250, R = Math.PI / 180;
  var N = 1.51509, LAM = 632.8;
  var PX = [232, 382], PT = 34, PB = 196;               // the plot of (b)
  var WORDS = {
    en: { refl: "reflected", tran: "transmitted", glass: "glass", air: "air", nm: "nm" },
    vi: { refl: "phản xạ", tran: "truyền qua", glass: "thủy tinh", air: "không khí", nm: "nm" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function poly(c, pts, extra) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }

  // kappa in 1/nm, and the transmittance across a gap of d nm at theta degrees for s or p light.
  function kappa(th) {
    return 2 * Math.PI / LAM * Math.sqrt(Math.pow(N * Math.sin(th * R), 2) - 1);
  }
  function trans(d, th, pol) {
    var k0 = 2 * Math.PI / LAM, ka = kappa(th), q = k0 * N * Math.cos(th * R);
    var q1 = pol === "s" ? q : q / (N * N), sh = Math.sinh(ka * d);
    return 1 / (1 + (Math.pow(q1 * q1 + ka * ka, 2) / (4 * q1 * q1 * ka * ka)) * sh * sh);
  }

  // (a) the two blocks, the gap and the beams
  function blocks(th, d, m, t, w) {
    var out = [], x0 = 12, x1 = 200, yc = 112, g = 0.046 * d;
    var top = yc - g / 2, bot = yc + g / 2, ox = 96;
    var s = Math.sin(th * R), c = Math.cos(th * R);
    var Ld = Math.min(70, (178 - bot) / c), Lu = Math.min(70, (top - 42) / c);   // the lower and upper beams
    out.push('<rect class="fill-grid" x="' + f(x0) + '" y="' + f(bot) + '" width="' + f(x1 - x0) + '" height="' +
      f(214 - bot) + '"/>');
    out.push('<rect class="fill-grid" x="' + f(x0) + '" y="20" width="' + f(x1 - x0) + '" height="' + f(top - 20) +
      '"/>');
    out.push(ln("axis", x0, bot, x1, bot), ln("axis", x0, top, x1, top));
    // the evanescent field: a profile e^(-kappa z) across the gap, drawn to the right of the point it starts at
    var pts = [[ox, bot]], k, n = 24, a = 30;
    for (k = 0; k <= n; k++) {
      var z = d * k / n, y = bot - g * k / n;
      pts.push([ox + a * Math.exp(-m.kappa * z), y]);
    }
    pts.push([ox, top]);
    out.push(poly("fill-a", pts, ' style="fill-opacity:.3"'));
    // the beams, as bright as R and T for equal parts of s and p light
    var T = (m.Ts + m.Tp) / 2, op = function (x) { return ' style="stroke-opacity:' + f(Math.max(0, Math.min(1, x))) + '"'; };
    out.push(ln("path", ox - Ld * s, bot + Ld * c, ox, bot));
    out.push(ln("path", ox, bot, ox + Ld * s, bot + Ld * c, op(1 - T)));
    out.push(ln("path", ox, top, ox + Lu * s, top - Lu * c, op(T)));
    out.push(ln("ref", ox, bot, ox, bot + 40));
    // the labels
    out.push(tx("lab", x0 + 4, 209, w.glass + ", " + it("n") + " = " + t.num(N, 5), "start"));
    out.push(tx("lab", ox + Ld * s - 6, bot + Ld * c + 12, w.refl, "end"));
    out.push(tx("lab", ox + Lu * s - 6, top - Lu * c - 6, w.tran, "end"));
    out.push(tx("lab", x0, 12, "(a) " + sym("θ", "1") + " = " + t.num(th, 1) + "°,  " + it("d") + " = " + t.num(d, 0) +
      " " + w.nm, "start"));
    return out.join("");
  }

  // (b) T_s and T_p against d at the angle th
  function plot(th, d, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], k, n = 200;
    function X(q) { return x0 + (x1 - x0) * q / 1000; }
    function Y(y) { return PB - (PB - PT) * y; }
    [0, 0.25, 0.5, 0.75, 1].forEach(function (y) {
      if (y > 0) out.push(ln("grid", x0, Y(y), x1, Y(y)));
      out.push(tx("num", x0 - 4, Y(y) + 3.5, t.num(y, y === 0 || y === 1 ? 0 : 2), "end"));
    });
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT));
    for (k = 0; k <= 1000; k += 250) {
      out.push(ln("tick", X(k), PB, X(k), PB - 4), tx("num", X(k), PB + 13, String(k)));
    }
    out.push(tx("lab", (x0 + x1) / 2 - 16, PB + 28, it("d") + " (" + w.nm + ")", "start"));
    out.push(tx("lab", x0 - 34, 14, "(b) " + it("T")));
    var cs = [["s", "path", "lab a"], ["p", "line", "lab"]], ends = [];
    cs.forEach(function (c) {
      var line = [];
      for (k = 0; k <= n; k++) {
        var q = 1000 * k / n;
        line.push(f(X(q)) + "," + f(Y(trans(q, th, c[0]))));
      }
      out.push('<polyline class="' + c[1] + '" points="' + line.join(" ") + '"/>');
    });
    out.push(ln("ref", X(d), Math.min(Y(m.Ts), Y(m.Tp)), X(d), PB));
    out.push('<circle class="dot-a" cx="' + f(X(d)) + '" cy="' + f(Y(m.Ts)) + '" r="2.6"/>');
    out.push('<circle class="dot" cx="' + f(X(d)) + '" cy="' + f(Y(m.Tp)) + '" r="2.6"/>');
    // the names of the curves in a key at the top right, where both curves are always low (T < 0.3 there
    // for every angle of the slider), and the dashed line at d stops at the higher dot, below the key
    out.push(ln("path", 330, 46, 346, 46), tx("lab a", 350, 50, sym("T", "s"), "start"));
    out.push(ln("line", 330, 62, 346, 62), tx("lab", 350, 66, sym("T", "p"), "start"));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = Math.max(42, Math.min(80, v.th)), d = Math.max(0, Math.min(1000, v.d));
      var ka = kappa(th), Ts = trans(d, th, "s"), Tp = trans(d, th, "p");
      var say = d < 0.5 ? "touch" : Ts >= 0.001 ? "cross" : "gone";
      return { kappa: ka, kinv: 1 / ka, Ts: Ts, Tp: Tp, Rs: 1 - Ts, Rp: 1 - Tp, say: say };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en;
      var th = Math.max(42, Math.min(80, v.th)), d = Math.max(0, Math.min(1000, v.d));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + blocks(th, d, m, t, w) +
        plot(th, d, m, t, w);
    },
  };
})());
