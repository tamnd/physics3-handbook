/* A1, chapter 11, fig:hub-ladder. The rungs of the distance ladder on one logarithmic scale of distance, as the
   still program figs/A1/a1-11-ladder.py. The rows, from the bottom: radar of Venus, 1 - a to 1 + a au with
   a = 0.72333566 au (data/A1/planet-orbits); the Gaia DR3 parallaxes of the 230 Cepheids of the Galaxy with a
   parallax at least ten times its error (data/A1/cepheids-gaia, cepheids() of _a1_11), from 709.72 to 8771.93 pc,
   the 5th and 95th percentiles 973.63 and 4969.70 pc (numpy, rounded to 0.01 pc); and seven methods of the galaxies
   of Cosmicflows-4 (tully2023), with the counts and the distances of cf4-methods.csv of data/A1/cf4-hubble:
   the least, the 5th and 95th percentiles and the largest distance in Mpc. The script s/genlad.py of the writer
   printed these numbers from the same data as the still.

   The reader chooses a rung. Its row turns blue, the rungs that it calibrates turn red with an arrow to each, and the
   rungs that give it its zero point stay black. The links: the astronomical unit from radar is the base line of the
   parallaxes; the parallaxes and the masers of NGC 4258 anchor the Cepheids and the tip of the red giant branch
   (sec:hub-distance-ladder); the Cepheids calibrate the type Ia supernovae; and Cosmicflows-4 puts all its distances
   on one zero point from the Cepheids and the tip of the red giant branch, so these two also calibrate the surface
   brightness fluctuations, the Tully-Fisher relation and the fundamental plane (sec:hub-hubble-law). The still
   draws the arrows radar to parallaxes, parallaxes to Cepheids, and Cepheids and the tip to the supernovae. As in the
   still, a thick bar covers the middle 90 percent of a rung and a thin line the full range. At the start the
   supernovae are chosen. */
phbFigure("hub-ladder", (function () {
  var W = 640, H = 370;
  var PC_AU = 206264.806, VENUS = 0.72333566;
  var BLUE = "#2850c8", RED = "#a1381b", INK = "#1a1a1a", GREY = "#b4b4b4";
  // the rungs from the bottom: the names, the count, and the least, 5th percentile, 95th percentile and largest
  // distance in pc
  function mpc(n, a, b, c, d) { return [n, a * 1e6, b * 1e6, c * 1e6, d * 1e6]; }
  var R0 = (1 - VENUS) / PC_AU, R1 = (1 + VENUS) / PC_AU;
  var RUNGS = [
    ["radar of Venus", "radar tới Sao Kim", [1, R0, R0, R1, R1]],
    ["Gaia parallaxes of Cepheids", "thị sai Gaia của sao Cepheid", [230, 709.72, 973.63, 4969.70, 8771.93]],
    ["Cepheids", "sao Cepheid", mpc(69, 0.05, 0.71, 43.39, 80.43)],
    ["type Ia supernovae", "siêu tân tinh loại Ia", mpc(1004, 4.23, 28.88, 330.07, 488.20)],
    ["tip of the red giant branch", "đỉnh nhánh sao khổng lồ đỏ", mpc(446, 0.24, 0.81, 10.91, 21.58)],
    ["water masers", "maser hơi nước", mpc(6, 7.59, 7.59, 131.83, 131.83)],
    ["surface brightness fluctuations", "thăng giáng độ sáng bề mặt", mpc(469, 0.58, 10.69, 67.51, 96.92)],
    ["Tully-Fisher relation", "hệ thức Tully-Fisher", mpc(12222, 1.63, 19.45, 182.39, 500.03)],
    ["fundamental plane", "mặt phẳng cơ bản", mpc(42223, 7.82, 88.55, 466.87, 803.90)]];
  // the rungs that each rung calibrates, by index
  var CAL = [[1], [2, 4], [3, 6, 7, 8], [], [3, 6, 7, 8], [2, 4], [], [], []];
  var SAY = ["radar", "parallax", "cepheids", "snia", "trgb", "masers", "sbf", "tf", "fp"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }

  // the frame (px): log10 of the distance in pc from -6.5 to 9.5; row j at RY(j)
  var X0 = 230, X1 = 620, LA = -6.5, LB = 9.5, Y0 = 296, DY = 30;
  function X(lg) { return X0 + (X1 - X0) * (lg - LA) / (LB - LA); }
  function RY(j) { return Y0 - 14 - DY * j; }
  function lg(x) { return Math.log(x) / Math.LN10; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.rung) - 1, r = RUNGS[k][2], from = [];
      CAL.forEach(function (c, j) { if (c.indexOf(k) >= 0) from.push(j + 1); });
      return {
        n: r[0], lo: r[1], p05: r[2], p95: r[3], hi: r[4], lglo: lg(r[1]), lghi: lg(r[4]),
        ncal: CAL[k].length, cal: CAL[k].map(function (j) { return j + 1; }).join(","), from: from.join(","),
        say: SAY[k],
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k = Math.round(v.rung) - 1, up = CAL[k], j;
      var from = [];
      CAL.forEach(function (c, i) { if (c.indexOf(k) >= 0) from.push(i); });
      // the axis, its ticks, and the lines of 1 au, 1 kpc and 1 Mpc
      out.push(ln("axis", X0, Y0, X1, Y0));
      [-6, -3, 0, 3, 6, 9].forEach(function (p) {
        out.push(ln("tick", X(p), Y0, X(p), Y0 + 4),
          tx("num", X(p), Y0 + 17, "10" + sup(p < 0 ? "−" + (-p) : String(p))));
      });
      out.push(tx("num", X1, Y0 + 34, it("d") + " (pc)", "end"));
      [[lg(1 / PC_AU), "1 au"], [3, "1 kpc"], [6, "1 Mpc"]].forEach(function (p) {
        out.push(ln("ref", X(p[0]), RY(8) - 16, X(p[0]), Y0), tx("num", X(p[0]), RY(8) - 20, p[1]));
      });
      // the rows
      for (j = 0; j < RUNGS.length; j++) {
        var r = RUNGS[j][2], y = RY(j);
        var col = j === k ? BLUE : up.indexOf(j) >= 0 ? RED : from.indexOf(j) >= 0 ? INK : GREY;
        var bold = j === k || up.indexOf(j) >= 0 || from.indexOf(j) >= 0;
        out.push(ln("line", X(lg(r[1])), y, X(lg(r[4])), y, ' style="stroke:' + col + ';stroke-width:1.4"'));
        var a = X(lg(r[2])), b = Math.max(X(lg(r[3])), a + 3);
        out.push('<rect x="' + f(a) + '" y="' + f(y - 5) + '" width="' + f(b - a) + '" height="10" rx="2" style="fill:' +
          col + ';stroke:' + col + '"/>');
        out.push(tx("lab", X0 - 8, y + 4, vi ? RUNGS[j][1] : RUNGS[j][0], "end",
          ' style="fill:' + (bold ? col : "#6b6b6b") + (j === k ? ';font-weight:bold' : "") + '"'));
      }
      // the arrows from the chosen rung to each rung that it calibrates: straight up or down where the full
      // ranges overlap, at the middle of the overlap in log, and else from the end of one range to the start of the
      // other
      up.forEach(function (i) {
        var a = RUNGS[k][2], b = RUNGS[i][2];
        var lo = Math.max(lg(a[1]), lg(b[1])), hi = Math.min(lg(a[4]), lg(b[4]));
        var x0, x1;
        if (lo <= hi) { x0 = x1 = X((lo + hi) / 2); } else { x0 = X(lg(a[4])); x1 = X(lg(b[1])); }
        var y0 = RY(k), y1 = RY(i), s = y1 < y0 ? -1 : 1;
        var ya = y0 + 7 * s, yb = y1 - 8 * s;
        var dx = x1 - x0, dy = yb - ya, L = Math.sqrt(dx * dx + dy * dy), ux = dx / L, uy = dy / L;
        out.push(ln("line", x0, ya, x1 - 6 * ux, yb - 6 * uy, ' style="stroke:' + RED + ';stroke-width:1.3"'));
        out.push('<path style="fill:' + RED + '" d="M' + f(x1) + " " + f(yb) + "L" + f(x1 - 8 * ux - 3.5 * uy) + " " +
          f(yb - 8 * uy + 3.5 * ux) + "L" + f(x1 - 8 * ux + 3.5 * uy) + " " + f(yb - 8 * uy - 3.5 * ux) + 'Z"/>');
      });
      // the key, on one line below the axis
      var ky = H - 18;
      [[60, BLUE, "the chosen rung", "bậc đã chọn"], [200, RED, "the rungs that it calibrates", "các bậc mà nó hiệu chuẩn"],
        [400, INK, "the rungs that give its zero point", "các bậc cho nó điểm không"]].forEach(function (q) {
        out.push('<rect x="' + q[0] + '" y="' + (ky - 9) + '" width="14" height="10" rx="2" style="fill:' + q[1] + '"/>',
          tx("num", q[0] + 20, ky, vi ? q[3] : q[2], "start"));
      });
      return out.join("");
    },
  };
})());
