/* F2, chapter 1, fig:msr-kibble. The two modes of a Kibble balance side by side, as a schematic like
   figs/F2/f2-01-kibble.py. (a) The weighing mode: the mass on the pan hangs from the coil in the gap of the magnet;
   the weight mg points down and the force BLI on the coil points up, both 3.5 px a newton. (b) The moving mode: the pan
   is empty, the coil moves up at v (12 px for 1 mm/s), and a voltmeter reads U. The numbers under each panel follow the
   sliders; at the start values they are those of ex:msr-kibble-power. */
phbFigure("kibble-balance", (function () {
  var W = 360, H = 238, PN = 3.5, PV = 12;
  var MT = 142, MB = 176, CY = 148, CH = 10, TOPC = 134, PAN = 72;   // the magnet, the coil, its former and the pan
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  // a vertical arrow from y0 to y1 at x, with its head at y1 (only the head when the arrow is shorter than it)
  function arrow(c, x, y0, y1) {
    var s = y1 < y0 ? 1 : -1;
    return (Math.abs(y1 - y0) > 8 ? ln(c, x, y0, x, y1 + s * 5) : "") + '<path class="' + c + ' head" d="M' + f(x) + "," + f(y1) + " L" + f(x - 4) +
      "," + f(y1 + s * 7) + " L" + f(x + 4) + "," + f(y1 + s * 7) + ' Z"/>';
  }
  // the magnet in cross-section (an outer wall, a centre pole and a base, with a ring gap between them), the coil in
  // the gap on its former and the hanger up to the pan, at the centre cx
  function frame(cx) {
    return rect("ground", cx - 50, MT, 16, MB - MT) + rect("ground", cx + 34, MT, 16, MB - MT) +
      rect("ground", cx - 14, MT, 28, MB - MT) + rect("ground", cx - 50, MB - 8, 100, 8) +
      rect("body", cx - 30, CY, 12, CH) + rect("body", cx + 18, CY, 12, CH) +
      '<polyline class="line" points="' + f(cx - 24) + "," + f(CY) + " " + f(cx - 24) + "," + f(TOPC) + " " +
      f(cx + 24) + "," + f(TOPC) + " " + f(cx + 24) + "," + f(CY) + '"/>' +
      ln("line", cx, TOPC, cx, PAN) + ln("line", cx - 26, PAN, cx + 26, PAN);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var P = v.m * v.g * v.v;                 // kg m/s^2 times mm/s is mW
      var BL = v.U / (v.v * 1e-3), I = P / v.U;  // T m, and mW/V is mA
      return { P: P, BL: BL, I: I, F: BL * I * 1e-3, say: "balance" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var A = 92, B = 272, L = PN * m.F;
      // (a) the weighing mode: the mass, its weight and the force on the coil
      out.push(frame(A), rect("fill-ink", A - 13, PAN - 22, 26, 22), tx("lab", A, PAN - 27, it("m")));
      out.push(arrow("force", A + 36, PAN - 8, PAN - 8 + L), tx("lab a", A + 42, PAN - 8 + L / 2 + 4, it("mg"), "start"));
      out.push(arrow("vel", A - 60, TOPC, TOPC - L), tx("lab", A - 66, TOPC - L / 2 + 4, it("BLI"), "end"));
      out.push(tx("lab", A, 24, vi ? "(a) chế độ cân" : "(a) weighing mode"));
      out.push(tx("num", A, MB + 16, it("I") + " = " + t.num(m.I, 3) + " mA"));
      out.push(tx("num", A, MB + 30, it("BLI") + " = " + it("mg") + " = " + t.num(m.F, 3) + " N"));
      // (b) the moving mode: the empty pan, the speed of the coil and the voltmeter
      out.push(frame(B), arrow("vel", B + 60, TOPC, TOPC - PV * v.v));
      out.push(tx("lab", B + 66, TOPC - PV * v.v / 2 + 4, it("v"), "start"));
      out.push('<circle class="body" cx="' + f(B - 58) + '" cy="' + f(PAN + 26) + '" r="12"/>',
        tx("lab", B - 58, PAN + 30, "V"));
      out.push('<polyline class="muted" points="' + f(B - 30) + "," + f(CY + 5) + " " + f(B - 58) + "," + f(CY + 5) + " " +
        f(B - 58) + "," + f(PAN + 38) + '"/>');
      out.push(tx("lab", B, 24, vi ? "(b) chế độ chuyển động" : "(b) moving mode"));
      out.push(tx("num", B - 58, PAN + 4, it("U") + " = " + t.num(v.U, 2) + " V"));
      out.push(tx("num", B, MB + 16, it("v") + " = " + t.num(v.v, 1) + " mm/s"));
      out.push(tx("num", B, MB + 30, it("BL") + " = " + it("U") + "/" + it("v") + " = " + t.num(m.BL, 1) + " T m"));
      // the power, the same in both modes
      out.push(ln("grid", W / 2, 34, W / 2, MB + 4));
      out.push(tx("lab a", W / 2, H - 8, it("P") + " = " + it("mgv") + " = " + it("UI") + " = " + t.num(m.P, 3) + " mW"));
      return out.join("");
    },
  };
})());
