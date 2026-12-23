/* F2, chapter 8, fig:cmb-difference. Two results of g, x_1 (the phone pendulum) and x_2 (the falling ball), with their
   standard uncertainties and the correlation coefficient r of the error they share; computed from a formula, not
   simulated. The covariance is r u_1 u_2, u^2(d) = u_1^2 + u_2^2 - 2 r u_1 u_2 (eq:cmb-u-difference) and
   zeta = (x_2 - x_1)/u(d) (eq:cmb-zeta). Top: the two results with bars of +-u on a line from 9.60 to 9.90 m/s^2.
   Bottom: the difference d with a bar of +-2u(d), once with r = 0 (dashed, grey) and once with the r of the slider
   (accent), against a dashed line at zero, on a line from -0.40 to 0.40 m/s^2. At the start, x_1 = 9.8085,
   u_1 = 0.0193, x_2 = 9.6905, u_2 = 0.0290 and r = 0.035, the two bars are panels (a) and (b) of the still picture
   figs/F2/f2-08-difference.py: u(d) = 0.0348 and 0.0342 m/s^2, zeta = -3.39 and -3.45. */
phbFigure("compatibility", (function () {
  var W = 400, H = 244, X0 = 40, X1 = 380;
  var TLO = 9.60, THI = 9.90, DLO = -0.40, DHI = 0.40;
  var Y1 = 44, Y2 = 66, YT = 88, YI = 148, YC = 176, YD = 198;
  function f(x) { return Number(x).toFixed(2); }
  function clamp(p) { return Math.max(X0 - 6, Math.min(X1 + 6, p)); }
  function XT(x) { return clamp(X0 + (x - TLO) / (THI - TLO) * (X1 - X0)); }
  function XD(x) { return clamp(X0 + (x - DLO) / (DHI - DLO) * (X1 - X0)); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // a bar from a to b (already in px) at the height y, with end caps
  function bar(c, a, b, y) {
    return ln(c, a, y, b, y) + ln(c, a, y - 4, a, y + 4) + ln(c, b, y - 4, b, y + 4);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u1 = Math.max(0, v.u1), u2 = Math.max(0, v.u2), r = Math.max(-1, Math.min(1, v.r));
      var cov = r * u1 * u2, d = v.x2 - v.x1;
      var uind = Math.sqrt(u1 * u1 + u2 * u2), ud = Math.sqrt(Math.max(0, u1 * u1 + u2 * u2 - 2 * cov));
      var zeta = ud > 0 ? d / ud : null, zind = uind > 0 ? d / uind : null;
      var az = zeta === null ? null : Math.abs(zeta);
      return { d: d, cov: cov, ud: ud, uind: uind, zeta: zeta, zind: zind, lim: 2 * ud, ad: Math.abs(d),
        say: az !== null && az <= 2 ? "compatible" : "conflict" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // top: the two results
      out.push(tx("lab", 8, 16, vi ? "Hai kết quả của " + it("g") + ", mỗi kết quả ± " + it("u")
        : "Two results for " + it("g") + ", each ± " + it("u"), "start"));
      out.push(ln("axis", X0, YT, X1, YT));
      for (var k = 0; k <= 6; k++) {
        var gx = TLO + 0.05 * k;
        out.push(ln("tick", XT(gx), YT, XT(gx), YT + 4), tx("num", XT(gx), YT + 15, t.num(gx, 2)));
      }
      out.push(tx("num", X1, YT - 5, "m/s²", "end"));
      out.push(bar("line", XT(v.x1 - v.u1), XT(v.x1 + v.u1), Y1),
        '<circle class="dot" cx="' + f(XT(v.x1)) + '" cy="' + Y1 + '" r="3"/>');
      out.push(bar("line", XT(v.x2 - v.u2), XT(v.x2 + v.u2), Y2),
        '<circle class="dot" cx="' + f(XT(v.x2)) + '" cy="' + Y2 + '" r="3"/>');
      // a name goes right of its bar, or left of it when the right has no room
      function name(x, u, y, s) {
        var r = XT(x + u) + 6;
        return r + 84 <= W - 4 ? tx("lab", r, y + 4, s, "start") : tx("lab", XT(x - u) - 6, y + 4, s, "end");
      }
      out.push(name(v.x1, v.u1, Y1, it("x") + sub("1") + (vi ? " con lắc" : " pendulum")));
      out.push(name(v.x2, v.u2, Y2, it("x") + sub("2") + (vi ? " bi rơi" : " falling ball")));
      // bottom: the difference with +-2u(d), independent and with r
      out.push(tx("lab", 8, 120, vi ? "Hiệu " + it("d") + " = " + it("x") + sub("2") + " − " + it("x") + sub("1") +
        ", vạch ± 2" + it("u") + "(" + it("d") + ")" : "The difference " + it("d") + " = " + it("x") + sub("2") +
        " − " + it("x") + sub("1") + ", bar ± 2" + it("u") + "(" + it("d") + ")", "start"));
      out.push(ln("ref", XD(0), 128, XD(0), YD));
      out.push(ln("axis", X0, YD, X1, YD));
      for (var j = -4; j <= 4; j++) {
        out.push(ln("tick", XD(0.1 * j), YD, XD(0.1 * j), YD + 4));
        if (j % 2 === 0) out.push(tx("num", XD(0.1 * j), YD + 15, t.num(0.1 * j, 1)));
      }
      out.push(tx("num", X1, YD - 5, "m/s²", "end"));
      out.push(bar("alt", XD(m.d - 2 * m.uind), XD(m.d + 2 * m.uind), YI),
        '<circle class="dot" cx="' + f(XD(m.d)) + '" cy="' + YI + '" r="3"/>');
      out.push(bar("path", XD(m.d - m.lim), XD(m.d + m.lim), YC),
        '<circle class="dot-a" cx="' + f(XD(m.d)) + '" cy="' + YC + '" r="3.4"/>');
      // each label sits on its own row above its bar, at the left end, clear of the bar and of the line at zero
      function side(y, c, s) { return tx(c, X0, y - 10, s, "start"); }
      out.push(side(YI, "num", it("r") + " = 0: " +
        it("ζ") + " = " + (m.zind === null ? "−" : t.num(m.zind, 2))));
      out.push(side(YC, "lab a", it("r") + " = " + t.num(v.r, 3) +
        ": " + it("ζ") + " = " + (m.zeta === null ? "−" : t.num(m.zeta, 2))));
      out.push(tx("lab", W - 8, H - 8, m.say === "compatible" ? (vi ? "tương thích: |ζ| ≤ 2" : "compatible: |ζ| ≤ 2")
        : (vi ? "không tương thích: |ζ| > 2" : "not compatible: |ζ| > 2"), "end"));
      return out.join("");
    },
  };
})());
