/* F2, chapter 1, fig:msr-planck-values. The eight values of planck-2017 as rows, as figs/F2/f2-01-planck-values.py:
   the difference from the fixed h in parts in 10^9 on a scale from -200 to 150 at 0.8 px a part, a filled dot for a
   Kibble balance and an open dot for a silicon sphere, each with a bar of s times its standard uncertainty. A bar
   that runs past the scale stops at its edge with no cap. Under the rows: the weighted mean with its bar, then the
   pairs whose difference is more than 2 times its standard uncertainty. At s = 1 the rows are the still picture. */
phbFigure("planck-values", (function () {
  var H0 = 6.62607015;                         // the fixed h, in units of 1e-34 J s
  var DATA = [                                 // name, h (1e-34 J s), u (J s), 1 for a Kibble balance
    ["NIST-15", 6.62606936, 3.8e-41, 1], ["NRC-17", 6.626070133, 6.0e-42, 1], ["NIST-17", 6.626069934, 8.8e-42, 1],
    ["LNE-17", 6.6260704, 3.8e-41, 1], ["IAC-11", 6.6260699409, 1.98e-41, 0], ["IAC-15", 6.626070216, 1.32e-41, 0],
    ["IAC-17", 6.6260704075, 7.70e-42, 0], ["NMIJ-17", 6.626070128, 1.65e-41, 0]];
  // the difference from the fixed h and the standard uncertainty, both relative, in parts in 10^9
  var X = DATA.map(function (r) { return (r[1] - H0) / H0 * 1e9; });
  var U = DATA.map(function (r) { return r[2] / (H0 * 1e-34) * 1e9; });
  // the 28 pairs with the ratio |d|/u(d) of the unscaled values, all eight taken as independent
  var PAIRS = [];
  for (var i = 0; i < 8; i++) {
    for (var j = i + 1; j < 8; j++) {
      PAIRS.push([i, j, Math.abs(X[i] - X[j]) / Math.sqrt(U[i] * U[i] + U[j] * U[j])]);
    }
  }
  var TOP = PAIRS.reduce(function (a, p) { return Math.max(a, p[2]); }, 0);
  var SW = 0, SWX = 0;
  for (i = 0; i < 8; i++) { SW += 1 / (U[i] * U[i]); SWX += X[i] / (U[i] * U[i]); }
  var MEAN = SWX / SW, UMEAN = 1 / Math.sqrt(SW), CHI2 = 0;
  for (i = 0; i < 8; i++) { CHI2 += Math.pow((X[i] - MEAN) / U[i], 2); }

  var W = 360, LO = -200, HI = 150, S = 0.8, XL = 72, Y0 = 42, DY = 18;
  var YM = Y0 + 8 * DY + 8, YA = YM + 16, H = YA + 78;
  function f(x) { return Number(x).toFixed(2); }
  function px(x) { return XL + (x - LO) * S; }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // a bar from x - h to x + h at y, cut at the edges of the scale; a cut end has no cap
  function bar(c, x, h, y) {
    var a = Math.max(LO, x - h), b = Math.min(HI, x + h), out = ln(c, px(a), y, px(b), y);
    if (a === x - h) out += ln(c, px(a), y - 3.5, px(a), y + 3.5);
    if (b === x + h) out += ln(c, px(b), y - 3.5, px(b), y + 3.5);
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = PAIRS.filter(function (p) { return p[2] > 2 * v.s; }).length;
      return { s: v.s, n: n, dm: MEAN, um: v.s * UMEAN, rb: Math.sqrt(CHI2 / 7) / v.s, top: TOP / v.s,
        say: n > 0 ? "conflict" : "agree" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the grid every 50 parts, the axis with its numbers every 100, and the line of the fixed h at zero
      for (var k = LO; k <= HI; k += 50) {
        out.push(ln("grid", px(k), Y0 - 12, px(k), YA));
        out.push(ln("tick", px(k), YA, px(k), YA + (k % 100 === 0 ? 4 : 2.5)));
        if (k % 100 === 0) out.push(tx("num", px(k), YA + 15, t.num(k, 0)));
      }
      out.push(ln("axis", px(LO), YA, px(HI), YA), ln("ref", px(0), Y0 - 12, px(0), YA));
      out.push(tx("num", (px(LO) + px(HI)) / 2, YA + 29, vi ? "hiệu so với " + it("h") + " cố định (phần 10⁹)"
        : "difference from the fixed " + it("h") + " (parts in 10⁹)"));
      // the eight values
      DATA.forEach(function (r, i) {
        var y = Y0 + i * DY;
        out.push(tx("lab", XL - 8, y + 4, r[0], "end"), bar("line", X[i], v.s * U[i], y));
        out.push('<circle class="' + (r[3] ? "dot" : "body") + '" cx="' + f(px(X[i])) + '" cy="' + y + '" r="3.2"/>');
      });
      // the weighted mean
      out.push(tx("lab a", XL - 8, YM + 4, vi ? "trung bình" : "mean", "end"), bar("path", m.dm, m.um, YM));
      out.push('<circle class="dot-a" cx="' + f(px(m.dm)) + '" cy="' + YM + '" r="3.2"/>');
      // the legend, the factor and the pairs above 2
      out.push(tx("num", 8, 14, vi ? "đặc: cân Kibble; rỗng: quả cầu silic" : "filled: Kibble balance; open: silicon sphere",
        "start"));
      out.push(tx("lab a", W - 8, 14, (vi ? "độ bất định × " : "uncertainties × ") + t.num(v.s, 1), "end"));
      var hit = PAIRS.filter(function (p) { return p[2] > 2 * v.s; }).map(function (p) {
        return DATA[p[0]][0] + "/" + DATA[p[1]][0] + " " + t.num(p[2] / v.s, 2);
      });
      var head = vi ? "Các cặp có |" + it("d") + "|/" + it("u") + "(" + it("d") + ") &gt; 2: " + (hit.length ? "" : "không có")
        : "Pairs with |" + it("d") + "|/" + it("u") + "(" + it("d") + ") &gt; 2: " + (hit.length ? "" : "none");
      out.push(tx("num", 8, YA + 47, head, "start"));
      for (k = 0; k < hit.length; k += 3) {
        out.push(tx("num", 8, YA + 61 + 13 * (k / 3), hit.slice(k, k + 3).join(";  "), "start"));
      }
      return out.join("");
    },
  };
})());
