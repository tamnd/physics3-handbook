/* F2, chapter 7, fig:cov-sum-difference. The standard uncertainties of L1 + L2 and L1 - L2 for the two tape lengths of
   ex:cov-tape against the correlation coefficient r, computed from a formula (eq:cov-sum-difference):
   u(L1 +- L2)^2 = u1^2 + u2^2 +- 2 r u1 u2, with u1 = sqrt((1200 uk)^2 + 0.3^2) mm, u2 = sqrt((800 uk)^2 + 0.3^2) mm
   and uk = 0.002 / sqrt 3. The two curves run over r from -1 to 1 on a scale of 0 to 2.5 mm; the dashed line is the
   independent value 1.719 mm; the dashed upright line marks the tape's own r = 0.930; the dots move with r. At
   r = 0.9296 the figure is the still picture figs/F2/f2-07-sum-difference.py. */
phbFigure("sum-difference", (function () {
  var W = 400, H = 240;
  var X0 = 52, X1 = 300, Y0 = 200, Y1 = 30, YM = 2.5;   // r from -1 to 1 across, 0 to 2.5 mm up
  var UK = 0.002 / Math.sqrt(3), U1 = Math.hypot(1200 * UK, 0.3), U2 = Math.hypot(800 * UK, 0.3);
  var RL = 1200 * UK * 800 * UK / (U1 * U2);            // the tape's own r, 0.930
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
  function X(r) { return X0 + (X1 - X0) * (r + 1) / 2; }
  function Y(u) { return Y0 - (Y0 - Y1) * u / YM; }
  function us(r, s) { return Math.sqrt(Math.max(0, U1 * U1 + U2 * U2 + 2 * s * r * U1 * U2)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.max(-1, Math.min(1, v.r));
      return {
        r: r, usum: us(r, 1), udif: us(r, -1), uind: us(0, 1), cov: r * U1 * U2, rl: RL,
        say: r === 0 ? "zero" : r > 0 ? "positive" : "negative",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, k, a = [], b = [];
      [0.5, 1, 1.5, 2, 2.5].forEach(function (u) { out.push(ln("grid", X0, Y(u), X1, Y(u))); });
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      [-1, -0.5, 0, 0.5, 1].forEach(function (r) {
        out.push(ln("tick", X(r), Y0, X(r), Y0 + 4), tx("num", X(r), Y0 + 15, t.num(r, r % 1 ? 1 : 0)));
      });
      [0, 1, 2].forEach(function (u) {
        out.push(ln("tick", X0 - 4, Y(u), X0, Y(u)), tx("num", X0 - 6, Y(u) + 3, t.num(u, 0), "end"));
      });
      out.push(tx("num", (X0 + X1) / 2, Y0 + 30, (vi ? "hệ số tương quan " : "correlation coefficient ") + it("r")));
      out.push(tx("num", X0 - 6, Y1 - 12, (vi ? "độ bất định, mm" : "uncertainty, mm"), "start"));
      for (i = 0; i <= 100; i++) {
        k = -1 + 2 * i / 100;
        a.push((i ? "L" : "M") + f(X(k)) + "," + f(Y(us(k, 1))));
        b.push((i ? "L" : "M") + f(X(k)) + "," + f(Y(us(k, -1))));
      }
      out.push(ln("ref", X0, Y(m.uind), X1, Y(m.uind)), ln("ref", X(RL), Y0, X(RL), Y1));
      out.push('<path class="path" d="' + a.join(" ") + '"/>', '<path class="line" d="' + b.join(" ") + '"/>');
      out.push(tx("num", X(RL) - 4, Y0 - 6, (vi ? "thước: " : "tape: ") + it("r") + " = " + t.num(RL, 3), "end"));
      out.push('<circle class="dot-a" cx="' + f(X(m.r)) + '" cy="' + f(Y(m.usum)) + '" r="4"/>');
      out.push('<circle class="dot" cx="' + f(X(m.r)) + '" cy="' + f(Y(m.udif)) + '" r="4"/>');
      // the legend and the numbers at the slider's r
      var LX = 312;
      out.push(tx("lab a", LX, 52, it("u") + "(" + it("L") + sb("1") + " + " + it("L") + sb("2") + ")", "start"));
      out.push(tx("num", LX, 66, t.num(m.usum, 3) + " mm", "start"));
      out.push(tx("lab", LX, 96, it("u") + "(" + it("L") + sb("1") + " − " + it("L") + sb("2") + ")", "start"));
      out.push(tx("num", LX, 110, t.num(m.udif, 3) + " mm", "start"));
      out.push(tx("lab", LX, 140, vi ? "độc lập" : "independent", "start"));
      out.push(tx("num", LX, 154, t.num(m.uind, 3) + " mm", "start"));
      out.push(tx("lab a", LX, 184, it("r") + " = " + t.num(m.r, 4), "start"));
      return out.join("");
    },
  };
})());
