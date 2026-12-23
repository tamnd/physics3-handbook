/* E1, chapter 8, fig:bsv-solenoid-axis. (a) The coil, to scale: radius R, length L, with 2 turns for each R of length,
   so the turns per metre n stay the same while the reader stretches it. (b) The field on the axis in units of
   mu0 n I against z/L, B = (cos beta_1 + cos beta_2)/2, as solenoid_axis in figs/E1/_e1_08.py, with the curves of
   figs/E1/e1-08-solenoid-axis.py for L = R, 4R and 20R in grey, the dashed lines at 1 and 1/2 and the dotted lines at
   the ends, z = +-L/2. The live curve for the L of the slider is in the accent colour; at the start, L = 4R, it lies
   on the grey curve for 4R and the figure is the still picture. The readout: L/sqrt(L^2 + 4R^2) at the centre,
   L/(2 sqrt(L^2 + R^2)) at an end, and the centre field for n = 1000 turns per metre and I = 2.0 A of ex:bsv-solenoid,
   with mu0 = 1.25663706127e-6 N/A^2. */
phbFigure("loop-solenoid", (function () {
  var MU0 = 1.25663706127e-6, NI = 1000 * 2.0;
  var W = 484, H = 196, GX0 = 262, GX1 = 442, GY0 = 156, GH = 108;
  var CX = 112, CY = 86, BOX = 170, RMAX = 32;

  function GX(u) { return GX0 + (GX1 - GX0) * (u + 1) / 2; }
  function GY(b) { return GY0 - GH * b; }
  function axis(z, L) { var u = z + L / 2, v = L / 2 - z; return 0.5 * (v / Math.sqrt(v * v + 1) + u / Math.sqrt(u * u + 1)); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function pl(c, pts, extra) {
    return '<polyline class="' + c + '" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function curve(L) {
    var c = [], k;
    for (k = 0; k <= 200; k++) { var u = -1 + k / 100; c.push([GX(u), GY(axis(u * L, L))]); }
    return c;
  }
  function lname(L) { return it("L") + " = " + (L === 1 ? "" : L) + it("R"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L = v.L, b0 = axis(0, L), be = axis(L / 2, L);
      return { L: L, B0: b0, Bend: be, Bt: 1000 * MU0 * NI * b0, say: L < 2 ? "short" : (L < 10 ? "mid" : "long") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var L = v.L;
      // (a) the coil to scale: pixels for each R
      var pr = Math.min(BOX / L, RMAX), half = pr * L / 2, n = Math.max(1, Math.round(2 * L));
      out.push(ln("ref", CX - half - 16, CY, CX + half + 16, CY));
      for (k = 0; k < n; k++) {
        var x = n === 1 ? CX : CX - half + (k + 0.5) * (2 * half) / n, s = Math.min(1.6, half / n);
        out.push(ln("muted", x + s, CY - pr, x - s, CY + pr), ln("path", x - s, CY - pr, x + s, CY + pr));
      }
      // R from the axis to the top of the coil, on its left; L below the coil
      var xr = CX - half - 8;
      out.push(ln("ref", xr, CY, xr, CY - pr), ln("tick", xr - 3, CY - pr, xr + 3, CY - pr));
      out.push(tx("lab", xr - 4, CY - pr / 2 + 4, it("R"), "end"));
      var yl = CY + pr + 12;
      if (n > 1) {
        out.push(ln("ref", CX - half, yl, CX + half, yl), ln("tick", CX - half, yl - 3, CX - half, yl + 3),
          ln("tick", CX + half, yl - 3, CX + half, yl + 3));
      }
      out.push(tx("lab", CX, yl + 14, it("L") + " = " + t.num(L, 2) + " " + it("R")));
      out.push(tx("num", CX, H - 6, vi ? "(a) cuộn dây" : "(a) the coil"));
      // (b) the field on the axis
      [0, 0.5, 1].forEach(function (b) { out.push(tx("num", GX0 - 5, GY(b) + 3.5, t.num(b, b === 0.5 ? 1 : 0), "end")); });
      [-1, -0.5, 0, 0.5, 1].forEach(function (u) {
        out.push(ln("tick", GX(u), GY0, GX(u), GY0 + 3),
          tx("num", GX(u), GY0 + 14, t.num(u, u % 1 === 0 ? 0 : 1).replace("-", "−")));
      });
      out.push(ln("ref", GX0, GY(1), GX1, GY(1)), ln("ref", GX0, GY(0.5), GX1, GY(0.5)));
      out.push(ln("ref", GX(-0.5), GY0, GX(-0.5), GY(1.1), ' stroke-dasharray="1.5 2.5"'),
        ln("ref", GX(0.5), GY0, GX(0.5), GY(1.1), ' stroke-dasharray="1.5 2.5"'));
      out.push(tx("num", GX(0.5) + 3, GY(1.06), vi ? "đầu ống" : "end", "start"));
      out.push(ln("axis", GX0, GY0, GX1 + 8, GY0), ln("axis", GX0, GY0, GX0, GY(1.1) - 6));
      out.push(tx("lab", GX1 + 12, GY0 + 4, it("z") + "/" + it("L"), "start"));
      out.push(tx("lab", GX0, GY(1.1) - 11, it("B") + "/" + it("μ") + sub("0") + it("n") + it("I")));
      [1, 4, 20].forEach(function (Lg) { out.push(pl("muted", curve(Lg))); });
      // the names of the grey curves, each left out while the live curve runs through it
      var live = curve(L);
      [[1, GY(axis(0, 1)) + 14], [4, GY(0.72) + 4], [20, GY(1) - 5]].forEach(function (g) {
        var hit = live.some(function (q) { return Math.abs(q[0] - GX(0)) < 22 && q[1] > g[1] - 12 && q[1] < g[1] + 3; });
        if (!hit) out.push(tx("lab", GX(0), g[1], lname(g[0])));
      });
      out.push(pl("path", curve(L)));
      out.push('<circle class="dot-a" cx="' + f(GX(0)) + '" cy="' + f(GY(m.B0)) + '" r="2.6"/>',
        '<circle class="dot-a" cx="' + f(GX(0.5)) + '" cy="' + f(GY(m.Bend)) + '" r="2.6"/>');
      out.push(tx("num", (GX0 + GX1) / 2, H - 6, vi ? "(b) từ trường trên trục" : "(b) the field on the axis"));
      return out.join("");
    },
  };
})());
