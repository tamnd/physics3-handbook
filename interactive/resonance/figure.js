/* E1, chapter 11, fig:lac-resonance. The series circuit of ex:lac-driven (V0 = 1.0 V, L = 10 mH, C = 1.0 uF, from
   figs/E1/_e1_11_ac.py), with the resistance R and the frequency f that the reader sets, on a log scale of w/w0 from
   0.25 to 4. (a) I0/(V0/R) = 1/sqrt(1 + Q^2 (x - 1/x)^2), eq:lac-resonance, for Q = 2 and Q = 50 (grey) and for the Q
   of the slider (colour); the bar is the bandwidth R/L between the half-power points w_-+ = sqrt(w0^2 + g^2) -+ g,
   g = R/2L, eq:lac-half-power, where the live curve crosses 1/sqrt(2). (b) The lag phi of the current,
   tan phi = Q (x - 1/x). The dots and the dashed line mark the frequency of the source. At R = 10 ohm the curves are
   those of the still program figs/E1/e1-11-resonance.py. */
phbFigure("resonance", (function () {
  var V0 = 1.0, LL = 10e-3, CC = 1.0e-6, W0 = 1 / Math.sqrt(LL * CC), LX0 = Math.log(0.25) / Math.LN10;
  var W = 470, H = 256, YB = 206, YT = 56;                             // the bottom and the level of 1 (or 90 degrees)
  var AX0 = 46, AX1 = 218, BX0 = 290, BX1 = 456;                       // the graphs (a) and (b)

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
  function ratio(x, q) { return 1 / Math.sqrt(1 + q * q * (x - 1 / x) * (x - 1 / x)); }
  function lag(x, q) { return Math.atan(q * (x - 1 / x)) * 180 / Math.PI; }
  function gx(x0, x1, x) { return x0 + (x1 - x0) * (Math.log(x) / Math.LN10 - LX0) / (-2 * LX0); }
  function ya(r) { return YB - (YB - YT) * r; }
  function yb(p) { return YB - (YB - YT) * (p + 90) / 180; }
  function neg(s) { return s.replace("-", "−"); }

  function circuit(R, fk) {
    var w = 2 * Math.PI * fk * 1000, X = w * LL - 1 / (w * CC), g = R / (2 * LL), s = Math.sqrt(W0 * W0 + g * g);
    return { Q: W0 * LL / R, I0: 1000 * V0 / Math.sqrt(R * R + X * X), phi: Math.atan2(X, R) * 180 / Math.PI,
      df: R / LL / (2 * Math.PI), fm: (s - g) / (2 * Math.PI), fp: (s + g) / (2 * Math.PI) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = circuit(v.R, v.f), fh = v.f * 1000;
      c.say = fh < c.fm ? "below" : fh > c.fp ? "above" : "inside";
      return c;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, pa, pb;
      var xs = v.f * 2000 * Math.PI / W0, h = 1 / Math.sqrt(2);
      // the axes and the ticks of both graphs
      out.push(ln("grid", AX0, ya(h), AX1, ya(h)), ln("grid", BX0, yb(0), BX1, yb(0)));
      out.push(ln("axis", AX0, YB, AX1, YB), ln("axis", AX0, YB, AX0, YT - 16), ln("axis", BX0, YB, BX1, YB), ln("axis", BX0, YB, BX0, YT - 16));
      [[0.25, 2], [0.5, 1], [1, 0], [2, 0], [4, 0]].forEach(function (p) {
        [[AX0, AX1], [BX0, BX1]].forEach(function (g) {
          var xx = gx(g[0], g[1], p[0]);
          out.push(ln("tick", xx, YB, xx, YB + 4), tx("num", xx, YB + 15, t.num(p[0], p[1])));
        });
      });
      [[0, 0], [0.5, 1], [h, 2], [1, 0]].forEach(function (p) {
        out.push(ln("tick", AX0 - 4, ya(p[0]), AX0, ya(p[0])), tx("num", AX0 - 6, ya(p[0]) + 3.5, t.num(p[0], p[1]), "end"));
      });
      [-90, -45, 0, 45, 90].forEach(function (p) {
        out.push(ln("tick", BX0 - 4, yb(p), BX0, yb(p)), tx("num", BX0 - 6, yb(p) + 3.5, neg(String(p)), "end"));
      });
      out.push(tx("lab", AX0 + 6, YT - 22, '<tspan class="it">I</tspan><tspan class="sub" dy="3">0</tspan><tspan dx="1" dy="-3">/(</tspan><tspan class="it">V</tspan><tspan class="sub" dy="3">0</tspan><tspan dx="1" dy="-3">/</tspan><tspan class="it">R</tspan>)', "start"));
      out.push(tx("lab", BX0 + 6, YT - 22, '<tspan class="it">φ</tspan> (°)', "start"));
      [[AX0, AX1], [BX0, BX1]].forEach(function (g) {
        out.push(tx("lab", (g[0] + g[1]) / 2, YB + 31, '<tspan class="it">ω</tspan>/<tspan class="it">ω</tspan><tspan class="sub" dy="3">0</tspan>'));
      });
      out.push(tx("num", 8, 14, "(a)", "start"), tx("num", BX0 - 34, 14, "(b)", "start"));
      // the grey family, Q = 2 and Q = 50, and the live curve
      [2, 50, m.Q].forEach(function (q, j) {
        pa = []; pb = [];
        for (k = 0; k <= 240; k++) {
          x = Math.pow(10, LX0 * (1 - k / 120));
          pa.push(f(gx(AX0, AX1, x)) + "," + f(ya(ratio(x, q))));
          pb.push(f(gx(BX0, BX1, x)) + "," + f(yb(lag(x, q))));
        }
        out.push(poly(j < 2 ? "muted" : "path", pa), poly(j < 2 ? "muted" : "path", pb));
      });
      out.push(tx("num", gx(AX0, AX1, 1.6) + 4, ya(ratio(1.6, 2)) - 4, '<tspan class="it">Q</tspan> = 2', "start"));
      out.push(tx("num", gx(AX0, AX1, 1), YT - 5, '<tspan class="it">Q</tspan> = 50'));
      out.push(tx("lab a", AX1, YT - 22, '<tspan class="it">Q</tspan> = ' + t.num(m.Q, 1), "end"));
      // the bandwidth of the live circuit, and the frequency of the source
      out.push('<rect class="fill-a" x="' + f(gx(AX0, AX1, 2 * Math.PI * m.fm / W0)) + '" y="' + f(ya(h) - 1.5) + '" width="' +
        f(gx(AX0, AX1, 2 * Math.PI * m.fp / W0) - gx(AX0, AX1, 2 * Math.PI * m.fm / W0)) + '" height="3"/>');
      out.push(ln("ref", gx(AX0, AX1, xs), YB, gx(AX0, AX1, xs), YT - 10), ln("ref", gx(BX0, BX1, xs), YB, gx(BX0, BX1, xs), YT - 10));
      out.push(circ("dot-a", gx(AX0, AX1, xs), ya(ratio(xs, m.Q)), 3.4), circ("dot-a", gx(BX0, BX1, xs), yb(m.phi), 3.4));
      out.push(tx("lab", 8, H - 6, '<tspan class="it">R</tspan> = ' + t.num(v.R, 1) + ' Ω, <tspan class="it">f</tspan> = ' + t.num(v.f, 2) + " kHz", "start"));
      return out.join("");
    },
  };
})());
