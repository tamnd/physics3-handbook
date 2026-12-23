/* F4, chapter 2, fig:ctr-kk-lorentz. The real part from the imaginary part, for one absorption band. The band is the
   line of the model medium, chi = wp^2/(w0^2 - w^2 + 2 i g w) = chi' - i chi'', and the reader sets its centre w0,
   its width g and its strength wp. The frequencies are in units of the centre of the still picture, so at the start,
   w0 = 1, g = 0.05 and wp = 0.6, the figure is figs/F4/f4-02-kk-lorentz.py. (a) chi'' (accent) and chi' (ink) against
   the frequency; the vertical scale grows with the peak. The dots at 0.25, 0.5, 0.75, 0.9, 1.1, 1.25, 1.5, 2 and 2.5
   are chi' computed from chi'' only, by the principal value of eq:ctr-kk-even:
   chi'(w) = (2/pi) int_0^inf (u chi''(u) - w chi''(w))/(u^2 - w^2) du, where the subtracted term integrates to zero
   and takes the pole at u = w out. The integral runs in the variable s, u = w0 + g sinh s, which packs the points
   into the band, by Simpson's rule on 2400 steps up to u = 10^4, and the rest of the subtracted term is added in
   closed form. At w = 0 the same sum gives the static value chi'(0), which must be wp^2/w0^2. (b) The index
   n = Re sqrt(1 + chi) (ink) and the narrow-line estimate sqrt(1 + wp^2/(w0^2 - w^2)) (dashed, cut where it is not
   real or leaves the plot); the dots mark w = 0.5 and 2, n = 1.215750 and 0.938376 at the start. */
phbFigure("kramers-kronig", (function () {
  var W = 400, H = 330;
  var X0 = 40, X1 = 386, AT = 22, AB = 172, BT = 206, BB = 296, UMAX = 2.5;
  var DOTS = [0.25, 0.5, 0.75, 0.9, 1.1, 1.25, 1.5, 2, 2.5], TOP = 1e4, NS = 2400;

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
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function PX(u) { return X0 + (X1 - X0) * u / UMAX; }
  // chi' and chi'' of the band
  function chi(u, v) {
    var a = v.c * v.c - u * u, b = 2 * v.w * u, d = a * a + b * b, p = v.s * v.s;
    return [p * a / d, p * b / d];
  }
  function index(c) {                                         // Re sqrt(1 + chi' - i chi'')
    var a = 1 + c[0], r = Math.hypot(a, c[1]);
    return Math.sqrt((r + a) / 2);
  }
  // chi'(w) from chi'' only: the subtracted principal value integral, by Simpson's rule in s
  function kk(w, v) {
    var k0 = chi(w, v)[1], lo = Math.asinh(-v.c / v.w), hi = Math.asinh((TOP - v.c) / v.w), h = (hi - lo) / NS;
    var sum = 0, k;
    function g(s) {
      var u = v.c + v.w * Math.sinh(s), q = u * u - w * w;
      if (Math.abs(q) < 1e-9) { u += 1e-6; q = u * u - w * w; }
      return (u * chi(u, v)[1] - w * k0) / q * v.w * Math.cosh(s);
    }
    for (k = 0; k <= NS; k++) sum += (k === 0 || k === NS ? 1 : k % 2 ? 4 : 2) * g(lo + k * h);
    var tail = w > 0 ? -k0 / 2 * Math.log((TOP + w) / (TOP - w)) : 0;
    return 2 / Math.PI * (sum * h / 3 + tail);
  }
  function grid(v) {
    var us = [], k, u;
    for (k = 0; k <= 300; k++) us.push(UMAX * k / 300);
    for (k = 0; k <= 200; k++) {
      u = v.c + 8 * v.w * (k / 100 - 1);
      if (u > 0 && u < UMAX) us.push(u);
    }
    return us.sort(function (a, b) { return a - b; });
  }
  function ticks(span) { return span > 25 ? 10 : span > 10 ? 5 : span > 4 ? 2 : span > 2.5 ? 1 : 0.5; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c0 = v.s * v.s / (v.c * v.c);
      return { chi0: c0, kk0: kk(0, v), n0: Math.sqrt(1 + c0), na: index(chi(0.5, v)), nb: index(chi(2, v)),
               say: v.w < 0.1 * v.c ? "narrow" : "broad" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var us = grid(v), cs = us.map(function (u) { return chi(u, v); }), ns = cs.map(index);
      var hi = 0, lo = 0, nhi = 0;
      cs.forEach(function (c) { hi = Math.max(hi, c[0], c[1]); lo = Math.min(lo, c[0]); });
      ns.forEach(function (n) { nhi = Math.max(nhi, n); });
      // (a) chi'' and chi', and chi' from chi'' at the dots
      var yhi = Math.max(4.4, 1.05 * hi), ylo = Math.min(-2.2, 1.1 * lo), st = ticks(yhi - ylo);
      function AY(y) { return AB - (AB - AT) * (y - ylo) / (yhi - ylo); }
      for (k = Math.ceil(ylo / st); k * st <= yhi; k++) {
        if (k) out.push(ln("grid", PX(0), AY(k * st), PX(UMAX), AY(k * st)));
        out.push(tx("num", X0 - 4, AY(k * st) + 3.5, k < 0 ? "−" + t.num(-k * st, 0) : t.num(k * st, 0), "end"));
      }
      out.push(ln("tick", PX(0), AY(0), PX(UMAX), AY(0)));
      out.push(ln("axis", PX(0), AB, PX(UMAX), AB), ln("axis", PX(0), AB, PX(0), AT));
      var p1 = [], p2 = [];
      us.forEach(function (u, i) {
        p1.push(f(PX(u)) + "," + f(AY(cs[i][0])));
        p2.push(f(PX(u)) + "," + f(AY(cs[i][1])));
      });
      out.push(poly("line", p1), poly("path", p2));
      DOTS.forEach(function (u) { out.push(dot("dot", PX(u), AY(kk(u, v)), 2.4)); });
      out.push(tx("lab", PX(UMAX), AT + 6, it("χ") + "′", "end"));
      out.push(tx("lab a", PX(UMAX), AT + 21, it("χ") + "″", "end"));
      // (b) the index and the narrow-line estimate
      var nt = Math.max(2.2, 1.05 * nhi), ns2 = nt > 6 ? 2 : nt > 3 ? 1 : 0.5;
      function BY(n) { return BB - (BB - BT) * n / nt; }
      for (k = 1; k * ns2 <= nt; k++) {
        out.push(ln("grid", PX(0), BY(k * ns2), PX(UMAX), BY(k * ns2)));
        out.push(tx("num", X0 - 4, BY(k * ns2) + 3.5, t.num(k * ns2, ns2 < 1 ? 1 : 0), "end"));
      }
      out.push(tx("num", X0 - 4, BB + 3.5, "0", "end"));
      out.push(ln("axis", PX(0), BB, PX(UMAX), BB), ln("axis", PX(0), BB, PX(0), BT));
      var est = [], run = [];
      us.forEach(function (u) {
        var q = 1 + v.s * v.s / (v.c * v.c - u * u);
        if (isFinite(q) && q > 0 && Math.sqrt(q) <= nt) run.push(f(PX(u)) + "," + f(BY(Math.sqrt(q))));
        else { if (run.length > 1) est.push(poly("ref", run)); run = []; }
      });
      if (run.length > 1) est.push(poly("ref", run));
      out.push(est.join(""), poly("line", us.map(function (u, i) { return f(PX(u)) + "," + f(BY(ns[i])); })));
      out.push(dot("dot-a", PX(0.5), BY(m.na), 3), dot("dot-a", PX(2), BY(m.nb), 3));
      out.push(tx("lab", PX(0) + 6, BT - 4, it("n"), "start"));
      for (k = 0; k <= 5; k++) out.push(tx("num", PX(k / 2), BB + 12, t.num(k / 2, k % 2 ? 1 : 0)));
      out.push(tx("lab", PX(UMAX), BB + 26, it("ω"), "end"));
      out.push(ln("ref", PX(v.c), AB, PX(v.c), AB + 5), tx("num a", PX(v.c), AB + 14, it("ω") + sb("0")));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", 8, BT - 6, "(b)", "start"));
      return out.join("");
    },
  };
})());
