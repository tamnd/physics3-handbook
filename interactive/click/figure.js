/* F4, chapter 4, fig:dlt-click. A tap of the impulse J = 0.010 N s shaped as half a sine of the length tau, with the
   peak pi J/(2 tau), and the size of its spectrum |F~(nu)| = J |pi^2 cos(x/2)/(pi^2 - x^2)| with x = 2 pi nu tau, in
   mN s against nu from 0 to 5 kHz. The dashed lines are J = 10 mN s and 880 Hz, the note of the glass; the dot is the
   spectrum at 880 Hz. The muted curves are the tap of 1.0 ms, the longest of the still picture
   figs/F4/f4-04-click.py. */
phbFigure("click", (function () {
  var W = 400, H = 220, J = 0.010, NU0 = 880;
  var AX0 = 40, AX1 = 190, BX0 = 240, BX1 = 392, Y0 = 186, Y1 = 22;
  var AT0 = -0.1, AT1 = 1.6, AF1 = 170, BN1 = 5, BS1 = 11;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function AX(t) { return AX0 + (AX1 - AX0) * (t - AT0) / (AT1 - AT0); }
  function AY(F) { return Y0 - (Y0 - Y1) * F / AF1; }
  function BX(nu) { return BX0 + (BX1 - BX0) * nu / BN1; }
  function BY(s) { return Y0 - (Y0 - Y1) * s / BS1; }
  // the size of the spectrum over J, nu in Hz and tau in s
  function spec(nu, tau) {
    var x = 2 * Math.PI * nu * tau, den = Math.PI * Math.PI - x * x;
    return Math.abs(den) < 1e-9 ? Math.PI / 4 : Math.abs(Math.PI * Math.PI * Math.cos(x / 2) / den);
  }
  function curves(tms) {
    var tau = tms * 1e-3, f0 = Math.PI * J / (2 * tau), a = [], b = [], i, tt, nu;
    a.push([AX(AT0), AY(0)], [AX(0), AY(0)]);
    for (i = 0; i <= 120; i++) { tt = tms * i / 120; a.push([AX(tt), AY(f0 * Math.sin(Math.PI * i / 120))]); }
    a.push([AX(AT1), AY(0)]);
    for (i = 0; i <= 250; i++) { nu = BN1 * i / 250; b.push([BX(nu), BY(1000 * J * spec(1000 * nu, tau))]); }
    return { a: a, b: b };
  }
  var REF = curves(1.0);

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tms = Math.max(0.1, Math.min(1.5, v.tau)), r = spec(NU0, tms * 1e-3);
      return { tau: tms, peak: Math.PI * J / (2 * tms * 1e-3), ratio: r, s880: 1000 * J * r,
               say: r >= 0.9 ? "click" : "push" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var c = curves(m.tau);
      // panel (a): the force of the tap
      out.push(ln("axis", AX0, Y0, AX1, Y0), ln("axis", AX0, Y0, AX0, Y1 - 6));
      [0, 0.5, 1, 1.5].forEach(function (k) {
        out.push(ln("tick", AX(k), Y0, AX(k), Y0 + 4), tx("num", AX(k), Y0 + 14, t.num(k, k % 1 ? 1 : 0)));
      });
      [0, 50, 100, 150].forEach(function (k) {
        out.push(ln("tick", AX0 - 4, AY(k), AX0, AY(k)), tx("num", AX0 - 6, AY(k) + 3, t.num(k, 0), "end"));
      });
      out.push(poly("muted", REF.a), poly("path", c.a));
      out.push(tx("lab", AX0 + 6, Y1 - 4, it("F") + ", N", "start"));
      out.push(tx("num", AX1, Y0 + 28, it("t") + ", ms", "end"));
      // panel (b): the size of the spectrum
      out.push(ln("ref", BX0, BY(10), BX1, BY(10)), ln("ref", BX(0.88), Y0, BX(0.88), Y1));
      out.push(ln("axis", BX0, Y0, BX1, Y0), ln("axis", BX0, Y0, BX0, Y1 - 6));
      [0, 1, 2, 3, 4, 5].forEach(function (k) {
        out.push(ln("tick", BX(k), Y0, BX(k), Y0 + 4), tx("num", BX(k), Y0 + 14, t.num(k, 0)));
      });
      [0, 5, 10].forEach(function (k) {
        out.push(ln("tick", BX0 - 4, BY(k), BX0, BY(k)), tx("num", BX0 - 6, BY(k) + 3, t.num(k, 0), "end"));
      });
      out.push(poly("muted", REF.b), poly("path", c.b));
      out.push('<circle class="dot-a" cx="' + f(BX(0.88)) + '" cy="' + f(BY(m.s880)) + '" r="3.5"/>');
      out.push(tx("lab", BX0 + 6, Y1 - 4, "|" + it("F̃") + "|, mN s", "start"));
      out.push(tx("num", BX1, Y0 + 28, it("ν") + ", kHz", "end"));
      out.push(tx("lab a", AX1, Y1 + 10, it("τ") + " = " + t.num(m.tau, 2) + " ms", "end"));
      out.push(tx("num", BX(0.88) + 4, Y1 + 8, "880 Hz", "start"));
      return out.join("");
    },
  };
})());
