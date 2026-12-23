/* F4, chapter 3, fig:ftr-gauss-widths. A Gaussian pulse e^(-t^2/2 sigma^2) with the sigma that the reader sets (accent)
   and its transform divided by sqrt(2 pi) t_1, sigma e^(-sigma^2 omega^2/2), next to the fixed pulses and spectra for
   sigma = 1 (ink) and sigma = 2 (dashed), in units of a time t_1. Below each axis, a bar per curve in its own style
   marks +-Delta t = +-sigma/sqrt 2 and +-Delta omega = +-1/(sigma sqrt 2), so Delta t Delta omega = 1/2 for every
   sigma. At the start, sigma = 0.5, the figure is the still picture figs/F4/f4-03-gauss-widths.py. Computed from a
   formula, not simulated. */
phbFigure("width", (function () {
  var W = 400, H = 220, N = 200;
  var AX0 = 32, AX1 = 176, BX0 = 230, BX1 = 374, YT = 22, YB = 190;
  var AY = [-0.8, 1.15], BY = [-1.6, 3.2];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function frame(x0, x1, yr) {
    return {
      x: function (x) { return x0 + (x1 - x0) * (x + 5) / 10; },
      y: function (y) { return YB - (YB - YT) * (y - yr[0]) / (yr[1] - yr[0]); },
    };
  }
  var A = frame(AX0, AX1, AY), B = frame(BX0, BX1, BY);
  function pulse(s, x) { return Math.exp(-x * x / (2 * s * s)); }
  function spec(s, x) { return s * Math.exp(-s * s * x * x / 2); }
  function sig(v) { return Math.max(0.25, Math.min(3, v.sigma)); }
  function axes(F, yt, name, t) {
    var out = [ln("axis", F.x(-5), F.y(0), F.x(5), F.y(0)), ln("axis", F.x(-5), F.y(0), F.x(-5), YT - 4)];
    [-4, -2, 0, 2, 4].forEach(function (k) {
      out.push(ln("tick", F.x(k), F.y(0), F.x(k), F.y(0) + 4), tx("num", F.x(k), F.y(0) + 13, t.num(k, 0)));
    });
    yt.forEach(function (k) {
      out.push(ln("tick", F.x(-5) - 3, F.y(k), F.x(-5), F.y(k)));
      out.push(tx("num", F.x(-5) - 5, F.y(k) + 3, t.num(k, k % 1 ? 1 : 0), "end"));
    });
    out.push(tx("num", F.x(5) + 4, F.y(0) + 4, name, "start"));
    return out;
  }
  function curve(F, c, g, s) {
    var pts = [], i, x;
    for (i = 0; i <= N; i++) {
      x = -5 + 10 * i / N;
      pts.push([F.x(x), F.y(g(s, x))]);
    }
    return poly(c, pts);
  }
  function bar(F, c, w, y) {
    return ln(c, F.x(Math.max(-5, -w)), F.y(y), F.x(Math.min(5, w)), F.y(y));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = sig(v), dt = s / Math.SQRT2, dw = 1 / (s * Math.SQRT2);
      return { sigma: s, dt: dt, dw: dw, product: dt * dw, say: s < 0.7 ? "short" : s > 1.4 ? "long" : "mid" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = m.sigma;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var ref = [[1, "line"], [2, "alt"]];
      out = out.concat(axes(A, [0.5, 1], it("t") + "/" + it("t") + sub("1"), t));
      out = out.concat(axes(B, [1, 2, 3], it("ω") + it("t") + sub("1"), t));
      ref.forEach(function (r, k) {
        out.push(curve(A, r[1], pulse, r[0]), curve(B, r[1], spec, r[0]));
        out.push(bar(A, r[1], r[0] / Math.SQRT2, -0.43 - 0.18 * k));
        out.push(bar(B, r[1], 1 / (r[0] * Math.SQRT2), -0.86 - 0.36 * k));
      });
      out.push(curve(A, "path", pulse, s), curve(B, "path", spec, s));
      out.push(bar(A, "path", m.dt, -0.25), bar(B, "path", m.dw, -0.5));
      out.push(tx("lab", A.x(0), YB + 16, vi ? "các xung" : "the pulses"));
      out.push(tx("lab", B.x(0), YB + 16, vi ? "biến đổi của chúng" : "their transforms"));
      out.push(tx("lab a", B.x(5), YT + 4, it("σ") + " = " + t.num(s, 2) + it("t") + sub("1"), "end"));
      out.push(tx("lab a", A.x(5), YT + 4, "Δ" + it("t") + " Δ" + it("ω") + " = " + t.num(m.product, 2), "end"));
      return out.join("");
    },
  };
})());
