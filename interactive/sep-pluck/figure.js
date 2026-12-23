/* F4, chapter 7, fig:sep-energy. The share of the energy in each mode of a plucked string. A string of length L
   is pulled aside at d and let go from rest. Mode n then holds the share sin^2(n pi d/L)/n^2 divided by
   pi^2 (d/L)(1 - d/L)/2 of the work of the pluck, and its amplitude goes as sin(n pi d/L)/n^2. The reader sets d/L
   from 0.02 to 0.5. (a) The shape of the pluck, a triangle with its corner at d. (b) The shares of the modes 1 to 12 in
   per cent (accent bars), with the shares of a pluck at the middle as dots for comparison, 0 to 100 %.
   Computed from the formula, not simulated. At the start, d = 0.2 L, the figure is the still picture
   figs/F4/f4-07-energy.py: 43.76 % in mode 1, none in modes 5 and 10, and A3/A1 = 0.17978. */
phbFigure("sep-pluck", (function () {
  var W = 400, H = 240, NM = 12;
  var AX0 = 30, AX1 = 140, AY = 150, AH = 70;                       // (a)
  var BX0 = 200, BX1 = 388, BT = 30, BB = 200;                      // (b)

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function clamp(x) { return Math.max(0.02, Math.min(0.5, Number(x) || 0.02)); }
  function share(n, d) {
    var s = Math.sin(n * Math.PI * d);
    return s * s / (n * n) / (Math.PI * Math.PI * d * (1 - d) / 2);
  }
  function QX(n) { return BX0 + (BX1 - BX0) * (n - 0.3) / (NM + 0.4); }
  function QY(p) { return BB - (BB - BT) * p / 100; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = clamp(v.d), n, gone = 0, nd;
      for (n = 2; n <= NM; n++) {
        nd = n * d;
        if (Math.abs(nd - Math.round(nd)) < 1e-9) { gone = gone || n; }
      }
      return { s1: 100 * share(1, d), s3: 100 * share(3, d),
               ratio: Math.sin(3 * Math.PI * d) / (9 * Math.sin(Math.PI * d)), gone: gone,
               say: gone ? "node" : "spread" };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var d = clamp(v.d), n, p, xc = AX0 + (AX1 - AX0) * d;
      // (a) the pluck
      out.push(ln("ref", AX0, AY, AX1, AY));
      out.push('<polyline class="path" points="' + f(AX0) + "," + f(AY) + " " + f(xc) + "," + f(AY - AH) + " " +
        f(AX1) + "," + f(AY) + '"/>');
      out.push(ln("tick", xc, AY, xc, AY - AH));
      out.push('<circle class="dot" cx="' + f(AX0) + '" cy="' + f(AY) + '" r="2.5"/>');
      out.push('<circle class="dot" cx="' + f(AX1) + '" cy="' + f(AY) + '" r="2.5"/>');
      out.push(tx("lab", xc, AY + 15, it("d")), tx("lab", AX1, AY + 15, it("L")));
      out.push(tx("lab a", (AX0 + AX1) / 2, AY + 40, it("d") + "/" + it("L") + " = " + tr.num(d, 2)));
      // (b) the shares
      [20, 40, 60, 80, 100].forEach(function (q) {
        out.push(ln("grid", QX(0.3), QY(q), QX(NM + 0.7), QY(q)), tx("num", QX(0.3) - 4, QY(q) + 3.5, String(q), "end"));
      });
      out.push(tx("num", QX(0.3) - 4, QY(0) + 3.5, "0", "end"));
      out.push(ln("axis", QX(0.3), BB, QX(NM + 0.7), BB), ln("axis", QX(0.3), BB, QX(0.3), BT));
      for (n = 1; n <= NM; n++) {
        p = 100 * share(n, d);
        out.push('<polygon class="fill-a" points="' + f(QX(n - 0.3)) + "," + f(BB) + " " + f(QX(n + 0.3)) + "," + f(BB) +
          " " + f(QX(n + 0.3)) + "," + f(QY(p)) + " " + f(QX(n - 0.3)) + "," + f(QY(p)) + '"/>');
        out.push('<circle class="dot" cx="' + f(QX(n)) + '" cy="' + f(QY(100 * share(n, 0.5))) + '" r="2.5"/>');
        if (n === 1 || n % 2 === 0) { out.push(tx("num", QX(n), BB + 13, String(n))); }
      }
      out.push(tx("lab", QX(NM + 0.7), BB + 27, it("n"), "end"));
      out.push(tx("lab", QX(0.3) + 6, BT - 6, it("E") + '<tspan class="sub" dy="3">' + it("n") + '</tspan><tspan dy="-3">/' +
        it("E") + " (%)</tspan>", "start"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      return out.join("");
    },
  };
})());
