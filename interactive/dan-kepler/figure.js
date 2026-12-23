/* F1, chapter 4, fig:dan-kepler. The periods of the eight planets and of the four large moons of Jupiter against the
   semi-major axes of their orbits (data/F1/nasa-planets), on log-log axes as figs/F1/f1-04-kepler.py: a from 1e5 to
   1e10 km, T from 0.01 to 1e5 days. The lines are the fits by least squares to the logarithms (of a in m and T in s,
   as figs/F1/_f1_04.py), slope 1.498 for the planets and 1.5002 for the moons; the planet line is drawn again,
   dashed, at the sizes of the orbits of the moons. The reader sets the size a of an orbit through lg(a/1 au), with
   1 au = 1.495978707e8 km, and the centre, the Sun or Jupiter. The period follows eq:dan-kepler, T proportional to
   a^(3/2): T = 365.2 d (a/a_E)^(3/2) round the Sun, with the orbit a_E = 1.496e8 km and the year of the Earth of the
   data, and 32.36 times that round Jupiter, the mean of T/a^(3/2) of the four moons over that of the Earth (sec The
   test on the planets). A ring marks (a, T) on a thin dashed line of slope 3/2 across the graph, with dotted lines
   to the axes. At the start values, the Earth round the Sun, the graph is the still picture with the ring on the
   Earth. */
phbFigure("dan-kepler", (function () {
  var W = 340, H = 246, PX0 = 50, PX1 = 330, PYT = 22, PYB = 208, XA = 5, XB = 10, YA = -2, YB = 5;
  var AU = 1.495978707e8;
  // name, a (km), T (days): data/F1/nasa-planets
  var PLANETS = [["Mercury", 5.79e7, 88], ["Venus", 1.082e8, 224.7], ["Earth", 1.496e8, 365.2], ["Mars", 2.28e8, 687],
    ["Jupiter", 7.785e8, 4331], ["Saturn", 1.432e9, 10747], ["Uranus", 2.867e9, 30589], ["Neptune", 4.515e9, 59800]];
  var MOONS = [["Io", 421800, 1.769138], ["Europa", 671100, 3.551181], ["Ganymede", 1.0704e6, 7.154553],
    ["Callisto", 1.8827e6, 16.689017]];
  var VI = { Mercury: "Sao Thủy", Earth: "Trái Đất", Jupiter: "Sao Mộc", Neptune: "Sao Hải Vương", Io: "Io",
    Callisto: "Callisto" };
  var NAMED = { Mercury: "br", Earth: "br", Jupiter: "br", Neptune: "al", Io: "al", Callisto: "al" };
  var AE = 1.496e8, TE = 365.2;

  function lg(x) { return Math.log(x) / Math.LN10; }
  // the line y = a + b x by least squares to the logarithms of a in m and T in s: [b, a]
  function fit(rows) {
    var xs = rows.map(function (r) { return lg(r[1] * 1e3); }), ys = rows.map(function (r) { return lg(r[2] * 86400); });
    var n = xs.length, mx = 0, my = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < n; i++) { mx += xs[i] / n; my += ys[i] / n; }
    for (i = 0; i < n; i++) { sxx += (xs[i] - mx) * (xs[i] - mx); sxy += (xs[i] - mx) * (ys[i] - my); }
    return [sxy / sxx, my - sxy / sxx * mx];
  }
  var PF = fit(PLANETS), MF = fit(MOONS);
  var KM = MOONS.reduce(function (s, r) { return s + r[2] / Math.pow(r[1], 1.5) / 4; }, 0);
  var RATIO = KM / (TE / Math.pow(AE, 1.5));
  function line(F, akm) { return Math.pow(10, F[1] + F[0] * lg(akm * 1e3)) / 86400; }

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return PX0 + (PX1 - PX0) * (x - XA) / (XB - XA); }
  function Y(y) { return PYB - (PYB - PYT) * (y - YA) / (YB - YA); }
  function P(akm, td) { return [X(lg(akm)), Y(lg(td))]; }
  function ln(c, p, q, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(p[0]) + '" y1="' + f(p[1]) + '" x2="' + f(q[0]) +
      '" y2="' + f(q[1]) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function dot(c, p, r) { return '<circle class="' + c + '" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="' + r + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var akm = AU * Math.pow(10, v.e), k = v.c === 1 ? RATIO : 1, T = k * TE * Math.pow(akm / AE, 1.5);
      return { a: akm / 1e6, T: T, ty: T / TE, ratio: RATIO, mass: Math.round(RATIO * RATIO), ps: PF[0], ms: MF[0],
        say: v.c === 1 ? "jupiter" : "sun" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      for (i = XA; i <= XB; i++) {
        out.push(ln("grid", [X(i), PYT], [X(i), PYB]), tx("num", X(i), PYB + 14, "10" + sup(String(i))));
      }
      for (i = YA; i <= YB; i++) {
        var lab = i === 0 ? "1" : i === 1 ? "10" : "10" + sup(i < 0 ? "−" + -i : String(i));
        out.push(ln("grid", [PX0, Y(i)], [PX1, Y(i)]), tx("num", PX0 - 4, Y(i) + 3.5, lab, "end"));
      }
      out.push(ln("axis", [PX0, PYB], [PX1, PYB]), ln("axis", [PX0, PYB], [PX0, PYT]));
      out.push(tx("lab", PX0 + 4, PYT - 8, it("T") + (en ? " (days)" : " (ngày)"), "start"));
      out.push(tx("lab", PX1, PYB + 30, it("a") + " (km)", "end"));
      // the law of the reader: a thin dashed line of slope 3/2 across the graph
      var k = v.c === 1 ? RATIO : 1;
      function law(akm) { return k * TE * Math.pow(akm / AE, 1.5); }
      var a1 = Math.max(1e5, AE * Math.pow(0.01 / (k * TE), 2 / 3)), a2 = Math.min(1e10, AE * Math.pow(1e5 / (k * TE), 2 / 3));
      out.push(ln("ref", P(a1, law(a1)), P(a2, law(a2))));
      // the fits, as the still
      out.push(ln("path", P(5e7, line(PF, 5e7)), P(6e9, line(PF, 6e9)), ' style="stroke-width:1.2"'));
      out.push(ln("path", P(2.5e5, line(PF, 2.5e5)), P(2.5e6, line(PF, 2.5e6)), ' style="stroke-width:1;stroke-dasharray:4 3"'));
      out.push(ln("line", P(2.5e5, line(MF, 2.5e5)), P(2.5e6, line(MF, 2.5e6)), ' style="stroke-width:1.2"'));
      function names(rows, c) {
        rows.forEach(function (r) {
          var p = P(r[1], r[2]);
          out.push(dot(c, p, 2.6));
          var s = NAMED[r[0]];
          if (s === "br") out.push(tx("lab", p[0] + 4, p[1] + 13, en ? r[0] : VI[r[0]], "start"));
          if (s === "al") out.push(tx("lab", p[0] - 4, p[1] - 6, en ? r[0] : VI[r[0]], "end"));
        });
      }
      names(PLANETS, "dot-a");
      names(MOONS, "dot");
      var pp = P(2e8, line(PF, 2e8));
      out.push(tx("lab a", pp[0] - 6, pp[1] - 8, en ? "planets, slope 3/2" : "hành tinh, độ dốc 3/2", "end"));
      var pm = P(2.5e6, line(MF, 2.5e6));
      out.push(tx("lab", PX0 + 6, pm[1] - 15, en ? "moons of Jupiter" : "vệ tinh của Sao Mộc", "start"));
      // the orbit of the reader: dotted lines to the axes and a ring
      var q = P(m.a * 1e6, m.T);
      if (q[1] >= PYT - 0.01 && q[1] <= PYB + 0.01) {
        var dots = ' stroke-dasharray="1.2 2.4" stroke-linecap="round"';
        out.push(ln("muted", [q[0], PYB], q, dots), ln("muted", [PX0, q[1]], q, dots));
        out.push('<circle class="path" cx="' + f(q[0]) + '" cy="' + f(q[1]) + '" r="4.5"/>');
      }
      return out.join("");
    },
  };
})());
