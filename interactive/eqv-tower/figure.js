/* R1, chapter 12, fig:eqv-tower. Gamma rays climb a tower of height h, as in figs/R1/r1-12-tower.py. Left, the
   tower drawn to scale against the 100 m of the slider, with the source at the foot, the absorber at the top and
   a dashed ray between them. Right, the fractional shift gh/c^2 in parts in 10^15 against h from 0 to 100 m
   (eq:eqv-shift), a straight line, with a dot at the slider and a dotted mark at the 22.5 m of the tower at
   Harvard. The readouts give gh/c in um/s, the energy 14.4 keV x gh/c^2 in 10^-11 eV and the gain of a clock at
   the top in a year of 3.15576e7 s in ns. The start is h = 22.5 m. */
phbFigure("eqv-tower", (function () {
  var W = 460, H = 300;
  var C = 299792458, G = 9.81, YEAR = 3.15576e7;
  var GY = 262, TX0 = 46, TX1 = 92, TS = 2.1;           // the ground, the tower and its pixels per metre
  var PX0 = 206, PX1 = 436, PY1 = 50, SM = 12;          // the plot: h 0..100 across, shift 0..12 up
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, hd, x1, y1, x2, y2, extra) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 8) return "";
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + hd + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  function px(h) { return PX0 + (PX1 - PX0) * h / 100; }
  function py(s) { return GY - (GY - PY1) * s / SM; }
  function model(h) {
    var s = G * h / (C * C);
    return { shift: s * 1e15, speed: G * h / C * 1e6, energy: 14.4e3 * s * 1e11, year: s * YEAR * 1e9 };
  }
  var DASHED = ' stroke-dasharray="5 3"', DOTTED = ' stroke-dasharray="1.5 3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = model(v.h);
      m.say = v.h > 0 ? "shift" : "none";
      return m;
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, top = GY - TS * v.h;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the tower, the source at its foot and the absorber at its top
      out.push(ln("line", 20, GY, 130, GY));
      if (v.h > 0) {
        out.push('<rect class="muted" fill="none" x="' + f(TX0) + '" y="' + f(top) + '" width="' + f(TX1 - TX0) +
          '" height="' + f(GY - top) + '"/>');
      }
      var mx = (TX0 + TX1) / 2;
      if (GY - top > 22) out.push(arrow("path a", "fill-a", mx, GY - 6, mx, top + 8, DASHED));
      out.push(dot("dot-a", mx, GY - 4, 3.5));
      out.push('<rect class="fill" x="' + f(mx - 9) + '" y="' + f(top - 4) + '" width="18" height="4"/>');
      out.push(tx("lab", TX1 + 6, GY - 6, vi ? "nguồn" : "source", "start"));
      out.push(tx("lab", TX1 + 6, Math.min(top + 4, GY - 22), vi ? "chất hấp thụ" : "absorber", "start"));
      out.push(tx("lab", mx, GY + 16, it("h") + " = " + t.num(v.h, 1) + " m"));
      // the plot of the shift against the height
      out.push(ln("axis", px(0), py(0), px(100) + 10, py(0)), ln("axis", px(0), py(0), px(0), py(SM) - 10));
      for (k = 0; k <= 100; k += 25) {
        out.push(ln("tick", px(k), py(0), px(k), py(0) + 4), tx("num", px(k), py(0) + 15, String(k)));
      }
      for (k = 0; k <= SM; k += 4) {
        out.push(ln("tick", px(0) - 4, py(k), px(0), py(k)), tx("num", px(0) - 7, py(k) + 3.5, String(k), "end"));
      }
      out.push(tx("lab", px(100), py(0) + 32, it("h") + " (m)", "end"));
      out.push(tx("lab", px(0) + 6, py(SM) - 12, (vi ? "độ dịch" : "shift") + " (10<tspan dy=\"-4\" font-size=\"75%\">" +
        "−15</tspan><tspan dy=\"4\">)</tspan>", "start"));
      var h0 = 22.5, s0 = model(h0).shift;
      out.push(ln("muted", px(h0), py(0), px(h0), py(s0), DOTTED));
      out.push(tx("lab", px(h0) + 4, py(0) - 6, t.num(h0, 1) + " m", "start"));
      out.push(ln("path a", px(0), py(0), px(100), py(model(100).shift)));
      out.push(dot("dot-a", px(v.h), py(m.shift), 4));
      // the name of the line, at its end; the halo of each run would cover the slanted letters before it, so the
      // letters are drawn again on top
      var gh = tx("lab a", px(100), py(model(100).shift) - 12, it("gh") + "/" + it("c") + "²", "end");
      out.push(gh, gh.replace('<text class="lab a"', '<text class="lab a" style="stroke:none"'));
      return out.join("");
    },
  };
})());
