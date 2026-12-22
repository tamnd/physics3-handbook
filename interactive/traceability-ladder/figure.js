/* F2, chapter 1, fig:msr-traceability-ladder. The chain for 100 g as a ladder of rows, as
   figs/F2/f2-01-traceability-ladder.py: the SI with h exact at the top, then the six comparisons with their typical
   standard uncertainties (1 ug, 5 ug, 50 ug, 1 mg, 0.5 g, 0.6 g). The reader multiplies the uncertainty of one rung by
   10^a. On a scale of powers of ten from 10 ng to 100 g (14.7 px a decade) each rung has a dot for the uncertainty of
   its own comparison (in colour for the rung that the reader changes) and a point of the line in colour for the
   uncertainty down to that rung, the root of the sum of the squares of the rungs above it and its own (the comparisons
   independent). The value at the bottom is under the ladder. At a = 0 the rungs are those of the still picture. */
phbFigure("traceability-ladder", (function () {
  var BASE = [1e-6, 5e-6, 50e-6, 1e-3, 0.5, 0.6];       // g, rungs 1 to 6
  var KEYS = ["kibble", "national", "calibration", "mint", "coins", "scale"];
  var NAMES = {
    en: ["SI, h exact", "Kibble balance, national lab", "National steel standards", "Calibration lab weight",
      "Mint balance", "Twenty coins", "Kitchen scale"],
    vi: ["SI, h chính xác", "Cân Kibble, viện quốc gia", "Chuẩn thép quốc gia", "Quả cân phòng hiệu chuẩn",
      "Cân xưởng đúc tiền", "Hai mươi đồng xu", "Cân nhà bếp"]};
  var W = 360, Y0 = 40, DY = 23, LO = -8, HI = 2, XS = 205, D = 14.7;
  var YA = Y0 + 6 * DY + 14, H = YA + 44;
  function f(x) { return Number(x).toFixed(2); }
  function px(u) { return XS + (Math.max(LO, Math.min(HI, Math.log10(u))) - LO) * D; }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // a mass in g with g from 0.1 g, mg from 0.1 mg, ug from 0.1 ug and ng below, with two figures (three from 100)
  function mass(u, t) {
    var units = [[1e-9, "ng"], [1e-6, "μg"], [1e-3, "mg"], [1, "g"]], k = 3;
    while (k > 0 && u < 0.09995 * units[k][0]) k--;
    var x = u / units[k][0];
    return t.num(x, x < 0.9995 ? 2 : x < 9.995 ? 1 : 0) + " " + units[k][1];
  }
  function terms(v) {
    return BASE.map(function (u, i) { return i + 1 === v.r ? u * Math.pow(10, v.a) : u; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var us = terms(v), sq = us.map(function (u) { return u * u; });
      var sum = sq.reduce(function (a, b) { return a + b; }, 0), big = 0;
      for (var i = 1; i < 6; i++) { if (sq[i] > sq[big]) big = i; }
      return { u: Math.sqrt(sum), share: 100 * sq[big] / sum, ur: us[v.r - 1], say: KEYS[big] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", names = NAMES[vi ? "vi" : "en"], us = terms(v), out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the decades, with the numbers of 10 ng, 1 ug, 1 mg, 1 g and 100 g
      for (var k = LO; k <= HI; k++) {
        out.push(ln("grid", XS + (k - LO) * D, Y0 - 10, XS + (k - LO) * D, YA));
        out.push(ln("tick", XS + (k - LO) * D, YA, XS + (k - LO) * D, YA + 3));
      }
      [[-8, "10 ng"], [-6, "1 μg"], [-3, "1 mg"], [0, "1 g"], [2, "100 g"]].forEach(function (p) {
        out.push(tx("num", XS + (p[0] - LO) * D + (p[0] === HI ? 4 : 0), YA + 14, p[1], p[0] === HI ? "end" : "middle"));
      });
      out.push(ln("axis", XS, YA, XS + (HI - LO) * D, YA));
      // the rungs: the name, the uncertainty of the comparison and its dot
      out.push(tx("num", 8, Y0 + 4, names[0], "start"), tx("num", XS - 8, Y0 + 4, vi ? "0 (chính xác)" : "0 (exact)", "end"));
      out.push(ln("muted", 4, Y0 + DY / 2, W - 4, Y0 + DY / 2));
      var pts = [], s = 0;
      for (var i = 0; i < 6; i++) {
        var y = Y0 + (i + 1) * DY, own = i + 1 === v.r;
        s += us[i] * us[i];
        pts.push(f(px(Math.sqrt(s))) + "," + f(y));
        out.push(tx(own ? "num a" : "num", 8, y + 4, names[i + 1], "start"));
        out.push(tx(own ? "num a" : "num", XS - 8, y + 4, mass(us[i], t), "end"));
        out.push('<circle class="' + (own ? "dot-a" : "dot") + '" cx="' + f(px(us[i])) + '" cy="' + f(y) + '" r="3"/>');
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the legend and the value at the bottom
      out.push('<circle class="dot" cx="12" cy="11" r="3"/>', tx("num", 19, 14, vi ? "một phép so sánh" : "one comparison",
        "start"));
      out.push(ln("path", 120, 11, 138, 11), tx("num", 143, 14, vi ? "tổng hợp tới bậc đó"
        : "combined down to the rung", "start"));
      out.push(tx("lab a", W - 8, H - 6, (vi ? "ở cuối chuỗi: " : "at the bottom: ") + it("u") + " = " + t.num(m.u, 3) +
        " g", "end"));
      return out.join("");
    },
  };
})());
