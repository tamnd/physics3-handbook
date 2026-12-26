/* R1, chapter 3, fig:tdl-terrell. A cube of side L0 passes at beta c a camera far to one side of its path, at the same height, as
   figs/R1/r1-03-terrell.py and eq:tdl-terrell-widths. (a) From above, with the camera far away beyond the bottom of the drawing: the cube, contracted to L0/gamma, when the
   light leaves its near face, and dashed the cube L0/c earlier, when the light leaves the far edge of its rear face.
   The slanted line joins the points at which the light of the rear face leaves; from there it goes straight down
   the drawing to the camera. (b) The photograph: the rear
   face beta L0 wide beside the near face L0/gamma wide, the faces of a cube at rest turned by asin(beta). The scale
   is 110 px for L0 in both panels. The reader sets beta; the start value 0.8 is the still picture. */
phbFigure("tdl-terrell", (function () {
  var W = 500, H = 250, L = 110, GY = 170, XA = 150, XB = 385, YD = 206;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dx="1.5" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function box(c, x0, y0, x1, y1, extra) {
    return '<polygon class="' + c + '"' + (extra || "") + ' points="' + f(x0) + "," + f(y0) + " " + f(x1) + "," + f(y0) + " " + f(x1) +
      "," + f(y1) + " " + f(x0) + "," + f(y1) + '"/>';
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"/>' +
      '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3.5 * uy) + "," +
      f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  // a dimension line from x0 to x1 at the height y, with the label s under it; nothing when it is too short
  function dim(x0, x1, y, s) {
    if (x1 - x0 < 2) { return ""; }
    return ln("muted", x0, y, x1, y) + ln("muted", x0, y - 4, x0, y + 4) + ln("muted", x1, y - 4, x1, y + 4) +
      tx("lab", (x0 + x1) / 2, y + 16, s);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b);
      return { gamma: g, near: 1 / g, rear: b, alpha: Math.asin(b) * 180 / Math.PI, say: "turned" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = t.num, out = [];
      var wn = L * m.near, wr = L * m.rear, l0 = it("L") + sub("0");
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // (a) from above
      out.push(tx("lab", XA, 18, vi ? "nhìn từ trên xuống" : "from above"));
      if (wr > 1) { out.push(box("ref", XA - wr, GY - L, XA - wr + wn, GY)); }
      out.push(box("soft", XA, GY - L, XA + wn, GY));
      out.push(ln("path", XA, GY, XA - wr, GY - L));
      [[XA - wr, GY - L], [XA, GY], [XA + wn, GY]].forEach(function (p) {
        out.push(ln("muted", p[0], p[1], p[0], YD - 8));
      });
      out.push(arrow("vel", XA + 4, GY - L - 14, XA + 50, GY - L - 14));
      out.push(tx("lab", XA + 56, GY - L - 10, n(m.rear, 2) + it("c"), "start"));
      out.push(dim(XA - wr, XA, YD, n(m.rear, 2) + l0));
      out.push(dim(XA, XA + wn, YD, n(m.near, 2) + l0));
      // (b) the photograph
      out.push(tx("lab", XB, 18, vi ? "bức ảnh" : "the photograph"));
      if (wr > 1) { out.push(box("fill-a", XB - wr, GY - L, XB, GY, ' fill-opacity="0.3" style="stroke:var(--ink, #1a1a1a);stroke-width:1"')); }
      out.push(box("soft", XB, GY - L, XB + wn, GY));
      out.push(tx("lab", XB + wn / 2, GY - L - 8, vi ? "mặt gần" : "near"));
      if (wr > 20) { out.push(tx("lab", XB - wr / 2, GY + 16, vi ? "mặt sau" : "rear")); }
      out.push(tx("lab", XB, H - 12, (vi ? "như khối đứng yên xoay " : "like a cube at rest turned by ") +
        n(m.alpha, 1) + "°"));
      return out.join("");
    },
  };
})());
