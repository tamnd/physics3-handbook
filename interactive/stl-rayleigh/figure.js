/* F4, chapter 8, fig:stl-rayleigh. The Rayleigh quotient of the hanging chain for the trials Y = (1 - u)(1 + a u),
   u = x/L from the lower end. The reader sets a from -1 to 2. In units of 1/L, R = int u Y'^2 du / int Y^2 du in
   closed form: with b = a - 1 and c = -a, the top is b^2/2 + 4bc/3 + c^2 and the bottom 1 + b + (b^2 + 2c)/3 +
   bc/2 + c^2/5. The first mode is S(1.4458 u), S(z) = sum (-z)^k/(k!)^2, and lam1 L = 1.44580 (Chapter 8,
   section 1). (a) The first mode (accent) and the trial (dashed), the height up the page. (b) RL against a from -1
   to 2 (line), the level 1.4458 (dashed), and the trial (dot). The frequency is for a chain 80 cm long with
   g = 9.81 m/s^2. Computed from the formula, not simulated. At the start, a = 0, the figure is the still picture
   figs/F4/f4-08-rayleigh.py: RL = 1.5 and 0.6826 Hz. */
phbFigure("stl-rayleigh", (function () {
  var W = 400, H = 240, LAM1 = 1.4457964907831, G = 9.81, LEN = 0.8;
  var AX0 = 46, AX1 = 170, AT = 30, AB = 200;                  // (a) Y from 0 to 1.2
  var BX0 = 226, BX1 = 388, BT = 30, BB = 200, R0 = 1.4, R1 = 2.35;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function geta(v) { var a = Number(v.a); return clamp(isNaN(a) ? 0 : a, -1, 2); }
  function quotient(a) {
    var b = a - 1, c = -a;
    return (b * b / 2 + 4 * b * c / 3 + c * c) / (1 + b + (b * b + 2 * c) / 3 + b * c / 2 + c * c / 5);
  }
  function S(z) {
    var t = 1, s = 1, k;
    for (k = 1; k < 40; k++) { t = t * (-z) / (k * k); s += t; }
    return s;
  }
  function PX(y) { return AX0 + (AX1 - AX0) * y / 1.2; }
  function PY(u) { return AB - (AB - AT) * u; }
  function QX(a) { return BX0 + (BX1 - BX0) * (a + 1) / 3; }
  function QY(r) { return BB - (BB - BT) * (clamp(r, R0, R1) - R0) / (R1 - R0); }
  function poly(c, fn, n) {
    var pts = [], k, u;
    for (k = 0; k <= n; k++) { u = k / n; pts.push(f(PX(fn(u))) + "," + f(PY(u))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = geta(v), r = quotient(a), excess = 100 * (r / LAM1 - 1), say;
      if (excess < 0.1) { say = "best"; }
      else if (excess < 5) { say = "good"; }
      else { say = "poor"; }
      return { r: r, freq: Math.sqrt(G * r / LEN) / (2 * Math.PI), excess: excess, say: say };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = geta(v), pts = [], k, q;
      // (a) the shapes
      out.push(ln("axis", AX0, AB, AX1 + 6, AB), ln("axis", AX0, AB, AX0, AT - 6));
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("tick", PX(y), AB, PX(y), AB - 4), tx("num", PX(y), AB + 13, tr.num(y, y === 0.5 ? 1 : 0)));
      });
      [0, 0.5, 1].forEach(function (u) {
        out.push(ln("tick", AX0, PY(u), AX0 + 4, PY(u)), tx("num", AX0 - 4, PY(u) + 3.5, tr.num(u, u === 0.5 ? 1 : 0), "end"));
      });
      out.push(poly("path", function (u) { return S(LAM1 * u); }, 120));
      out.push(poly("alt", function (u) { return (1 - u) * (1 + a * u); }, 120));
      out.push(tx("lab", AX1 + 6, AB + 27, it("Y"), "end"), tx("num", AX0 + 6, AT - 10, it("x") + "/" + it("L"), "start"));
      // (b) the quotient
      out.push(ln("axis", BX0, BB, BX1 + 6, BB), ln("axis", BX0, BB, BX0, BT - 6));
      [-1, 0, 1, 2].forEach(function (x) {
        out.push(ln("tick", QX(x), BB, QX(x), BB - 4), tx("num", QX(x), BB + 13, minus(String(x))));
      });
      [1.5, 2.0].forEach(function (r) {
        out.push(ln("tick", BX0, QY(r), BX0 + 4, QY(r)), tx("num", BX0 - 4, QY(r) + 3.5, tr.num(r, 1), "end"));
      });
      out.push(ln("ref", BX0, QY(LAM1), BX1, QY(LAM1)));
      for (k = 0; k <= 150; k++) { q = -1 + 3 * k / 150; pts.push(f(QX(q)) + "," + f(QY(quotient(q)))); }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(QX(a)) + '" cy="' + f(QY(m.r)) + '" r="3.5"/>');
      out.push(tx("lab", BX1 + 6, BB + 27, it("a"), "end"), tx("lab", BX0 + 6, BT - 10, it("RL"), "start"));
      out.push(tx("num", BX1, QY(LAM1) + 13, tr.num(LAM1, 4), "end"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", BX1, 14, it("a") + " = " + minus(tr.num(a, 2)), "end"));
      return out.join("");
    },
  };
})());
