/* F4, chapter 11, fig:grn-image. A charge q = 1.0 nC at the height z0 above a grounded sheet, by eq:grn-image: the
   potential of q and of its image -q at the depth z0, with k = 8.988e9 N m^2/C^2. The reader sets z0 from 0.5 to
   3.0 cm. (a) A cut through the charge, x from -4 to 4 cm and z from -3 to 5 cm on one scale: the sheet (ground),
   the lines of equal potential above it at kq times 0.25, 0.5, 1 and 2 per cm (thin), found on rays from the charge
   by bisection, the charge (accent) and the image as a dashed circle. (b) The charge on the sheet, -sigma(s) =
   q z0/(2 pi (s^2 + z0^2)^(3/2)) in nC/cm^2 (eq:grn-surface-charge), against s from 0 to 6 cm, with the part within
   sqrt(3) z0, half of the charge, shaded. The readout gives -sigma at the foot, q/(2 pi z0^2), the radius sqrt(3) z0
   and the force of the image, k q^2/(2 z0)^2 (eq:grn-image-force). At the start, z0 = 1.0 cm, it is the still
   picture figs/F4/f4-11-image.py with z0 as the unit: 0.159 nC/cm^2 at the foot, and a force of 22.5 uN. */
phbFigure("grn-image", (function () {
  var W = 400, H = 240, KQ2 = 8.988e9 * 1e-18;
  var AX0 = 14, AX1 = 194, AZT = 5, AZB = -3, AT = 26, SC = (AX1 - AX0) / 8;     // (a) px per cm
  var BX0 = 250, BX1 = 388, BT = 30, BB = 200, SMAX = 6, YMAX = 0.65;              // (b)
  var LEVELS = [0.25, 0.5, 1, 2], NA = 144;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function clamp(x) { x = Number(x); return isNaN(x) ? 1 : Math.max(0.5, Math.min(3, x)); }
  function AX(x) { return AX0 + SC * (x + 4); }
  function AZ(z) { return AT + SC * (AZT - z); }
  function BX(s) { return BX0 + (BX1 - BX0) * s / SMAX; }
  function BY(y) { return BB - (BB - BT) * y / YMAX; }
  function sigma(s, z0) { return z0 / (2 * Math.PI * Math.pow(s * s + z0 * z0, 1.5)); }
  // the potential over kq, per cm, at (x, z) for q at (0, z0) and -q at (0, -z0)
  function pot(x, z, z0) { return 1 / Math.hypot(x, z - z0) - 1 / Math.hypot(x, z + z0); }
  function level(c, z0) {
    var segs = [], seg = [], k, a, lo, hi, mid, q, rmax, x, z, ok;
    for (k = 0; k <= NA; k++) {
      a = 2 * Math.PI * k / NA;
      rmax = Math.sin(a) < -1e-9 ? z0 / -Math.sin(a) : 40;
      lo = 1e-4; hi = rmax; ok = pot(hi * Math.cos(a), z0 + hi * Math.sin(a), z0) < c;
      if (ok) {
        for (q = 0; q < 50; q++) {
          mid = 0.5 * (lo + hi);
          if (pot(mid * Math.cos(a), z0 + mid * Math.sin(a), z0) > c) { lo = mid; } else { hi = mid; }
        }
        x = lo * Math.cos(a); z = z0 + lo * Math.sin(a);
        ok = Math.abs(x) <= 4 && z <= AZT;
      }
      if (ok) { seg.push(f(AX(x)) + "," + f(AZ(z))); } else if (seg.length) { segs.push(seg); seg = []; }
    }
    if (seg.length) { segs.push(seg); }
    return segs;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z0 = clamp(v.z0);
      return { foot: 1 / (2 * Math.PI * z0 * z0), half: Math.sqrt(3) * z0, force: 1e6 * KQ2 / Math.pow(0.02 * z0, 2),
        say: z0 < 1 ? "near" : (z0 > 2 ? "far" : "mid") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var z0 = clamp(v.z0), pts = [], area = [], k, s, h = Math.sqrt(3) * z0;
      // (a) the cut through the charge
      LEVELS.forEach(function (c) {
        level(c, z0).forEach(function (seg) { out.push('<polyline class="line" points="' + seg.join(" ") + '"/>'); });
      });
      out.push(ln("ground", AX(-4), AZ(0), AX(4), AZ(0)));
      for (k = 0; k <= 16; k++) { out.push(ln("grid", AX(-4 + k / 2), AZ(0), AX(-4 + k / 2) - 5, AZ(0) + 6)); }
      out.push('<circle class="ref" cx="' + f(AX(0)) + '" cy="' + f(AZ(-z0)) + '" r="5"/>');
      out.push(tx("lab", AX(0) + 9, AZ(-z0) + 4, "−" + it("q"), "start"));
      out.push('<circle class="dot-a" cx="' + f(AX(0)) + '" cy="' + f(AZ(z0)) + '" r="5"/>');
      out.push(tx("lab a", AX(0) + 9, AZ(z0) - 6, it("q"), "start"));
      out.push(ln("tick", AX(-3.6), AZ(0), AX(-3.6), AZ(z0)));
      out.push(tx("lab", AX(-3.5), AZ(z0 / 2) + 4, it("z") + "<tspan class=\"sub\">0</tspan>", "start"));
      out.push(tx("lab", AX(4), AZ(0) + 20, "φ = 0", "end"));
      // (b) the charge on the sheet
      out.push(ln("axis", BX0, BB, BX1 + 6, BB), ln("axis", BX0, BB, BX0, BT - 6));
      [0, 2, 4, 6].forEach(function (x) {
        out.push(ln("tick", BX(x), BB, BX(x), BB - 4), tx("num", BX(x), BB + 13, tr.num(x, 0)));
      });
      [0, 0.2, 0.4, 0.6].forEach(function (y) {
        out.push(ln("tick", BX0, BY(y), BX0 + 4, BY(y)), tx("num", BX0 - 4, BY(y) + 3.5, tr.num(y, 1), "end"));
      });
      out.push(tx("lab", BX1, BB + 27, it("s") + " (cm)", "end"));
      out.push(tx("lab", BX0 + 6, BT - 10, "−" + it("σ") + " (nC/cm²)", "start"));
      for (k = 0; k <= 240; k++) {
        s = SMAX * k / 240;
        pts.push(f(BX(s)) + "," + f(BY(sigma(s, z0))));
        if (s <= h) { area.push(f(BX(s)) + "," + f(BY(sigma(s, z0)))); }
      }
      area.push(f(BX(h)) + "," + f(BY(sigma(h, z0))), f(BX(h)) + "," + f(BY(0)), f(BX(0)) + "," + f(BY(0)));
      out.push('<polygon class="fill-a" points="' + area.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(BX(0)) + '" cy="' + f(BY(m.foot)) + '" r="3"/>');
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      out.push(tx("lab a", AX1, 14, it("z") + '<tspan class="sub">0</tspan> = ' + tr.num(z0, 1) + " cm", "end"));
      return out.join("");
    },
  };
})());
