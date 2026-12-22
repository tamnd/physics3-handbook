/* S14, chapter 7, fig:snd-cart. The class cart pulled from rest by a steady pull F on a level track with no friction
   (CART of figs/S14/_s14_07a.py): a = F/m, v = a t, x = a t²/2. As the still figs/S14/s14-07-cart.py: (a) the cart
   in five rows, at 0, t/4, t/2, 3t/4 and t, over a scale of x in metres (SX px for each); (b) the velocity against
   the time, t from 0 to 2 s and v from 0 to 3.2 m/s. The three cases of the text (CART_CASES) are dashed lines with
   their names; the line of the reader is the solid accent line, drawn up to t, with a dot at each row. */
phbFigure("snd-cart", (function () {
  var CASES = [[0.40, 0.50], [0.80, 0.50], [0.40, 1.00]], TOL = 1e-9;
  var W = 500, H = 196;
  var XA = 64, SX = 54, Y1 = 46, ROW = 24, YS = Y1 + 4 * ROW + 22;   // panel (a): x = 0, the first row, the scale
  var GX0 = 302, GX1 = 402, GY0 = YS, GY1 = 36, TM = 2, VM = 3.2;     // panel (b)
  var CW = 20, CH = 8, R = 2.5;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function gx(s) { return GX0 + (GX1 - GX0) * s / TM; }
  function gy(v) { return GY0 - (GY0 - GY1) * v / VM; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.F / v.m;
      return { F: v.F, m: v.m, t: v.t, a: a, v: a * v.t, x: 0.5 * a * v.t * v.t, say: v.t < TOL ? "rest" : "moving" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i;
      var a = m.a, kg = "kg";
      // (a) the cart in five rows
      out.push(tx("lab", 10, 18, "(a)", "start"));
      out.push('<text class="lab a" x="' + f(XA + 12) + '" y="18"><tspan class="it">F</tspan> = ' + t.num(v.F, 2) +
        ' N, <tspan class="it">m</tspan> = ' + t.num(v.m, 2) + " " + kg + "</text>");
      for (k = 0; k < 5; k++) {
        var s = v.t * k / 4, x = 0.5 * a * s * s, y = Y1 + k * ROW, cx = XA + SX * x;
        out.push(ln("muted", XA - 12, y, XA + SX * VM + 10, y));
        out.push('<rect class="body" x="' + f(cx - CW / 2) + '" y="' + f(y - 2 * R - CH) + '" width="' + CW +
          '" height="' + CH + '" style="stroke-width:1"/>');
        [cx - CW / 2 + 4.5, cx + CW / 2 - 4.5].forEach(function (w) {
          out.push('<circle class="fill-ink" cx="' + f(w) + '" cy="' + f(y - R) + '" r="' + R + '"/>');
        });
        out.push(tx("num", XA - 16, y - 2, '<tspan class="it">t</tspan> = ' + (k === 0 ? "0" : t.num(s, Math.abs(s * 100 - Math.round(s * 100)) < 1e-6 ? 2 : 3) + " s"), "end"));
      }
      out.push(ln("axis", XA, YS, XA + SX * VM, YS));
      for (i = 0; i <= 6; i++) {
        out.push(ln("tick", XA + SX * i / 2, YS, XA + SX * i / 2, YS + (i % 2 ? 3 : 5)));
        if (i % 2 === 0) out.push(tx("num", XA + SX * i / 2, YS + 15, t.num(i / 2, 0)));
      }
      out.push(tx("num", XA + SX * VM + 4, YS + 4, '<tspan class="it">x</tspan> (m)', "start"));
      // (b) the velocity against the time
      out.push(tx("lab", GX0 - 36, 18, "(b)", "start"));
      out.push(ln("axis", GX0, GY0, GX1 + 6, GY0), ln("axis", GX0, GY0, GX0, GY1 - 8));
      for (i = 0; i <= 2; i++) out.push(ln("tick", gx(i), GY0, gx(i), GY0 + 4), tx("num", gx(i), GY0 + 15, t.num(i, 0)));
      for (i = 0; i <= 3; i++) out.push(ln("tick", GX0 - 4, gy(i), GX0, gy(i)), tx("num", GX0 - 7, gy(i) + 3.5, t.num(i, 0),
        "end"));
      out.push(tx("num", GX1 + 9, GY0 + 4, '<tspan class="it">t</tspan> (s)', "start"));
      out.push(tx("num", GX0, GY1 - 13, '<tspan class="it">v</tspan> (m/s)'));
      CASES.forEach(function (c) {
        var ac = c[0] / c[1];
        out.push(ln("ref", gx(0), gy(0), gx(TM), gy(ac * TM)));
        out.push(tx("num", gx(TM) + 8, gy(ac * TM) + 3.5, t.num(c[0], 2) + " N, " + t.num(c[1], 2) + " " + kg, "start"));
      });
      if (v.t > TOL) out.push(ln("path", gx(0), gy(0), gx(v.t), gy(a * v.t)));
      for (k = 0; k < 5; k++) {
        var sk = v.t * k / 4;
        out.push('<circle class="' + (k === 4 ? "dot-a" : "dot") + '" cx="' + f(gx(sk)) + '" cy="' + f(gy(a * sk)) +
          '" r="' + (k === 4 ? 3.5 : 2.2) + '"/>');
      }
      return out.join("");
    }
  };
})());
