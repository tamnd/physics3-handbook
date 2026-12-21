/* M1, chapter 12, fig:hohmann-transfer. The Hohmann transfer of figs/M1/m1-12-hohmann-transfer.py from the circle
   r1 = 1 to the circle r2 = q r1, in the units G M = 1 and r1 = 1, so the circular speed v1 at r1 is 1. hohmann() of
   _m1_12.py gives the two burns, dv1 = sqrt(2 q/(1 + q)) - 1 at P and dv2 = sqrt(1/q) (1 - sqrt(2/(1 + q))) at A, and
   the time of flight pi sqrt(a_t^3), here in units of the period 2 pi of the inner circle. The drawing has 38 px for
   r1 up to q = 2.5 and keeps the outer circle 95 px wide beyond; the arrows have 114 px for v1 at every q, 3 times the
   burns in the units of the drawing at the start, as in the still picture (K = 3). The start value q = 2.5 is the
   still picture. */
phbFigure("hohmann-transfer", (function () {
  var W = 300, H = 236, CX = 150, CY = 118, KV = 114;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  // an arrow straight up (dir = -1 in SVG y) or down (dir = 1) from (x, y), len px, with its head
  function arrow(x, y, len, dir) {
    var e = y + dir * len, b = e - dir * 7;
    return ln("vel", x, y, x, b) + '<polygon class="vel head" points="' + f(x) + "," + f(e) + " " + f(x - 3.5) + "," +
      f(b) + " " + f(x + 3.5) + "," + f(b) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = v.q, at = (1 + q) / 2;
      var dv1 = Math.sqrt(2 * q / (1 + q)) - 1, dv2 = Math.sqrt(1 / q) * (1 - Math.sqrt(2 / (1 + q)));
      return { q: q, dv1: dv1, dv2: dv2, dv: dv1 + dv2, tf: Math.pow(at, 1.5) / 2, say: "burns" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], q = v.q;
      var S = 95 / Math.max(q, 2.5), r1 = S, r2 = S * q, a = S * (1 + q) / 2, c = a - r1, b = Math.sqrt(a * a - c * c);
      var ex = CX - c;   // the centre of the transfer ellipse: the focus is at CX, P at CX + r1, A at CX - r2
      out.push('<circle class="line" cx="' + CX + '" cy="' + CY + '" r="' + f(r1) + '" fill="none"/>');
      out.push('<circle class="line" cx="' + CX + '" cy="' + CY + '" r="' + f(r2) + '" fill="none"/>');
      out.push('<path class="path" d="M' + f(CX + r1) + "," + CY + " A" + f(a) + "," + f(b) + " 0 0 0 " + f(CX - r2) + "," +
        CY + '"/>');
      out.push('<path class="alt" d="M' + f(CX - r2) + "," + CY + " A" + f(a) + "," + f(b) + " 0 0 0 " + f(CX + r1) + "," +
        CY + '"/>');
      out.push('<circle class="dot" cx="' + CX + '" cy="' + CY + '" r="3"/>');
      // the radii r1 at -60 degrees and r2 at -120 degrees (below the centre)
      var c1 = Math.cos(Math.PI / 3), s1 = Math.sin(Math.PI / 3);
      out.push(ln("muted", CX, CY, CX + r1 * c1, CY + r1 * s1), ln("muted", CX, CY, CX - r2 * c1, CY + r2 * s1));
      // r1 beside its radius, or past the inner circle when that is small; r2 past the outer circle, off the transfer
      var g1 = r1 >= 30 ? 0.5 * r1 : r1 + 14;
      out.push(tx("lab", CX + g1 * c1 + 5, CY + g1 * s1 + 4, it("r") + sub("1"), "start"));
      out.push(tx("lab", CX - (r2 + 10) * c1 - 2, CY + (r2 + 10) * s1 + 4, it("r") + sub("2"), "end"));
      // the two burns, along the motion
      out.push(arrow(CX + r1, CY, KV * m.dv1, -1), arrow(CX - r2, CY, KV * m.dv2, 1));
      var xl = r2 - r1 < 30 ? CX + r2 + 4 : CX + r1 + 5;   // the names at P go past the outer circle when it is close
      out.push(tx("lab", xl + 1, CY - KV * m.dv1 / 2 - 2, "\u0394" + it("v") + sub("1"), "start"));
      out.push(tx("lab", CX - r2 - 6, CY + KV * m.dv2 / 2 + 6, "\u0394" + it("v") + sub("2"), "end"));
      out.push('<circle class="dot-a" cx="' + f(CX + r1) + '" cy="' + CY + '" r="3"/>');
      out.push('<circle class="dot-a" cx="' + f(CX - r2) + '" cy="' + CY + '" r="3"/>');
      out.push(tx("lab", xl, CY + 14, it("P"), "start"));
      out.push(tx("lab", CX - r2 - 5, CY - 7, it("A"), "end"));
      return out.join("");
    },
  };
})());
