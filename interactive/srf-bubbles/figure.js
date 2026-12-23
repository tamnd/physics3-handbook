/* B1, chapter 8, fig:srf-two-bubbles. Two soap bubbles on the two ends of one tube, with a tap in the middle. The
   reader sets the two radii. A soap film has two surfaces, so the pressure in a bubble is above the air outside by
   dp = 4 gamma/R (eq:srf-bubble), with gamma = 0.0370 N/m for soap water: 14.8 Pa at 1 cm and 7.4 Pa at 2 cm. The
   arrow in the tube points from the higher pressure to the lower one, the way the air goes when the tap opens: the
   smaller bubble empties into the larger. The bubbles are drawn to scale, 30 px for each centimetre. */
phbFigure("srf-bubbles", (function () {
  var GAM = 0.0370, W = 480, H = 250, YC = 118, X1 = 118, X2 = 362, PXC = 30, TH = 7;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p1 = 4 * GAM / (v.r1 / 100), p2 = 4 * GAM / (v.r2 / 100), dp = p1 - p2;
      return { p1: p1, p2: p2, dp: Math.abs(dp), say: Math.abs(dp) < 1e-9 ? "equal" : dp > 0 ? "left" : "right" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a1 = v.r1 * PXC, a2 = v.r2 * PXC, xa = X1 + a1 - 3, xb = X2 - a2 + 3, xm = (X1 + X2) / 2;
      out.push('<rect class="body" x="' + f(xa) + '" y="' + f(YC - TH) + '" width="' + f(xb - xa) + '" height="' +
        f(2 * TH) + '"/>');
      out.push(circ("soft", X1, YC, a1), circ("soft", X2, YC, a2));
      // the tap: a disc on the tube with its handle
      out.push(ln("line", xm, YC - TH - 12, xm, YC - TH), circ("body", xm, YC - TH - 14, 3));
      if (m.say !== "equal") {
        var d = m.say === "left" ? 1 : -1, x0 = xm - 22 * d, x1 = xm + 22 * d;
        out.push(ln("force", x0, YC, x1 - 7 * d, YC));
        out.push('<polygon class="force head" points="' + f(x1) + "," + f(YC) + " " + f(x1 - 8 * d) + "," + f(YC - 4) +
          " " + f(x1 - 8 * d) + "," + f(YC + 4) + '"/>');
        out.push(tx("lab a", xm, YC + TH + 16, vi ? "không khí" : "air"));
      }
      out.push(tx("lab", X1, YC - a1 - 8, it("R") + sub("1", " = " + t.num(v.r1, 1) + " cm")));
      out.push(tx("lab", X2, YC - a2 - 8, it("R") + sub("2", " = " + t.num(v.r2, 1) + " cm")));
      out.push(tx("lab", X1, YC + a1 + 18, "Δ" + it("p") + sub("1", " = " + t.num(m.p1, 1) + " Pa")));
      out.push(tx("lab", X2, YC + a2 + 18, "Δ" + it("p") + sub("2", " = " + t.num(m.p2, 1) + " Pa")));
      return out.join("");
    },
  };
})());
