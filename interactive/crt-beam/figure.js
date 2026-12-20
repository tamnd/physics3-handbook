/* E1, chapter 2, fig:efl-crt. The deflection plates of a cathode-ray tube, to scale in millimetres, as in the still
   program figs/E1/e1-02-crt.py: plates l = 20 mm long and 4 mm apart, a screen D = 200 mm beyond them, and
   e/m = 1.602176634e-19 C / 9.1093837139e-31 kg. The reader sets the field E between the plates and the speed v0 of
   the electrons. Inside the plates the beam bends on a parabola, y = a x^2/(2 v0^2) with a = eE/m; it leaves them
   at y1 = a l^2/(2 v0^2) with tan(theta) = a l/v0^2, and lands at ys = y1 + D tan(theta). Extended back, the straight
   beam meets the axis at the middle of the plates. The ranges keep y1 under the 2 mm half gap. At E = 2.0e4 N/C and
   v0 = 3.0e7 m/s it is the still picture: y1 = 0.78 mm, tan(theta) = 0.078 and ys = 16.4 mm. */
phbFigure("crt-beam", (function () {
  var QM = 1.602176634e-19 / 9.1093837139e-31, ME = 9.1093837139e-31, EC = 1.602176634e-19;
  var L = 20, D = 200, GAP = 4;
  var XR = [-62, 262], YR = [-20, 44], S = 1.2, PAD = 3;
  var W = S * (XR[1] - XR[0]) + 2 * PAD, H = S * (YR[1] - YR[0]) + 2 * PAD;
  var WORDS = { en: ["electron gun", "screen", "beam"], vi: ["súng electron", "màn hình", "chùm tia"] };

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return PAD + S * (x - XR[0]); }
  function Y(y) { return PAD + S * (YR[1] - y); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(X(x1)) + '" y1="' + f(Y(y1)) + '" x2="' + f(X(x2)) + '" y2="' + f(Y(y2)) +
      '"/>';
  }
  function rect(c, x0, y0, x1, y1, r) {
    return '<rect class="' + c + '" x="' + f(X(x0)) + '" y="' + f(Y(y1)) + '" width="' + f(S * (x1 - x0)) + '" height="' +
      f(S * (y1 - y0)) + '"' + (r ? ' rx="' + f(r) + '"' : "") + "/>";
  }
  // a dimension line from (x1, y1) to (x2, y2) in mm, with end ticks across it
  function dim(x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1, n = Math.hypot(dx, dy) || 1, nx = -dy / n * 1.6, ny = dx / n * 1.6;
    return ln("muted", x1, y1, x2, y2) + ln("muted", x1 - nx, y1 - ny, x1 + nx, y1 + ny) +
      ln("muted", x2 - nx, y2 - ny, x2 + nx, y2 + ny);
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var A = QM * (v.E * 1e4) * 1e3, vm = v.v * 1e7 * 1e3, t = L / vm;
      var y1 = 0.5 * A * t * t, tan = A * (L / vm) / vm;
      return { y1: y1, tan: tan, ys: y1 + D * tan, K: 0.5 * ME * (v.v * 1e7) * (v.v * 1e7) / EC / 1e3,
        say: v.E > 0 ? "spot" : "straight" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'];
      // the gun, the plates and the screen
      out.push(rect("body", -46, -5, -22, 5, 2), tx("num", X(-34), Y(-5) + 11, w[0]));
      out.push(rect("fill-a", 0, GAP / 2, L, GAP / 2 + 1.2), rect("fill-ink", 0, -GAP / 2 - 1.2, L, -GAP / 2));
      out.push(tx("lab a", X(L / 2), Y(GAP / 2 + 1.2) - 2, "+"), tx("lab", X(L / 2), Y(-GAP / 2 - 1.2) + 9, "−"));
      out.push(rect("fill-ink", L + D - 0.8, -10, L + D + 0.8, 40), tx("num", X(L + D), Y(-10) + 10, w[1]));
      // the axis and the line back to the middle of the plates
      out.push(ln("ref", L, 0, L + D, 0));
      if (m.y1 > 0) out.push(ln("ref", L / 2, 0, L, m.y1));
      // the beam: straight from the gun, a parabola in the plates, straight to the screen
      var pts = [[-22, 0], [0, 0]];
      for (var i = 1; i <= 40; i++) { var x = L * i / 40; pts.push([x, m.y1 * (x / L) * (x / L)]); }
      pts.push([L + D, m.ys]);
      out.push('<polyline class="path" points="' + pts.map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); }).join(" ") +
        '"/>');
      out.push('<circle class="dot-a" cx="' + f(X(L + D)) + '" cy="' + f(Y(m.ys)) + '" r="3"/>');
      // the label of the beam
      out.push(ln("muted", -12, 10, -12, 3), '<polygon class="fill-ink" points="' + f(X(-12)) + "," + f(Y(1.6)) + " " +
        f(X(-12) - 2.2) + "," + f(Y(1.6) - 5) + " " + f(X(-12) + 2.2) + "," + f(Y(1.6) - 5) + '"/>');
      out.push(tx("num", X(-12), Y(10) - 3, w[2]));
      // the dimensions: l under the plates, D under the beam, ys beside the screen
      out.push(dim(0, -9, L, -9), tx("num", X(0), Y(-9) + 11, it("l") + " = " + t.num(2, 1) + " cm", "start"));
      out.push(dim(L, -5, L + D, -5), tx("num", X(L + D / 2), Y(-5) + 11, it("D") + " = 20 cm"));
      if (m.ys > 0.5) {
        out.push(dim(L + D + 5, 0, L + D + 5, m.ys));
        out.push(tx("num", X(L + D + 9), Y(Math.max(m.ys / 2, 2.5)) + 4, t.num(m.ys, 1) + " mm", "start"));
      }
      return out.join("");
    },
  };
})());
