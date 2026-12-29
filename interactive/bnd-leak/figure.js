/* E4, chapter 1, fig:bnd-leak. A slot of width w in a thick grounded plate, its mouth at V0, and a round hole of
   the same diameter (a pipe of radius a = w/2). The reader sets w from 2 to 20 mm. (a) The cut across the slot, x
   from -12 to 12 mm and the depth z from 0 to 18 mm downward, on one scale: the plate (ground) and the
   equipotentials 0.1 to 0.9 V0 of the closed form V = (2 V0/pi) arctan(sin(pi x'/w)/sinh(pi z/w)), x' = x + w/2,
   drawn as z = (w/pi) asinh(sin(pi x'/w)/tan(pi V/2 V0)). (b) log10 of the field on the centre line against z from 0
   to 50 mm: the slot e^(-pi z/w) (dashed) and the pipe e^(-2.405 z/a) (ink), the level 10^-3 (dotted) and dots
   where each reaches it, at w ln 1000/pi and a ln 1000/2.405. At the start, w = 10 mm, it is the still picture
   figs/E4/e4-01-leak.py: 22.0 and 14.4 mm. */
phbFigure("bnd-leak", (function () {
  var W = 400, H = 240, L3 = Math.log(1000);
  var AX0 = 12, AX1 = 204, AT = 40, SC = (AX1 - AX0) / 24, ZM = 18;              // (a) px per mm
  var BX0 = 252, BX1 = 388, BT = 34, BB = 196, ZB = 50;                           // (b)

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + "</tspan>"; }
  function rect(c, x0, y0, x1, y1) {
    return '<rect class="' + c + '" x="' + f(x0) + '" y="' + f(y0) + '" width="' + f(x1 - x0) + '" height="' +
      f(y1 - y0) + '"/>';
  }
  function clamp(x) { x = Number(x); return isNaN(x) ? 10 : Math.max(2, Math.min(20, x)); }
  function PX(x) { return (AX0 + AX1) / 2 + SC * x; }
  function PZ(z) { return AT + SC * z; }
  function BX(z) { return BX0 + (BX1 - BX0) * z / ZB; }
  function BY(y) { return BT + (BB - BT) * (-y) / 4; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = clamp(v.w);
      return { slot: w * L3 / Math.PI, pipe: w / 2 * L3 / 2.405, say: w < 5 ? "narrow" : (w > 14 ? "wide" : "mid") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var w = clamp(v.w), j, k, c, t, z, pts, lev;
      // (a) the cut across the slot
      out.push(rect("ground", PX(-12), PZ(0), PX(-w / 2), PZ(ZM)), rect("ground", PX(w / 2), PZ(0), PX(12), PZ(ZM)));
      for (k = 1; k <= 9; k++) {
        lev = k / 10; t = Math.tan(Math.PI * lev / 2); pts = [];
        for (j = 1; j < 120; j++) {
          c = w * j / 120;
          z = w / Math.PI * Math.asinh(Math.sin(Math.PI * c / w) / t);
          if (z <= ZM) { pts.push(f(PX(c - w / 2)) + "," + f(PZ(z))); }
        }
        if (pts.length > 1) {
          out.push('<polyline class="' + "muted" + '" points="' + pts.join(" ") + '"/>');
        }
      }
      out.push(ln("path", PX(-w / 2), PZ(0), PX(w / 2), PZ(0)));
      out.push(tx("lab a", PX(0), PZ(0) - 6, it("V") + sub("0")));
      out.push(ln("tick", PX(-w / 2), PZ(ZM) + 6, PX(w / 2), PZ(ZM) + 6));
      out.push(tx("lab", PX(0), PZ(ZM) + 19, it("w") + " = " + tr.num(w, 1) + " mm"));
      out.push(ln("axis", PX(12) + 4, PZ(0), PX(12) + 4, PZ(ZM)));
      [0, 5, 10, 15].forEach(function (x) {
        out.push(ln("tick", PX(12) + 4, PZ(x), PX(12) + 8, PZ(x)),
          tx("num", PX(12) + 11, PZ(x) + 3.5, tr.num(x, 0), "start"));
      });
      out.push(tx("num", PX(12) + 4, PZ(ZM) + 14, it("z") + " (mm)", "end"));
      // (b) the field on the centre line
      out.push(ln("axis", BX0, BB, BX1 + 6, BB), ln("axis", BX0, BB, BX0, BT - 6));
      [0, 10, 20, 30, 40, 50].forEach(function (x) {
        out.push(ln("tick", BX(x), BB, BX(x), BB - 4), tx("num", BX(x), BB + 13, tr.num(x, 0)));
      });
      [0, -1, -2, -3, -4].forEach(function (y) {
        out.push(ln("tick", BX0, BY(y), BX0 + 4, BY(y)),
          tx("num", BX0 - 4, BY(y) + 3.5, y === 0 ? "1" : "10" + sup("−" + (-y)), "end"));
      });
      out.push(tx("lab", BX1, BB + 27, it("z") + " (mm)", "end"));
      out.push(tx("lab", BX0 + 6, BT - 12, it("E") + "/" + it("E") + sub("mouth"), "start"));
      out.push(ln("grid", BX0, BY(-3), BX1, BY(-3)));
      function curve(rate) {
        var zend = Math.min(ZB, 4 * Math.LN10 / rate);
        return [BX(0), BY(0), BX(zend), BY(-rate * zend / Math.LN10)];
      }
      c = curve(Math.PI / w); out.push(ln("alt", c[0], c[1], c[2], c[3]));
      c = curve(2.405 / (w / 2)); out.push(ln("line", c[0], c[1], c[2], c[3]));
      if (m.slot <= ZB) { out.push('<circle class="dot" cx="' + f(BX(m.slot)) + '" cy="' + f(BY(-3)) + '" r="3"/>'); }
      out.push('<circle class="dot" cx="' + f(BX(m.pipe)) + '" cy="' + f(BY(-3)) + '" r="3"/>');
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      return out.join("");
    },
  };
})());
