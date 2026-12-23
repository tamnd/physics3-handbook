/* Q1, chapter 3, fig:bbr-levels. The levels 0, h nu, ..., 5 h nu of one oscillator with the Boltzmann probability
   (1 - e^-y) e^-ny of each level as the length of a bar, y = h nu/(k_B T), and the mean energy 1/(e^y - 1) in units
   of h nu as a dashed line, as prob() and mean() of figs/Q1/q1-03-levels.py. Left: the levels for the reader's y; at
   the start value y = 1 this is the left panel of the still picture. Right: the mean energy in units of k_B T,
   y/(e^y - 1), against y from 0 to 5, with a dot at the reader's y; it tends to 1, the classical k_B T, as y goes
   to 0, and to 0 when the step is large. A mean energy above the top level is marked by an arrow at the top. */
phbFigure("oscillator-levels", (function () {
  var W = 372, H = 238, LX = 52, BL = 110, BY = 196, DY = 28, NMAX = 5;
  var GX0 = 236, GW = 120, GY0 = 196, GH = 150;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function hnu(n) { return (n === 0 ? "0" : (n === 1 ? "" : String(n))) + (n ? it("hν") : ""); }
  function kt() { return it("k") + '<tspan class="sub" dy="3">B</tspan><tspan class="it" dy="-3">T</tspan>'; }
  function gx(y) { return GX0 + GW * y / 5; }
  function gy(e) { return GY0 - GH * e; }
  function ekt(y) { return y / Math.expm1(y); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y = v.y;
      return { p0: -Math.expm1(-y), p1: -Math.expm1(-y) * Math.exp(-y), ehv: 1 / Math.expm1(y), ekt: ekt(y),
        say: y < 0.3 ? "classical" : (y > 2.5 ? "frozen" : "between") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, p, e, k;
      // the levels
      for (n = 0; n <= NMAX; n++) {
        var yy = BY - DY * n;
        p = m.p0 * Math.exp(-n * v.y);
        if (p * BL > 0.4) {
          out.push('<rect class="fill-a" fill-opacity="0.45" x="' + LX + '" y="' + f(yy) + '" width="' + f(p * BL) +
            '" height="' + f(0.28 * DY) + '"/>');
        }
        out.push(ln("muted", LX, yy, LX + BL, yy), tx("num", LX - 5, yy + 3.5, hnu(n), "end"));
      }
      out.push(ln("axis", LX, BY + 12, LX + BL, BY + 12));
      for (k = 0; k <= 2; k++) out.push(tx("num", LX + BL * k / 2, BY + 24, t.num(k / 2, k === 1 ? 1 : 0)));
      out.push(tx("lab", LX + BL + 8, BY + 24, it("P"), "start"));
      e = m.ehv;
      if (e <= NMAX + 0.5) {
        out.push(ln("alt", LX, BY - DY * e, LX + BL, BY - DY * e));
        out.push(tx("lab a", LX + BL - 2, BY - DY * e - 4, it("ε̄"), "end"));
      } else {
        var ty = BY - DY * (NMAX + 0.6);
        out.push('<polygon class="vel head" points="' + f(LX + BL / 2) + "," + f(ty - 6) + " " + f(LX + BL / 2 - 4) +
          "," + f(ty) + " " + f(LX + BL / 2 + 4) + "," + f(ty) + '"/>');
        out.push(tx("lab a", LX + BL / 2 + 8, ty - 1, it("ε̄") + " = " + t.num(e, 1) + " " + it("hν"), "start"));
      }
      out.push(tx("lab", LX + BL / 2, 14, it("hν") + " = " + t.num(v.y, 2) + " " + kt()));
      // the mean energy in units of k_B T against y
      for (k = 0; k <= 5; k++) out.push(tx("num", gx(k), GY0 + 13, String(k)));
      for (k = 0; k <= 2; k++) {
        out.push(ln("grid", gx(0), gy(k / 2), gx(5), gy(k / 2)));
        out.push(tx("num", gx(0) - 4, gy(k / 2) + 3.5, t.num(k / 2, k === 1 ? 1 : 0), "end"));
      }
      out.push(ln("axis", gx(0), GY0, gx(5), GY0), ln("axis", gx(0), GY0, gx(0), gy(1.08)));
      var pts = [];
      for (k = 0; k <= 200; k++) { var y = 0.001 + 4.999 * k / 200; pts.push(f(gx(y)) + "," + f(gy(ekt(y)))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(gx(v.y)) + '" cy="' + f(gy(m.ekt)) + '" r="3.4"/>');
      out.push(tx("lab", gx(5), GY0 + 28, it("hν") + "/" + kt(), "end"));
      out.push(tx("lab", gx(0) - 4, gy(1.08) - 8, it("ε̄") + "/" + kt(), "start"));
      return out.join("");
    },
  };
})());
