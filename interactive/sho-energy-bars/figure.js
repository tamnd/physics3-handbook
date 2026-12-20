/* M2, chapter 1, fig:sho-energy-bars. The block of ex:sho-pull-push, m = 0.50 kg on a spring of k = 20 N/m, moves
   as x = A cos(2 pi t/T). Its kinetic energy is K = E sin^2(2 pi t/T) and the energy of the spring U = E cos^2, with
   E = kA^2/2 (@eq:sho-energy). Top left: the wall, the spring and the block, with the turning points as ticks under the
   floor and the middle dashed, and the velocity as an arrow over the block. Right: the bars of K and U and the total E dashed;
   when A is not the start value, the total of the start, 19.0 mJ, is a light line. Bottom left: K and U as parts of
   E over one period, the eight moments of the still picture figs/M2/m2-01-energy-bars.py as grey rings, and the live
   moment in the accent. */
phbFigure("sho-energy-bars", (function () {
  var W = 340, H = 212;
  var K_SPRING = 20, MASS = 0.5, W0 = Math.sqrt(K_SPRING / MASS), A_START = 4.36;
  var XC = 152, PXC = 7, FLOOR = 64, BS = 24;          // the block: centre at rest, px per cm, the floor, its side
  var BX0 = 258, BASE = 156, MJ = 3;                   // the bars: left end, the line of zero, px per mJ
  var SX0 = 40, SX1 = 220, SY0 = 190, SY1 = 110;       // the strip of one period: t/T = 0..1, energy 0..E

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function IT(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function arrow(c, x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy);
    if (L < 1.5) return "";
    var ux = dx / L, uy = dy / L, h = Math.min(6, 0.6 * L), bx = x2 - h * ux, by = y2 - h * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 2.6 * uy) + "," + f(by + 2.6 * ux) + " " + f(bx + 2.6 * uy) + "," + f(by - 2.6 * ux) + '"/>';
  }
  // a spring of 9 coils from x1 to x2 at the height y
  function spring(x1, x2, y) {
    var pts = [f(x1) + "," + f(y)], lead = 5, n = 18, k, L = x2 - x1 - 2 * lead;
    pts.push(f(x1 + lead) + "," + f(y));
    for (k = 1; k < n; k++) pts.push(f(x1 + lead + L * k / n) + "," + f(y + (k % 2 ? -5 : 5)));
    pts.push(f(x2 - lead) + "," + f(y), f(x2) + "," + f(y));
    return '<polyline class="line" style="stroke-width:1.1" points="' + pts.join(" ") + '"/>';
  }
  function SX(u) { return SX0 + (SX1 - SX0) * u; }
  function SY(e) { return SY0 - (SY0 - SY1) * e; }
  function strip(c, g) {
    var pts = [], k;
    for (k = 0; k <= 120; k++) pts.push(f(SX(k / 120)) + "," + f(SY(g(2 * Math.PI * k / 120))));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function cos2(u) { var c = Math.cos(u); return c * c; }
  function sin2(u) { var s = Math.sin(u); return s * s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = 2 * Math.PI * v.tau, c = Math.cos(u), s = Math.sin(u);
      var E = 0.5 * K_SPRING * Math.pow(v.A / 100, 2) * 1000;           // mJ
      var K = Math.abs(s) < 1e-12 ? 0 : E * s * s, U = Math.abs(c) < 1e-12 ? 0 : E * c * c;
      var say = K === 0 ? "turn" : U === 0 ? "middle" : Math.abs(K - U) < 1e-9 * E ? "equal" : "share";
      return { x: Math.abs(c) < 1e-12 ? 0 : v.A * c, v: -v.A / 100 * W0 * s, K: K, U: U, E: E,
               Kp: Math.round(100 * K / E), Up: Math.round(100 * U / E), say: say };
    },
    draw: function (v, m, t) {
      var out = [rect("bg", 0, 0, W, H)], k;
      // the wall, the floor, the middle and the turning points
      out.push(ln("line", 14, 24, 14, FLOOR), ln("line", 14, FLOOR, 236, FLOOR));
      for (k = 0; k < 5; k++) out.push(ln("tick", 14, 30 + 8 * k, 8, 36 + 8 * k));
      out.push(ln("ref", XC, 20, XC, FLOOR + 4));
      var xa = PXC * v.A;
      out.push(ln("tick", XC - xa, FLOOR, XC - xa, FLOOR + 5), ln("tick", XC + xa, FLOOR, XC + xa, FLOOR + 5));
      out.push(tx("num", XC, FLOOR + 15, "0"));
      if (xa >= 14) {
        out.push(tx("num", XC - xa, FLOOR + 15, "−" + IT("A")), tx("num", XC + xa, FLOOR + 15, IT("A")));
      }
      // the spring and the block, and the velocity over the block (70 px for 1 m/s)
      var bc = XC + PXC * m.x;
      out.push(spring(14, bc - BS / 2, FLOOR - BS / 2));
      out.push(rect("body", bc - BS / 2, FLOOR - BS, BS, BS));
      var vl = 70 * m.v;
      if (Math.abs(vl) >= 3) {
        out.push(arrow("vel", bc, FLOOR - BS - 7, bc + vl, FLOOR - BS - 7));
        out.push(tx("lab it", bc + vl + (vl > 0 ? 7 : -7), FLOOR - BS - 3, "v", vl > 0 ? "start" : "end"));
      }
      // the bars of K and U, the total E dashed, and the total of the start as a light line
      var KX = BX0 + 10, UX = BX0 + 42, BW = 20, yE = BASE - MJ * m.E;
      var E0 = 0.5 * K_SPRING * Math.pow(A_START / 100, 2) * 1000;
      if (Math.abs(v.A - A_START) > 1e-9) out.push(ln("grid", BX0 + 4, BASE - MJ * E0, BX0 + 68, BASE - MJ * E0));
      out.push(rect("fill-a", KX, BASE - MJ * m.K, BW, MJ * m.K), rect("fill-ink", UX, BASE - MJ * m.U, BW, MJ * m.U));
      out.push(ln("axis", BX0 + 4, BASE, BX0 + 68, BASE), ln("ref", BX0 + 4, yE, BX0 + 68, yE));
      out.push(tx("lab it", BX0, yE + 4, "E", "end"));
      out.push(tx("lab it", KX + BW / 2, BASE + 13, "K"), tx("lab it", UX + BW / 2, BASE + 13, "U"));
      // the strip of one period: U solid, K dashed, the mean E/2 dashed
      out.push(ln("axis", SX0, SY0, SX1 + 4, SY0), ln("axis", SX0, SY0, SX0, SY1 - 4));
      out.push(ln("grid", SX0, SY(1), SX1, SY(1)), ln("ref", SX0, SY(0.5), SX1, SY(0.5)));
      out.push(tx("num", SX0 - 4, SY(0) + 3.5, "0", "end"), tx("num", SX0 - 4, SY(1) + 3.5, IT("E"), "end"),
        tx("num", SX0 - 4, SY(0.5) + 3.5, IT("E") + "/2", "end"));
      out.push(tx("num", SX(0), SY0 + 13, "0"), tx("num", SX(0.5), SY0 + 13, IT("T") + "/2"),
        tx("num", SX(1), SY0 + 13, IT("T")), tx("lab it", SX1 + 16, SY0 + 13, "t", "start"));
      out.push(strip("line", cos2), strip("alt", sin2));
      out.push(tx("lab it", SX1 + 6, SY(1) + 4, "U", "start"), tx("lab it", SX1 + 6, SY(0) - 3, "K", "start"));
      for (k = 0; k < 8; k++) {
        var u = 2 * Math.PI * k / 8;
        if (Math.abs(k / 8 - v.tau) < 1e-9) continue;
        out.push('<circle class="muted" cx="' + f(SX(k / 8)) + '" cy="' + f(SY(cos2(u))) + '" r="2.4"/>');
        out.push('<circle class="muted" cx="' + f(SX(k / 8)) + '" cy="' + f(SY(sin2(u))) + '" r="2.4"/>');
      }
      var ut = 2 * Math.PI * v.tau;
      out.push(ln("muted", SX(v.tau), SY0, SX(v.tau), SY1 - 4));
      out.push('<circle class="dot" cx="' + f(SX(v.tau)) + '" cy="' + f(SY(cos2(ut))) + '" r="3"/>');
      out.push('<circle class="dot-a" cx="' + f(SX(v.tau)) + '" cy="' + f(SY(sin2(ut))) + '" r="3.2"/>');
      return out.join("");
    },
  };
})());
