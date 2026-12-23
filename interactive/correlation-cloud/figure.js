/* F2, chapter 7, fig:cov-clouds. Simulated pairs of errors with the correlation coefficient r set by the reader.
   400 pairs (z_1, z_2) of standard normal numbers come from a fixed seed (20261405: mulberry32 and the Box-Muller
   method), so the cloud is the same each time. delta_1 = z_1 and delta_2 = r z_1 + sqrt(1 - r^2) z_2, so each error
   has the standard deviation 1 and the two have the correlation r. (a) The cloud on axes from -3.5 to 3.5, with the
   dashed ellipse delta_1^2 - 2 r delta_1 delta_2 + delta_2^2 = 1 - r^2, which holds about 39 percent of the points for
   every r. (b) Bars of the standard deviations of delta_1 + delta_2 and delta_1 - delta_2, sqrt(2(1 + r)) and
   sqrt(2(1 - r)), on a scale from 0 to 2. At r = 0.93 the figure is panel (d) of figs/F2/f2-07-clouds.py. */
phbFigure("correlation-cloud", (function () {
  var W = 400, H = 240, N = 400;
  var CX = 127, CY = 127, S = 95 / 3.5;            // panel (a): the centre and px per unit, -3.5..3.5
  var Z1 = [], Z2 = [], IN = 0;
  (function () {                                    // the fixed cloud of (z_1, z_2)
    var a = 20261405 >>> 0;
    function rnd() {                                // mulberry32
      a = (a + 0x6D2B79F5) >>> 0;
      var q = a;
      q = Math.imul(q ^ (q >>> 15), q | 1);
      q ^= q + Math.imul(q ^ (q >>> 7), q | 61);
      return ((q ^ (q >>> 14)) >>> 0) / 4294967296;
    }
    for (var i = 0; i < N; i++) {
      var u1 = 1 - rnd(), u2 = rnd(), rr = Math.sqrt(-2 * Math.log(u1));
      Z1.push(rr * Math.cos(2 * Math.PI * u2));
      Z2.push(rr * Math.sin(2 * Math.PI * u2));
      if (Z1[i] * Z1[i] + Z2[i] * Z2[i] <= 1) IN++;
    }
  })();
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(Math.max(0, w)) + '" height="' +
      f(Math.max(0, h)) + '"/>';
  }
  function clip(x) { return Math.max(-3.5, Math.min(3.5, x)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.max(-1, Math.min(1, v.r)), c = Math.sqrt(Math.max(0, 1 - r * r));
      var d2 = [], s1 = 0, s2 = 0, s11 = 0, s22 = 0, s12 = 0, i;
      for (i = 0; i < N; i++) { d2.push(r * Z1[i] + c * Z2[i]); s1 += Z1[i]; s2 += d2[i]; }
      s1 /= N; s2 /= N;
      for (i = 0; i < N; i++) {
        var a = Z1[i] - s1, b = d2[i] - s2;
        s11 += a * a; s22 += b * b; s12 += a * b;
      }
      var rs = s11 > 0 && s22 > 0 ? s12 / Math.sqrt(s11 * s22) : 0;
      return {
        r: r, c: c, d2: d2, rs: rs, inside: 100 * IN / N,
        usum: Math.sqrt(Math.max(0, 2 * (1 + r))), udif: Math.sqrt(Math.max(0, 2 * (1 - r))),
        say: Math.abs(r) >= 0.995 ? "line" : r >= 0.05 ? "up" : r <= -0.05 ? "down" : "round",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, x0 = CX - 3.5 * S, x1 = CX + 3.5 * S, y0 = CY + 3.5 * S, y1 = CY - 3.5 * S;
      out.push(tx("lab", 8, 14, "(a) " + (vi ? "400 cặp sai số mô phỏng" : "400 simulated pairs of errors"), "start"));
      out.push(rect("muted", x0, y1, x1 - x0, y0 - y1));
      out.push(ln("grid", x0, CY, x1, CY), ln("grid", CX, y0, CX, y1));
      [-3, 0, 3].forEach(function (k) {
        out.push(ln("tick", CX + k * S, y0, CX + k * S, y0 + 4), tx("num", CX + k * S, y0 + 14, t.num(k, 0)));
        out.push(ln("tick", x0 - 4, CY - k * S, x0, CY - k * S), tx("num", x0 - 6, CY - k * S + 3, t.num(k, 0), "end"));
      });
      out.push(tx("num", x1 + 4, y0 + 14, it("δ") + sb("1"), "start"), tx("num", x0 - 6, y1 - 4, it("δ") + sb("2"), "end"));
      for (i = 0; i < N; i++) {
        out.push('<circle class="dot" cx="' + f(CX + S * clip(Z1[i])) + '" cy="' + f(CY - S * clip(m.d2[i])) +
          '" r="1.4"/>');
      }
      var p = [];                                   // the ellipse: (cos t, r cos t + c sin t)
      for (i = 0; i <= 120; i++) {
        var a = 2 * Math.PI * i / 120;
        p.push((i ? "L" : "M") + f(CX + S * Math.cos(a)) + "," + f(CY - S * (m.r * Math.cos(a) + m.c * Math.sin(a))));
      }
      out.push('<path class="path" d="' + p.join(" ") + '"/>');
      out.push(tx("lab a", x0 + 6, y1 + 14, it("r") + " = " + t.num(m.r, 2), "start"));
      // (b) the sum and the difference of the two errors
      var BX = 252, BW = 100, B2 = 2;
      out.push(tx("lab", BX - 10, 14, "(b) " + (vi ? "Tổng và hiệu" : "Sum and difference"), "start"));
      [[it("δ") + sb("1") + " + " + it("δ") + sb("2"), m.usum, 60, "fill-a"],
        [it("δ") + sb("1") + " − " + it("δ") + sb("2"), m.udif, 120, "fill-soft"]].forEach(function (row) {
        var w = BW * row[1] / B2;
        out.push(tx("num", BX, row[2] - 6, row[0], "start"), rect(row[3], BX, row[2], w, 16));
        out.push(rect("muted", BX, row[2], BW, 16), tx("num", BX + BW + 4, row[2] + 12, t.num(row[1], 2), "start"));
      });
      out.push(ln("axis", BX, 150, BX + BW, 150));
      [0, 1, 2].forEach(function (k) {
        out.push(ln("tick", BX + BW * k / B2, 150, BX + BW * k / B2, 154), tx("num", BX + BW * k / B2, 165, t.num(k, 0)));
      });
      out.push(tx("num", BX, 186, vi ? "mỗi sai số có" : "each error has the", "start"));
      out.push(tx("num", BX, 199, vi ? "độ lệch chuẩn 1" : "standard deviation 1", "start"));
      out.push(tx("num", BX, 222, (vi ? "trong elip: " : "inside the ellipse: ") + t.num(m.inside, 1) + " %", "start"));
      return out.join("");
    },
  };
})());
