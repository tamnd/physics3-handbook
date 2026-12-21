/* F3, chapter 2, fig:ser-gravity-height. g(h) = g0/(1 + h/R)^2 and the first-order line g0(1 - 2h/R), with
   R = 6371 km and g0 = 9.80665 m/s^2, as in the still program figs/F3/f3-02-gravity-height.py. (a) The exact curve
   (ink) and the line (dashed) for h from 0 to 2000 km; the satellite at the height of the slider is the accent dot
   on the curve, with a ring on the line. The ISS stays marked at 400 km. (b) The error of the line,
   100 (line - exact)/exact, in percent (accent), and the guide -300 (h/R)^2 (dashed). At h = 400 km it is the still
   picture. */
phbFigure("gravity-height", (function () {
  var R = 6371, G0 = 9.80665, ISS = 400;
  var W = 470, H = 246, YB = 200, YT = 46;                         // the bottom and the top of both graphs
  var AX0 = 50, AX1 = 216, BX0 = 292, BX1 = 458;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function exact(h) { return G0 / ((1 + h / R) * (1 + h / R)); }
  function line(h) { return G0 * (1 - 2 * h / R); }
  function error(h) { return 100 * (line(h) - exact(h)) / exact(h); }
  function xa(h) { return AX0 + (AX1 - AX0) * h / 2000; }
  function xb(h) { return BX0 + (BX1 - BX0) * h / 2000; }
  function ya(g) { return YB - (YB - YT) * (g - 3) / 7; }
  function yb(e) { return YB - (YB - YT) * (e + 40) / 40; }
  function neg(s) { return s.replace("-", "−"); }
  function zero(x) { return Math.abs(x) < 1e-12 ? 0 : x; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = v.h / R, err = zero(error(v.h));
      return { e: e, g: exact(v.h), l: line(v.h), err: err, q: -err,
        say: v.h === 0 ? "ground" : (e > 0.1 ? "large" : "small") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, h, pc = [], pl = [], pe = [], pg = [];
      var vi = t.lang === "vi";
      // the axes, the ticks and the grid
      [[AX0, AX1, xa], [BX0, BX1, xb]].forEach(function (g) {
        out.push(ln("axis", g[0], YB, g[1], YB), ln("axis", g[0], YB, g[0], YT - 8));
        [0, 500, 1000, 1500, 2000].forEach(function (x) {
          out.push(ln("tick", g[2](x), YB, g[2](x), YB + 4));
          if (x % 1000 === 0) out.push(tx("num", g[2](x), YB + 15, String(x)));
        });
        out.push(tx("lab", (g[0] + g[1]) / 2, YB + 31, '<tspan class="it">h</tspan> (km)'));
      });
      [4, 6, 8, 10].forEach(function (g) {
        out.push(ln("grid", AX0, ya(g), AX1, ya(g)), ln("tick", AX0 - 4, ya(g), AX0, ya(g)), tx("num", AX0 - 6, ya(g) + 3.5, String(g), "end"));
      });
      [-40, -30, -20, -10, 0].forEach(function (e) {
        out.push(ln("grid", BX0, yb(e), BX1, yb(e)), ln("tick", BX0 - 4, yb(e), BX0, yb(e)), tx("num", BX0 - 6, yb(e) + 3.5, neg(String(e)), "end"));
      });
      out.push(tx("lab", AX0 - 4, YT - 16, '<tspan class="it">g</tspan> (m/s²)', "start"));
      out.push(tx("lab", BX0 - 4, YT - 16, vi ? "sai số (%)" : "error (%)", "start"));
      out.push(tx("num", 6, 14, vi ? "(a) gia tốc" : "(a) the acceleration", "start"),
        tx("num", BX0 - 40, 14, vi ? "(b) sai số của đường thẳng" : "(b) the error of the line", "start"));
      // the curves
      for (k = 0; k <= 200; k++) {
        h = 10 * k;
        pc.push(f(xa(h)) + "," + f(ya(exact(h))));
        pl.push(f(xa(h)) + "," + f(ya(line(h))));
        pe.push(f(xb(h)) + "," + f(yb(error(h))));
        pg.push(f(xb(h)) + "," + f(yb(-300 * (h / R) * (h / R))));
      }
      out.push(poly("alt", pl), poly("line", pc), poly("ref", pg), poly("path", pe));
      out.push(tx("num", BX1 - 8, yb(-6), '−300 (<tspan class="it">h</tspan>/<tspan class="it">R</tspan>)²', "end"));
      // the ISS, fixed at 400 km
      out.push(ln("ref", xa(ISS), YB, xa(ISS), ya(line(ISS))), tx("num", xa(ISS) + 3, YB - 4, "ISS", "start"));
      // the satellite at the height of the slider
      var right = v.h > 1250;
      out.push(ln("ref", xa(v.h), YB, xa(v.h), ya(m.g) - 10), ln("ref", xb(v.h), yb(0), xb(v.h), yb(m.err)));
      out.push(circ("soft", xa(v.h), ya(m.l), 2.6), circ("dot-a", xa(v.h), ya(m.g), 3.2), circ("dot-a", xb(v.h), yb(m.err), 3.2));
      out.push(tx("lab a", xa(v.h) + (right ? -7 : 7), ya(m.g) - 7, t.num(m.g, 2), right ? "end" : "start"));
      if (v.h > 0) out.push(tx("lab", xa(v.h) - 7, ya(m.l) + (right ? 4 : 14), t.num(m.l, 2), "end"));
      var low = v.h > 900, dy = low ? 14 : (v.h < 200 ? 18 : -8);
      out.push(tx("lab a", xb(v.h) + (low ? -7 : 7), yb(m.err) + dy, t.num(m.err, 1) + "%", low ? "end" : "start"));
      return out.join("");
    },
  };
})());
