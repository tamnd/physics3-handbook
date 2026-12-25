/* B1, chapter 11, fig:wth-yagi. Typhoon Yagi at Noi Bai, 6-9 September 2024, local time: the METAR reports every
   30 min from t = 0 (0:00 on 6 September) to t = 72 h (0:00 on 9 September), as in figs/B1/b1-11-yagi.py. P is the
   pressure QNH in hPa, V the mean wind in m/s and D the direction it blows from in degrees; the missing values are
   filled as figure.yaml says. TIDE is the daily tide of September by local hour (_b1_11.tide(9)), in hPa. */
phbFigure("wth-yagi", (function () {
  var W = 480, H = 280, X0 = 58, X1 = 330, YT = 18, YB = 228, P0 = 980, P1 = 1006, CX = 410, CY = 104, CR = 50;
  var P = [1001, 1001, 1001, 1000, 1000, 1000, 1000, 999, 999, 999, 999, 999, 1000, 1000, 1001, 1001, 1002, 1002,
    1002, 1002, 1001, 1001, 1001, 1001, 1000, 1000, 999, 999, 998, 997.5, 997, 997, 997, 997, 998, 998, 998, 998,
    998, 998, 1000, 999, 999, 1000, 1000, 1000, 1000, 999, 999, 998, 998, 998, 998, 998, 997, 997, 997, 997, 997,
    997, 997, 997, 997, 997, 997, 997, 997, 996, 996, 996, 996, 995, 994, 993, 992, 991, 990, 990, 989, 988, 987,
    987, 986, 985.5, 985, 985, 986, 986, 986, 987, 988, 989, 990, 991, 992, 993, 994, 995, 995, 995, 995, 995,
    995.5, 996, 996, 996, 997, 997, 998, 998, 998, 998, 999, 999, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000,
    1000, 999, 999, 999, 999, 999, 999, 999, 999, 999, 1000, 1000, 1000, 1001, 1002, 1002, 1002, 1003, 1003, 1003,
    1003, 1003, 1002];
  var V = [3.1, 2.6, 2.6, 2.1, 2.6, 3.1, 2.6, 2.6, 2.6, 2.1, 2.6, 3.1, 4.1, 2.1, 3.1, 3.1, 2.6, 2.6, 2.6, 2.6, 2.6,
    4.1, 4.6, 4.1, 4.1, 5.7, 4.1, 3.6, 5.1, 6.15, 7.2, 8.8, 3.1, 2.6, 4.6, 2.6, 1.5, 2.6, 2.1, 3.1, 4.1, 4.6, 3.1,
    3.1, 3.6, 3.1, 3.6, 3.1, 4.1, 3.6, 3.6, 3.6, 4.1, 4.6, 3.6, 2.6, 2.6, 4.1, 5.1, 4.6, 5.7, 4.1, 4.6, 6.7, 7.7,
    7.2, 6.7, 7.7, 10.3, 9.3, 9.3, 8.2, 8.8, 10.8, 11.3, 10.8, 12.4, 12.9, 13.4, 12.4, 10.8, 12.9, 13.9, 14.9,
    14.9, 15.4, 14.4, 13.4, 13.9, 14.9, 14.4, 15.4, 13.9, 12.4, 12.9, 11.3, 10.8, 9.3, 9.3, 8.8, 8.8, 7.7, 7.45,
    7.2, 6.7, 7.2, 7.2, 7.2, 6.7, 6.2, 6.7, 5.7, 6.2, 5.1, 6.7, 5.7, 5.7, 5.7, 5.7, 5.7, 7.2, 6.2, 6.2, 5.7, 5.7,
    5.7, 5.1, 5.1, 4.6, 4.1, 5.1, 4.6, 4.1, 3.1, 3.6, 3.1, 2.6, 4.1, 4.6, 5.7, 5.7, 6.2, 6.2, 6.7, 5.7];
  var D = [290, 300, 310, 290, 300, 290, 300, 290, 310, 310, 280, 280, 280, 310, 300, 290, 280, 270, 300, 330, 330,
    350, 340, 360, 340, 330, 320, 340, 340, 340, 60, 90, 10, 260, 270, 270, 250, 280, 280, 290, 340, 310, 260, 260,
    280, 260, 300, 280, 270, 280, 280, 270, 290, 280, 300, 310, 320, 290, 290, 290, 290, 290, 320, 310, 300, 300,
    300, 300, 290, 300, 300, 300, 310, 300, 300, 300, 300, 300, 300, 300, 310, 320, 320, 330, 330, 340, 350, 350,
    350, 10, 20, 30, 50, 70, 80, 100, 100, 100, 110, 100, 100, 100, 100, 100, 110, 120, 120, 110, 120, 130, 120,
    120, 130, 130, 120, 130, 130, 120, 150, 160, 160, 150, 150, 150, 160, 160, 120, 130, 150, 130, 140, 120, 110,
    80, 70, 80, 60, 80, 80, 100, 100, 100, 110, 110, 110];
  var TIDE = [0.79, 0.34, -0.05, -0.17, -0.22, -0, 0.59, 1.1, 1.71, 1.91, 1.78, 1.23, 0.33, -0.74, -1.52, -2.31,
    -2.36, -1.94, -1.86, -1.07, -0.09, 0.6, 0.86, 0.95];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function arrow(c, hc, x1, y1, x2, y2) {     // a line with a filled head at (x2, y2)
    var dx = x2 - x1, dy = y2 - y1, d = Math.sqrt(dx * dx + dy * dy), ux = dx / d, uy = dy / d, h = 9, w = 4.5;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + hc + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function PX(t) { return X0 + (X1 - X0) * t / 72; }
  function PY(p) { return YB - (YB - YT) * (p - P0) / (P1 - P0); }
  function line(c, q) {
    var pts = [], k;
    for (k = 0; k < P.length; k++) {
      pts.push(f(PX(k / 2)) + "," + f(PY(q ? P[k] - TIDE[Math.floor(k / 2) % 24] : P[k])));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = Math.round(2 * v.t), p = P[i];
      return { p: p, q: p - TIDE[Math.floor(i / 2) % 24], v: V[i], dir: D[i], say: V[i] >= 10 ? "storm" : "calm" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      for (k = 985; k <= 1005; k += 5) {
        out.push(ln("grid", X0, PY(k), X1, PY(k)), tx("num", X0 - 6, PY(k) + 4, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", PX(24 * k), YB, PX(24 * k), YB + 4), tx("num", PX(24 * k), YB + 16, t.num(6 + k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("num", X1, YB + 34, vi ? "ngày của tháng 9 năm 2024" : "day of September 2024", "end"));
      out.push(tx("num", X0 + 6, YT + 10, it("p") + " (hPa)", "start"));
      out.push(line("alt", true), line("path", false));
      out.push(ln("ref", PX(v.t), YT, PX(v.t), YB));
      out.push('<circle class="dot-a" cx="' + f(PX(v.t)) + '" cy="' + f(PY(m.p)) + '" r="4"/>');
      out.push(tx("num", X1 - 4, PY(1003.5), vi ? "nét đứt: đã trừ thuỷ triều" : "dashed: tide taken away", "end"));
      // the compass: north up; the arrow points where the wind blows to, 12 px plus 2.4 px for each m/s
      out.push('<circle class="grid" cx="' + CX + '" cy="' + CY + '" r="' + CR + '"/>');
      out.push(tx("num", CX, CY - CR - 6, vi ? "B" : "N"), tx("num", CX, CY + CR + 14, vi ? "N" : "S"));
      out.push(tx("num", CX + CR + 5, CY + 4, vi ? "Đ" : "E", "start"));
      out.push(tx("num", CX - CR - 5, CY + 4, vi ? "T" : "W", "end"));
      var a = (m.dir + 180) * Math.PI / 180, L = 12 + 2.4 * m.v, ux = Math.sin(a), uy = -Math.cos(a);
      out.push(arrow("path", "fill-a head", CX - ux * L / 2, CY - uy * L / 2, CX + ux * L / 2, CY + uy * L / 2));
      out.push(tx("lab", CX, CY + CR + 40, it("v") + " = " + t.num(m.v, 1) + " m/s"));
      out.push(tx("lab", CX, CY + CR + 58, (vi ? "từ " : "from ") + t.num(m.dir, 0) + "°"));
      return out.join("");
    },
  };
})());
