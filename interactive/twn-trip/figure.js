/* R1, chapter 6, fig:twn-trip. The trip of the twins on the diagram of the Earth, as figs/R1/r1-06-trip.py, for any
   speed and any distance. The traveller flies at beta c to a star D light years away and back at beta c. By the clocks
   of the Earth the trip takes 2D/beta years (eq:twn-trip), and the clock of the traveller reads that time divided by
   gamma. Light needs 2D years to go to the star and back, so the dashed rays of light out and back lie inside the bent
   world line. Both axes use one scale, chosen so that the whole trip fills the height of the diagram, so the diagram
   shrinks as the trip gets longer. The start values are the trip of ex:twn-ages: 0.8c and 4 light years, 10 years at
   home and 6 years for the traveller. */
phbFigure("twn-trip", (function () {
  var W = 470, H = 300;
  var X0 = 78, Y0 = 268, HT = 228;                           // the origin in px, and the height of the whole trip
  var STEPS = [0.5, 1, 2, 5, 10];
  var WORDS = {
    en: { x: " (light years)", ct: " (years)", star: "star", earth: "Earth", trav: "traveller",
      speed: "Speed", dist: "Distance to the star", ly: " light years", home: "Clock at home",
      clock: "Clock of the traveller", diff: "Difference", yr: " years" },
    vi: { x: " (năm ánh sáng)", ct: " (năm)", star: "ngôi sao", earth: "Trái Đất", trav: "người du hành",
      speed: "Tốc độ", dist: "Khoảng cách tới ngôi sao", ly: " năm ánh sáng", home: "Đồng hồ ở nhà",
      clock: "Đồng hồ của người du hành", diff: "Chênh lệch", yr: " năm" },
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function pl(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function arrow(c, h, x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, d = v.D, g = 1 / Math.sqrt(1 - b * b), home = 2 * d / b, tau = home / g;
      return { gamma: g, home: home, tau: tau, diff: home - tau, light: 2 * d, say: b > 0.945 ? "fast" : "trip" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], out = [], k, b = v.beta, d = v.D, T = m.home;
      var n = function (x, dg) {                              // a true minus, and no minus before a zero
        var s = t.num(x, dg);
        return /[1-9]/.test(s) ? s.replace("-", "\u2212") : s.replace("-", "");
      };
      var K = HT / T;                                         // px per year and per light year
      var px = function (x) { return X0 + K * x; }, py = function (ct) { return Y0 - K * ct; };
      var st = STEPS.filter(function (s) { return T / s <= 6; })[0], dg = st < 1 ? 1 : 0;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the axes, with their names and ticks
      var xe = px(d) + 22, yt = py(T) - 16;
      out.push(arrow("axis", "fill-ink", X0 - 6, Y0, xe, Y0), arrow("axis", "fill-ink", X0, Y0 + 6, X0, yt));
      out.push(tx("lab", xe + 5, Y0 + 4, it("x") + w.x, "start"));
      out.push(tx("lab", X0 - 8, yt + 8, it("ct") + w.ct, "end"));
      for (k = 1; k * st <= T + 1e-9; k++) {
        out.push(ln("tick", X0 - 4, py(k * st), X0, py(k * st)));
        out.push(tx("num", X0 - 7, py(k * st) + 3.5, n(k * st, dg), "end"));
      }
      for (k = 1; k * st <= d + 1e-9; k++) {
        out.push(ln("tick", px(k * st), Y0, px(k * st), Y0 + 4), tx("num", px(k * st), Y0 + 15, n(k * st, dg)));
      }
      // the star, the light out and back, the twin at home and the traveller
      out.push(ln("alt", px(d), Y0, px(d), py(T)), tx("lab", px(d), py(T) - 6, w.star));
      out.push(pl("ref", [[px(0), py(0)], [px(d), py(d)], [px(0), py(2 * d)]]));
      out.push(ln("line", X0, Y0, X0, py(T)));
      out.push(pl("path", [[px(0), py(0)], [px(d), py(T / 2)], [px(0), py(T)]]));
      out.push(circ("dot", X0, Y0, 3), circ("dot-a", px(d), py(T / 2), 3.5), circ("dot", X0, py(T), 3.5));
      out.push(tx("lab a", px(d) + 6, py(T / 2) + 4, w.trav, "start"));
      out.push(tx("lab", X0 - 8, py((Math.floor(T / 2 / st) + 0.5) * st) + 4, w.earth, "end"));
      // the numbers at the right
      var xr = 292, y = 52;
      var rows = [["lab", w.speed, n(b, 2) + it("c")], ["lab", w.dist, n(d, 1) + w.ly],
        ["lab", w.home, n(m.home, 2) + w.yr], ["lab a", w.clock, n(m.tau, 2) + w.yr],
        ["lab", w.diff, n(m.diff, 2) + w.yr]];
      rows.forEach(function (r) {
        out.push(tx(r[0], xr, y, r[1], "start"), tx(r[0], xr + 10, y + 17, r[2], "start"));
        y += 44;
      });
      return out.join("");
    },
  };
})());
