/* T1, chapter 12, fig:phs-water-diagram. The phase diagram of water, with the pressure on a scale of powers of ten
   (sec:phs-phases), and the phase that is stable at the temperature T and the pressure p = 10^n Pa. The curve of the
   vapour is the equation of Wagner and Pruss [@wagner2002], from the triple point to the critical point; the curves of
   ice come from IAPWS R14-08 [@iapws2011], as in figs/T1/t1-12-water-diagram.py: ice Ih with the vapour and with the
   liquid, ice III to 256.164 K, ice V to 273.31 K, ice VI to 355 K and ice VII above. The lines between the ices are
   left out, and all of them are called ice. Above the critical temperature the substance is a vapour below p_c and a
   supercritical fluid above it. */
phbFigure("phs-diagram", (function () {
  var TT = 273.16, PT = 611.657, TC = 647.096, PC = 22.064e6;
  var A = [-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502], E = [1, 1.5, 3, 3.5, 4, 7.5];
  var W = 380, H = 250, X0 = 52, X1 = 356, Y0 = 216, Y1 = 26, TLO = 180, THI = 700, NLO = 0, NHI = 10;
  var UNITS = ["Pa", "kPa", "MPa", "GPa"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function ps(t) {
    var th = 1 - t / TC, s = 0;
    for (var k = 0; k < 6; k++) s += A[k] * Math.pow(th, E[k]);
    return PC * Math.exp(TC / t * s);
  }
  function subl(t) {
    var th = t / TT;
    return PT * Math.exp((-21.2144006 * Math.pow(th, 0.00333333333) + 27.3203819 * Math.pow(th, 1.20666667) -
      6.10598130 * Math.pow(th, 1.70333333)) / th);
  }
  function meltIh(t) {
    var th = t / TT;
    return PT * (1 + 0.119539337e7 * (1 - Math.pow(th, 3)) + 0.808183159e5 * (1 - Math.pow(th, 25.75)) +
      0.333826860e4 * (1 - Math.pow(th, 103.75)));
  }
  // the melting pressure of the higher ices: III to 256.164 K, V to 273.31 K, VI to 355 K, VII above
  function meltHi(t) {
    if (t <= 256.164) return 208.566e6 * (1 - 0.299948 * (1 - Math.pow(t / 251.165, 60)));
    if (t <= 273.31) return 350.1e6 * (1 - 1.18721 * (1 - Math.pow(t / 256.164, 8)));
    if (t <= 355) return 632.4e6 * (1 - 1.07476 * (1 - Math.pow(t / 273.31, 4.6)));
    var th = t / 355;
    return 2216e6 * Math.exp(1.73683 * (1 - 1 / th) - 0.0544606 * (1 - Math.pow(th, 5)) +
      0.806106e-7 * (1 - Math.pow(th, 22)));
  }
  function phase(t, p) {
    if (t < TT) {
      if (p < subl(t)) return "vapour";
      if (t < 251.165 || p < meltIh(t)) return "ice";
      return p < meltHi(t) ? "liquid" : "ice";
    }
    if (p >= meltHi(t)) return "ice";
    if (t >= TC) return p < PC ? "vapour" : "fluid";
    return p < ps(t) ? "vapour" : "liquid";
  }
  // the pressure 10^n Pa with three figures, in Pa, kPa, MPa or GPa
  function words(n, comma) {
    var k = Math.min(3, Math.floor(n / 3)), s = Math.pow(10, n - 3 * k).toPrecision(3);
    return (comma ? s.replace(".", ",") : s) + " " + UNITS[k];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { theta: v.T - 273.15, pen: words(v.n, false), pvi: words(v.n, true), say: phase(v.T, Math.pow(10, v.n)) };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sx(T) { return X0 + (X1 - X0) * (T - TLO) / (THI - TLO); }
      function sy(n) { return Y0 - (Y0 - Y1) * (n - NLO) / (NHI - NLO); }
      // a curve of the pressure g(T) from T = a to T = b in s steps, on the scale of powers of ten
      // the points outside the frame are left out
      function curve(c, g, a, b, s) {
        var d = "", up = true;
        for (var k = 0; k <= s; k++) {
          var T = a + (b - a) * k / s, n = Math.log(g(T)) / Math.LN10;
          if (n < NLO || n > NHI) { up = true; continue; }
          d += (up ? "M" : "L") + f(sx(T)) + " " + f(sy(n));
          up = false;
        }
        return '<path class="' + c + '" d="' + d + '"/>';
      }
      [0, 2, 4, 6, 8, 10].forEach(function (n) {
        out.push(ln("grid", X0, sy(n), X1, sy(n)), tx("num", X0 - 6, sy(n) + 3.5, n ? "10" + sup(n) : "1", "end"));
      });
      [200, 300, 400, 500, 600, 700].forEach(function (T) {
        out.push(ln("grid", sx(T), Y0, sx(T), Y1), tx("num", sx(T), Y0 + 15, t.num(T, 0)));
      });
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 + 6, Y1 - 12, it("p") + " (Pa)", "start"));
      out.push(tx("lab", X1 + 6, Y0 + 28, it("T") + " (K)", "end"));
      var air = Math.log(101325) / Math.LN10;
      out.push(ln("ref", X0, sy(air), X1, sy(air)));
      out.push(curve("alt", subl, 180, TT, 186));
      out.push(curve("alt", meltIh, 251.165, TT, 60));
      out.push(curve("alt", meltHi, 251.165, 273.31, 30));
      out.push(curve("alt", meltHi, 273.31, 700, 427));
      out.push(curve("line", ps, TT, TC, 120));
      out.push('<circle class="dot" cx="' + f(sx(TT)) + '" cy="' + f(sy(Math.log(PT) / Math.LN10)) + '" r="2.6"/>');
      out.push('<circle class="dot" cx="' + f(sx(TC)) + '" cy="' + f(sy(Math.log(PC) / Math.LN10)) + '" r="2.6"/>');
      out.push(tx("lab", sx(TT) + 6, sy(Math.log(PT) / Math.LN10) + 12, "T", "start"));
      out.push(tx("lab", sx(TC) + 6, sy(Math.log(PC) / Math.LN10) + 4, "C", "start"));
      out.push(tx("lab", sx(215), sy(6), vi ? "nước đá" : "ice"));
      out.push(tx("lab", sx(470), sy(7.6), vi ? "lỏng" : "liquid"));
      out.push(tx("lab", sx(480), sy(2.4), vi ? "hơi" : "vapour"));
      out.push('<circle class="dot-a" cx="' + f(sx(v.T)) + '" cy="' + f(sy(v.n)) + '" r="4"/>');
      return out.join("");
    },
  };
})());
