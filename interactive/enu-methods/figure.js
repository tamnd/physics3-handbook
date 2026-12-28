/* B2, chapter 1, fig:enu-methods. The primary energy that 1 TW h of electricity counts for, as in
   figs/B2/b2-01-methods.py, with the factor eta_s of the substitution method set by the reader (eq:enu-substitution).
   By substitution, wind and nuclear power count 1/eta_s each; by physical energy content, wind counts 1.00 and
   nuclear power the heat of its reactor, 3.07 (the world in 2024). A coal station of 38 percent counts its coal,
   1/0.38 = 2.63, in both methods. The dashed line is the electricity itself. At eta_s = 0.410 it is the still
   picture. */
phbFigure("enu-methods", (function () {
  var COAL = 1 / 0.38, NUC = 3.07;
  var NAME = { en: ["wind", "coal, 38 %", "nuclear"], vi: ["gió", "than, 38 %", "hạt nhân"] };
  var LEG = { en: ["substitution", "physical energy content"], vi: ["thay thế", "hàm lượng năng lượng vật lí"] };
  var W = 360, H = 230, X0 = 44, X1 = 344, YB = 192, YT = 40, PMAX = 4, BW = 30;
  function PY(p) { return YB - (YB - YT) * p / PMAX; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function bar(c, x, p) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(PY(p)) + '" width="' + BW + '" height="' +
      f(YB - PY(p)) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sub = 1 / v.eta;
      var say = Math.abs(sub - NUC) < 0.005 ? "same" : sub < NUC ? "less" : "more";
      return { sub: sub, coal: COAL, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var L = t.lang === "vi" ? "vi" : "en", pairs = [[m.sub, 1], [COAL, COAL], [m.sub, NUC]];
      for (k = 0; k <= PMAX; k += 1) {
        if (k > 0) out.push(ln("grid", X0, PY(k), X1, PY(k)));
        out.push(ln("tick", X0 - 3, PY(k), X0, PY(k)), tx("num", X0 - 6, PY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 0; k < 3; k++) {
        var xc = X0 + 50 + k * 100;
        out.push(bar("soft", xc - BW - 3, pairs[k][0]), bar("fill-ink", xc + 3, pairs[k][1]));
        out.push(tx("num", xc - BW / 2 - 3, PY(pairs[k][0]) - 4, t.num(pairs[k][0], 2)));
        out.push(tx("num", xc + BW / 2 + 3, PY(pairs[k][1]) - 4, t.num(pairs[k][1], 2)));
        out.push(tx("num", xc, YB + 14, NAME[L][k]));
      }
      out.push(ln("ref", X0, PY(1), X1, PY(1)));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("lab", X0 + 4, YT - 10, '<tspan class="it">E</tspan><tspan class="sub" dy="3">p</tspan>' +
        '<tspan dy="-3"> (TW h)</tspan>', "start"));
      out.push('<rect class="soft" x="60" y="6" width="12" height="9"/>', tx("num", 76, 14, LEG[L][0], "start"));
      out.push('<rect class="fill-ink" x="160" y="6" width="12" height="9"/>', tx("num", 176, 14, LEG[L][1], "start"));
      out.push(tx("lab", X1, H - 4, '<tspan class="it">η</tspan><tspan class="sub" dy="3">s</tspan><tspan dy="-3"> = ' +
        t.num(v.eta, 3) + "</tspan>", "end"));
      return out.join("");
    },
  };
})());
