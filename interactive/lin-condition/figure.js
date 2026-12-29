/* Chapter 8, fig:lin-lines. Two lines through (1, 1): line 1 is y = 1, the row (0, 1) with the right side 1, and
   line 2 makes the angle phi with it, the row (-sin phi, cos phi) with the right side cos phi - sin phi. Both rows
   have length 1, so a change of 0.15 in a right side moves its line by 0.15. The grey bands are the lines moved
   by up to 0.15 each way, and the accent patch, where they overlap, holds every possible solution with right sides off by up
   to 0.15.
   The plot shows x and y from -2 to 4. The slider stops at 6 degrees, where the long half diagonal of the patch,
   0.15/sin(phi/2), is 2.87, so the patch never leaves the plot and no readout is infinite. */
phbFigure("lin-condition", (function () {
  var W = 400, H = 300, LO = -2, HI = 4, S = 44, X0 = 16, Y0 = 280, D = 0.15;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function px(p) { return f(X0 + S * (p[0] - LO)) + "," + f(Y0 - S * (p[1] - LO)); }
  // clip a polygon to the plot, one edge at a time (Sutherland and Hodgman)
  function clip(poly) {
    var edges = [[0, 1, HI], [0, -1, -LO], [1, 1, HI], [1, -1, -LO]], e, k, a, b, ina, inb, out, r;
    for (e = 0; e < 4 && poly.length; e++) {
      var ax = edges[e][0], sg = edges[e][1], lim = edges[e][2];
      out = [];
      for (k = 0; k < poly.length; k++) {
        a = poly[k]; b = poly[(k + 1) % poly.length];
        ina = sg * a[ax] <= lim; inb = sg * b[ax] <= lim;
        if (ina) out.push(a);
        if (ina !== inb) {
          r = (lim - sg * a[ax]) / (sg * b[ax] - sg * a[ax]);
          out.push([a[0] + r * (b[0] - a[0]), a[1] + r * (b[1] - a[1])]);
        }
      }
      poly = out;
    }
    return poly;
  }
  // the strip of the line a x + b y = e moved by up to d, as a long parallelogram clipped to the plot
  function band(r, d) {
    var a = r[0], b = r[1], e = r[2], L = 20;
    return clip([[-d, -L], [-d, L], [d, L], [d, -L]].map(function (st) {
      return [a * e + a * st[0] - b * st[1], b * e + b * st[0] + a * st[1]];
    }));
  }
  function cross(r1, r2, d1, d2) {
    var det = r1[0] * r2[1] - r1[1] * r2[0];
    return [((r1[2] + d1) * r2[1] - r1[1] * (r2[2] + d2)) / det, (r1[0] * (r2[2] + d2) - r2[0] * (r1[2] + d1)) / det];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var deg = Math.round(Math.max(6, Math.min(90, Number(v.phi)))), p = deg * Math.PI / 180;
      var s = Math.sin(p), c = Math.cos(p), kappa = Math.max(1, s + c) * (1 + c) / s;
      return { deg: deg, r1: [0, 1, 1], r2: [-s, c, c - s], kappa: Math.round(10 * kappa) / 10,
        length: Math.round(100 * 2 * D / Math.sin(p / 2)) / 100,
        say: kappa < 5 ? "fine" : kappa < 12 ? "mid" : "coarse" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], j, x = 300, patch, seg1, seg2;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<polygon class="muted" points="' + [[LO, LO], [HI, LO], [HI, HI], [LO, HI]].map(px).join(" ") + '"/>');
      for (j = -1; j <= 3; j++) {
        if (j === LO || j === HI) continue;
        out.push('<line class="tick" x1="' + px([j, LO]).replace(",", '" y1="') + '" x2="' +
          px([j, LO + 0.1]).replace(",", '" y2="') + '"/>');
        out.push('<line class="tick" x1="' + px([LO, j]).replace(",", '" y1="') + '" x2="' +
          px([LO + 0.1, j]).replace(",", '" y2="') + '"/>');
      }
      for (j = 0; j <= 2; j += 2) {
        out.push(tx("num", X0 + S * (j - LO), Y0 - S * 0.15, t.num(j, 0)));
        out.push(tx("num", X0 + S * 0.15, Y0 - S * (j - LO) + 4, t.num(j, 0), "start"));
      }
      out.push(tx("lab", X0 + S * (HI - LO) - 6, Y0 - 6, it("x"), "end"));
      out.push(tx("lab", X0 + 6, 32, it("y"), "start"));
      out.push('<polygon class="fill-grid" points="' + band(m.r1, D).map(px).join(" ") + '"/>');
      out.push('<polygon class="fill-grid" points="' + band(m.r2, D).map(px).join(" ") + '"/>');
      patch = [[-D, -D], [-D, D], [D, D], [D, -D]].map(function (d) { return cross(m.r1, m.r2, d[0], d[1]); });
      out.push('<polygon class="fill-a" points="' + patch.map(px).join(" ") + '"/>');
      seg1 = band(m.r1, 0); seg2 = band(m.r2, 0);
      out.push('<line class="line" x1="' + px(seg1[0]).replace(",", '" y1="') + '" x2="' +
        px(seg1[1]).replace(",", '" y2="') + '"/>');
      out.push('<line class="path" x1="' + px(seg2[0]).replace(",", '" y1="') +
        '" x2="' + px(seg2[1]).replace(",", '" y2="') + '"/>');
      out.push(tx("lab", x, 40, (vi ? "Góc " : "Angle ") + it("\u03c6") + " = " + t.num(m.deg, 0) + "\u00b0",
        "start"));
      out.push(tx("num", x, 70, it("\u03ba") + sub("\u221e") + " = " + t.num(m.kappa, 1), "start"));
      out.push(tx("num", x, 100, vi ? "Dài mảng giao:" : "Patch length:", "start"));
      out.push(tx("num", x, 118, t.num(m.length, 2), "start"));
      out.push(tx("num", x, 148, vi ? "Mỗi dải: vế phải" : "Each band: right", "start"));
      out.push(tx("num", x, 166, vi ? "lệch tới 0,15" : "side off by 0.15", "start"));
      out.push(tx("num", x, 196, vi ? "Mảng tô màu:" : "Coloured patch:", "start"));
      out.push(tx("num", x, 214, vi ? "mọi nghiệm" : "every possible", "start"));
      out.push(tx("num", x, 232, vi ? "có thể có" : "solution", "start"));
      return out.join("");
    },
  };
})());
