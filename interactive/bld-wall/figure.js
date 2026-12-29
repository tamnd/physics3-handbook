/* B2, chapter 5, fig:bld-wall. The temperature through a wall from the street to a room at 27 °C, as in
   figs/B2/b2-05-wall.py: from the outside, foam of conductivity 0.04 W/(m K), 15 mm of cement plaster (0.93), solid
   brick (0.81) and 15 mm of plaster, with surface resistances 0.04 outside and 0.13 inside (eq:bld-u; refs/bxd2017,
   refs/iso1996). The reader sets the thickness of the brick and of the foam and the outdoor temperature. The
   flux is q = (t_out - 27)/R, and each layer takes a fall q d/k. At the start, 220 mm of brick, no foam and 35 °C,
   U = 2.11 W/(m^2 K), q = 16.9 W/m^2 and the inner face is at 29.2 °C; with 50 mm of foam, 0.58, 4.6 and 27.6
   (ex:bld-brick-wall). */
phbFigure("bld-wall", (function () {
  var W = 380, H = 240, X0 = 46, X1 = 350, Y0 = 205, Y1 = 22, XMIN = -500, XMAX = 60, TMIN = 26, TMAX = 41;
  var KF = 0.04, KP = 0.93, KB = 0.81, RSI = 0.13, RSE = 0.04, TIN = 27;
  var TXT = { en: ["foam", "brick", "street", "room"], vi: ["xốp", "gạch", "đường phố", "phòng"] };
  function f(x) { return Number(x).toFixed(2); }
  function px(x) { return X0 + (X1 - X0) * (x - XMIN) / (XMAX - XMIN); }
  function py(t) { return Y0 - (Y0 - Y1) * (t - TMIN) / (TMAX - TMIN); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x0, x1) {
    return '<rect class="' + c + '" x="' + f(px(x0)) + '" y="' + f(Y1) + '" width="' + f(px(x1) - px(x0)) +
      '" height="' + f(Y0 - Y1) + '"/>';
  }
  /* The layers from the street to the room, as [thickness in m, conductivity]. */
  function layers(v) {
    var out = v.foam > 0 ? [[v.foam / 1000, KF]] : [];
    return out.concat([[0.015, KP], [v.brick / 1000, KB], [0.015, KP]]);
  }
  function solve(v) {
    var ls = layers(v), r = RSI + RSE, i, temps;
    for (i = 0; i < ls.length; i++) r += ls[i][0] / ls[i][1];
    var q = (v.tout - TIN) / r;
    temps = [v.tout - q * RSE];
    for (i = 0; i < ls.length; i++) temps.push(temps[i] - q * ls[i][0] / ls[i][1]);
    return { r: r, q: q, temps: temps, ls: ls };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = solve(v);
      return { u: 1 / s.r, q: s.q, tface: s.temps[s.temps.length - 1],
               say: v.foam / 1000 / KF > v.brick / 1000 / KB ? "foam" : "brick" };
    },
    draw: function (v, m, t) {
      var L = t.lang === "vi" ? "vi" : "en", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = solve(v), k, x = 0, i, pts;
      for (i = 0; i < s.ls.length; i++) x -= 1000 * s.ls[i][0];
      /* the layers, from the outer face at x to the inner face at 0 */
      var xa = x;
      for (i = 0; i < s.ls.length; i++) {
        var d = 1000 * s.ls[i][0];
        out.push(rect(s.ls[i][1] === KF ? "fill-soft" : "fill-grid", xa, xa + d));
        if (i > 0) out.push(ln("muted", px(xa), Y1, px(xa), Y0));
        if (s.ls[i][1] !== KP && d >= 40) out.push(tx("lab", px(xa + d / 2), Y0 - 6, TXT[L][s.ls[i][1] === KF ? 0 : 1]));
        xa += d;
      }
      for (k = TMIN; k <= TMAX; k += 3) {
        out.push(ln("tick", X0 - 4, py(k), X0, py(k)), tx("num", X0 - 7, py(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = -400; k <= 0; k += 100) {
        out.push(ln("tick", px(k), Y0, px(k), Y0 + 4), tx("num", px(k), Y0 + 15, t.num(k, 0)));
      }
      pts = [[XMIN, v.tout], [x, v.tout]];
      xa = x;
      pts.push([x, s.temps[0]]);
      for (i = 0; i < s.ls.length; i++) { xa += 1000 * s.ls[i][0]; pts.push([xa, s.temps[i + 1]]); }
      pts.push([0, TIN], [XMAX, TIN]);
      out.push('<polyline class="path" points="' + pts.map(function (p) { return f(px(p[0])) + "," + f(py(p[1])); }).join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(px(0)) + '" cy="' + f(py(m.tface)) + '" r="3.5"/>');
      out.push(tx("lab a", px(0) - 6, py(m.tface) + 15, t.num(m.tface, 1), "end"));
      out.push(tx("lab", px(XMIN) + 6, py(v.tout) - 7, TXT[L][2], "start"));
      out.push(tx("lab", X1, py(TIN) - 7, TXT[L][3], "end"));
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 + 6, Y1 - 6, '<tspan class="it">t</tspan> (°C)', "start"));
      out.push(tx("lab", X1 + 8, Y0 + 28, '<tspan class="it">x</tspan> (mm)', "end"));
      return out.join("");
    },
  };
})());
