/* F1, chapter 10, fig:ssm-walk. Simulated random walks of steps of plus or minus 1, as figs/F1/f1-10-walk.py: 2000
   walkers of 1000 steps from figs/F1/_f1_10.py (WALKS, the seed 1010 of Python's random). WALK5 holds the steps of the
   first five walks, a bit 1 for a step of +1, four steps to a hex digit. HIST holds the counts of all 2000 walkers in
   the 24 bins of 10 from -120 to 120 after N = 50, 100, ..., 1000 steps, RMS their root mean square place and IN the
   number with |x| <= sqrt(N). The reader sets N. On the left the five walks are drawn up to N, with a ring at the place
   of each, and the curves plus and minus sqrt(N) over the whole range. On the right the histogram after N steps, with
   the Gaussian of the standard deviation sqrt(N) for 2000 walkers. At the start value, N = 1000, the graph is the still
   picture with the rings at the ends of the five walks. */
phbFigure("ssm-random-walk", (function () {
  var W = 400, H = 232, L0 = 44, L1 = 196, R0 = 246, R1 = 392, YT = 22, YB = 186, NMAX = 1000, M = 2000, BIN = 10;
  var WALK5 = [
    "3e83650348b2db0d0b5a3e2f3d54866a67eabdb28e55d9f8c2f2d8e50d02445f916c75ec2433a9057ca5" +
    "126d7edc20ebacdb6da92c9bca2d227363665c23fbbe5bd840311956d8d62f19ef78443b36a2cab3ea8e" +
    "4887d04343a0b86af5f027ad567431e3b41bc5f5a61c9d312cb3a7b49973d2aae9a8cee58bd7913128",
    "4aec10d34c7be018fa077dc06a3b69f3bdac68eac168ddc42d4428511a8e0a9ec5efa53780c96c17a481" +
    "27551227538ffac94346638922f596890440e043259b754b5e85d382d15db46265e6ff6a35dd3a1dc959" +
    "bbe0fac5fe98f28b6d3e28081fab9c5cf0b0ee826198382f3f7477630207587ca77c296ad91bd447dc",
    "e12bc784ba95ec36fc0a5ee767a52530b2d3aea28c87c2df5e010f60804705e7889692e21a6722cfb9ab" +
    "1dbf7a2b5f527ab13420f56b90ed559aae788b5884eddcbce2ed24e4907a9d68038845631a79ed1f03bb" +
    "066e273620ed780029cc0cc22829c2ff51fbc0103aac8f609ff71f7d4702ad958715688035c09c3c62",
    "6c54f0a51a004129c2e29b3d665c352adbbbe08f22bfba4c27c60fa05104e83e404bc37827a92c6e72e0" +
    "8a58284520295c956f97d780452ef5a105a7039218d61155d1a165ca8cf9722288f93848fdefe04c04c8" +
    "a055747c15a5e3739685901e676975b1a8ce9851c88c972b293ad62e661c2c57b07b76e13e494bb52f",
    "841d78fad39bdad0ecfc0e3733c3de541cc2b0f6ba81c534ca010ff95e5043751638eb5d19bf8bc37390" +
    "aa4733e13cb7d31dbf0f0416ce81e4e0f089c378d40237a85bec2846db11e8a77692f85ee69f52b773d9" +
    "efe28e1537cc31845a43e13098c150b0d6e2bc605bbfa0d66573f066a0c6677c961aee98bd06b7b21b"];
  var HIST = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 93, 744, 952, 203, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0,
    0, 0, 25, 233, 652, 713, 316, 56, 4, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 8, 57, 288, 547, 635,
    342, 103, 18, 1, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 17, 108, 282, 501, 551, 363, 130, 38, 6, 3, 0,
    0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 1, 43, 107, 312, 462, 498, 350, 157, 51, 15, 3, 0, 0, 0, 0, 0, 0], [0, 0,
    0, 0, 0, 1, 1, 14, 49, 124, 306, 433, 467, 303, 203, 65, 26, 7, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 2, 15, 67,
    151, 289, 420, 424, 312, 166, 109, 35, 6, 2, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0, 7, 19, 74, 154, 290, 396, 388,
    294, 202, 125, 36, 8, 4, 2, 0, 0, 0, 0], [0, 0, 0, 0, 1, 4, 6, 30, 93, 166, 283, 356, 360, 320, 178, 131, 53,
    14, 4, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 4, 11, 35, 94, 181, 274, 318, 373, 289, 191, 126, 72, 20, 7, 4, 0, 0, 0,
    0], [0, 0, 0, 1, 2, 3, 18, 40, 101, 181, 275, 336, 325, 272, 200, 134, 70, 27, 12, 2, 1, 0, 0, 0], [0, 0, 0, 1,
    3, 6, 22, 52, 100, 183, 272, 325, 303, 271, 203, 120, 87, 30, 14, 5, 3, 0, 0, 0], [0, 0, 0, 2, 2, 11, 21, 50,
    107, 180, 259, 322, 289, 284, 193, 127, 85, 33, 26, 6, 1, 1, 1, 0], [0, 0, 1, 1, 3, 18, 25, 60, 92, 174, 267,
    310, 299, 265, 191, 131, 82, 44, 24, 9, 2, 1, 1, 0], [0, 1, 1, 0, 7, 12, 33, 55, 124, 158, 251, 292, 302, 267,
    187, 146, 70, 48, 28, 12, 4, 1, 1, 0], [0, 0, 2, 2, 6, 18, 27, 66, 128, 155, 267, 281, 290, 258, 180, 132, 98,
    44, 26, 14, 3, 3, 0, 0], [0, 1, 1, 4, 7, 15, 34, 74, 122, 173, 234, 302, 283, 239, 174, 146, 82, 61, 24, 16, 4,
    4, 0, 0], [0, 2, 2, 3, 6, 19, 45, 75, 122, 177, 243, 273, 257, 234, 186, 146, 102, 47, 36, 17, 3, 5, 0, 0], [0,
    2, 1, 4, 6, 20, 52, 73, 125, 194, 212, 284, 255, 216, 187, 146, 94, 71, 26, 19, 9, 4, 0, 0], [0, 1, 3, 2, 14,
    18, 54, 81, 132, 176, 228, 255, 257, 222, 181, 144, 98, 76, 28, 13, 11, 4, 2, 0]];
  var RMS = [6.872, 9.815, 12.093, 13.993, 15.533, 17.276, 18.617, 19.872, 21.123, 22.317, 23.448, 24.68, 25.667,
    26.523, 27.357, 27.991, 28.881, 29.776, 30.503, 31.221];
  var IN = [1382, 1466, 1439, 1440, 1330, 1351, 1410, 1416, 1365, 1391, 1337, 1404, 1359, 1425, 1364, 1404, 1378,
    1395, 1379, 1342];
  var PATHS = WALK5.map(function (s) {
    var x = 0, p = [0];
    for (var i = 0; i < NMAX; i++) {
      var d = parseInt(s.charAt(i >> 2), 16), bit = (d >> (3 - (i & 3))) & 1;
      x += bit ? 1 : -1;
      p.push(x);
    }
    return p;
  });
  function f(x) { return Number(x).toFixed(2); }
  function XL(n) { return L0 + (L1 - L0) * n / NMAX; }
  function YL(x) { return YB - (YB - YT) * (x + 100) / 200; }
  function XR(x) { return R0 + (R1 - R0) * (x + 120) / 240; }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor, style) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function poly(c, pts, style) {
    var d = pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
    return '<polyline class="' + c + '" points="' + d + '"' + (style ? ' style="' + style + '"' : "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return String(s).replace("-", "−"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.N / 50) - 1;
      return { N: v.N, sq: Math.sqrt(v.N), rms: RMS[k], share: 100 * IN[k] / M, say: "law" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k = Math.round(v.N / 50) - 1, N = v.N, h = HIST[k], i, n;
      // the walks against the number of steps
      [0, 500, 1000].forEach(function (x) {
        out.push(ln("grid", XL(x), YB, XL(x), YT), ln("tick", XL(x), YB, XL(x), YB + 4));
        out.push(tx("num", XL(x), YB + 15, String(x)));
      });
      [-100, -50, 0, 50, 100].forEach(function (y) {
        out.push(ln("grid", L0, YL(y), L1, YL(y)), ln("tick", L0 - 4, YL(y), L0, YL(y)));
        out.push(tx("num", L0 - 7, YL(y) + 3.5, minus(y), "end"));
      });
      out.push(ln("axis", L0, YB, L1, YB), ln("axis", L0, YB, L0, YT));
      out.push(tx("lab", L1, YB + 31, it("N"), "end"), tx("lab", L0 + 4, YT - 8, it("x"), "start"));
      PATHS.forEach(function (p) {
        var pts = [];
        for (n = 0; n <= N; n += 2) pts.push([XL(n), YL(p[n])]);
        out.push(poly("muted", pts, "stroke-width:0.7"));
      });
      [1, -1].forEach(function (s) {
        var pts = [];
        for (n = 0; n <= NMAX; n += 10) pts.push([XL(n), YL(s * Math.sqrt(n))]);
        out.push(poly("line", pts, "stroke-width:1.2"));
      });
      out.push(tx("lab", XL(1000) - 6, YL(Math.sqrt(1000)) - 9, "+√" + it("N"), "end"));
      out.push(tx("lab", XL(1000) - 6, YL(-Math.sqrt(1000)) + 18, "−√" + it("N"), "end"));
      PATHS.forEach(function (p) {
        out.push('<circle class="path" cx="' + f(XL(N)) + '" cy="' + f(YL(p[N])) + '" r="3"' +
          ' style="stroke-width:1.2"/>');
      });
      out.push(tx("lab", L0 + 4, YT + 12, en ? "simulated" : "mô phỏng", "start", "fill:var(--ink-3,#6b6b6b)"));
      // the histogram after N steps, on an axis that grows when the bars are higher than the still
      var peak = Math.max.apply(null, h), top = peak <= 260 ? 280 : Math.ceil(peak * 1.08 / 100) * 100;
      var dt = top <= 500 ? 100 : 200;
      function YR(c) { return YB - (YB - YT) * c / top; }
      [-100, 0, 100].forEach(function (x) {
        out.push(ln("tick", XR(x), YB, XR(x), YB + 4), tx("num", XR(x), YB + 15, minus(x)));
      });
      for (n = 0; n <= top - 0.5 * dt; n += dt) {
        out.push(ln("tick", R0 - 4, YR(n), R0, YR(n)), tx("num", R0 - 7, YR(n) + 3.5, String(n), "end"));
      }
      for (i = 0; i < 24; i++) {
        if (!h[i]) continue;
        var a = -120 + BIN * i;
        out.push('<rect class="soft" x="' + f(XR(a)) + '" y="' + f(YR(h[i])) + '" width="' + f(XR(a + BIN) - XR(a)) +
          '" height="' + f(YB - YR(h[i])) + '" style="stroke-width:0.5"/>');
      }
      var s = Math.sqrt(N), g = [];
      for (i = 0; i <= 240; i++) {
        var x = -120 + i;
        g.push([XR(x), YR(M * BIN * Math.exp(-x * x / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI)))]);
      }
      out.push(poly("line", g.filter(function (p) { return p[1] >= YT - 0.01; }), "stroke-width:1.2"));
      out.push(ln("axis", R0, YB, R1, YB), ln("axis", R0, YB, R0, YT));
      out.push(tx("lab", R1, YB + 31, en ? "end" : "điểm cuối", "end"));
      out.push(tx("lab", R0 + 4, YT - 8, en ? "walkers" : "số phần tử", "start"));
      out.push(tx("lab", R0 + 4, YT + 12, en ? "simulated" : "mô phỏng", "start", "fill:var(--ink-3,#6b6b6b)"));
      out.push(tx("lab a", R1, YT + 12, it("N") + " = " + N, "end"));
      return out.join("");
    },
  };
})());
