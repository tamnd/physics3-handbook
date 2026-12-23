/* F1, chapter 11, fig:phe-peaks. The highest mountain that rock holds, h_max = sigma_y/(rho g) (eq:phe-hmax), with
   sigma_y = 3e8 Pa and rho = 2700 kg/m^3, against the gravity g at the surface, on log axes. The dots are the tallest
   mountains from base to peak of the eleven bodies of data/F1/planet-peaks, with the gravities of figs/F1/_f1_11.py
   (GRAV); open dots are bodies of ice and rock. The reader sets g; a ring marks the bound at g, and the body with the
   nearest gravity, within a factor of 1.25, is named at the top right. At the start value, the gravity of the Earth,
   the bound is 11.3 km. */
phbFigure("phe-mountain-gravity", (function () {
  var W = 400, H = 240, X0 = 46, X1 = 380, YT = 24, YB = 196, GLO = 0.1, GHI = 30, HLO = 1, HHI = 1000;
  var SIGMA = 3e8, RHO = 2700;
  var BODIES = [                                              // key, g (m/s^2), height (km), icy, en, vi
    ["mercury", 3.700990911814213, 3.0, false, "Mercury", "Sao Thủy"],
    ["venus", 8.874355989007363, 6.4, false, "Venus", "Sao Kim"],
    ["earth", 9.795148509973872, 10.2, false, "Earth", "Trái Đất"],
    ["moon", 1.6139086796749647, 7.0, false, "Moon", "Mặt Trăng"],
    ["mars", 3.71539839012432, 21.9, false, "Mars", "Sao Hỏa"],
    ["vesta", 0.2530411271363945, 20.0, false, "Vesta", "Vesta"],
    ["ceres", 0.28386504427629716, 4.0, true, "Ceres", "Ceres"],
    ["io", 1.796784890632515, 17.5, false, "Io", "Io"],
    ["titan", 1.3543626204166275, 3.3, true, "Titan", "Titan"],
    ["iapetus", 0.22350869775005394, 20.0, true, "Iapetus", "Iapetus"],
    ["pluto", 0.6147749946150619, 6.2, true, "Pluto", "Sao Diêm Vương"]];
  function hmax(g) { return SIGMA / (RHO * g) / 1000; }      // km
  function f(x) { return Number(x).toFixed(2); }
  function X(g) { return X0 + (X1 - X0) * Math.log10(g / GLO) / Math.log10(GHI / GLO); }
  function Y(h) { return YB - (YB - YT) * Math.log10(h / HLO) / Math.log10(HHI / HLO); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor, style) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function nearest(g) {                                       // the body with the nearest gravity, or -1
    var best = -1, d = Math.log10(1.25);
    BODIES.forEach(function (b, i) {
      var e = Math.abs(Math.log10(b[1] / g));
      if (e < d) { d = e; best = i; }
    });
    return best;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = hmax(v.g);
      return { g: v.g, hmax: h, kea: h / 10.2,
        say: v.g >= 8 && v.g <= 12 ? "earth" : v.g >= 3.2 && v.g <= 4.3 ? "mars" : v.g < 0.29 ? "small" :
          v.g > 12 ? "strong" : "other" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0.1, 0.3, 1, 3, 10, 30].forEach(function (g) {
        out.push(ln("grid", X(g), YB, X(g), YT), ln("tick", X(g), YB, X(g), YB + 4));
        out.push(tx("num", X(g), YB + 15, en ? String(g) : String(g).replace(".", ",")));
      });
      [1, 10, 100, 1000].forEach(function (h) {
        out.push(ln("grid", X0, Y(h), X1, Y(h)), ln("tick", X0 - 4, Y(h), X0, Y(h)));
        out.push(tx("num", X0 - 7, Y(h) + 3.5, String(h), "end"));
      });
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("lab", X1, YB + 31, it("g") + " (m/s²)", "end"));
      out.push(tx("lab", X0 + 4, YT - 10, en ? "height (km)" : "độ cao (km)", "start"));
      out.push(ln("path", X(GLO), Y(hmax(GLO)), X(GHI), Y(hmax(GHI)), "stroke-width:1.6"));
      out.push(tx("lab a", X(12), Y(hmax(12)) - 10, it("σ") + sub("y") + "/(" + it("ρg") + ")", "start"));
      var n = nearest(v.g);
      BODIES.forEach(function (b, i) {
        var x = X(b[1]), y = Y(b[2]);
        out.push(b[3] ? '<circle class="body" cx="' + f(x) + '" cy="' + f(y) + '" r="3" style="stroke-width:1.2"/>' :
          '<circle class="dot" cx="' + f(x) + '" cy="' + f(y) + '" r="3.2"/>');
        if (i === n) {
          out.push('<circle class="path" cx="' + f(x) + '" cy="' + f(y) + '" r="7" style="stroke-width:1.3"/>');
          var hs = (en ? b[2].toFixed(1) : b[2].toFixed(1).replace(".", ",")) + " km";
          out.push(tx("lab a", X1, YT + 14, (en ? b[4] : b[5]) + ", " + hs, "end"));  // in the empty top right
        }
      });
      var xg = X(v.g), yg = Y(m.hmax);
      out.push(ln("muted", xg, YB, xg, yg, "stroke-dasharray:1.2 2;stroke-linecap:round"));
      out.push('<circle class="soft" cx="' + f(xg) + '" cy="' + f(yg) + '" r="5" style="fill:none;stroke-width:1.5"/>');  // no fill: the dot under it stays seen
      return out.join("");
    },
  };
})());
