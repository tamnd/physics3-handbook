/* S14, chapter 4, fig:ffa-moon-earth (sec:ffa-air). The same drop of the height h from rest on the Earth
   (g = 9.81 m/s^2) and on the Moon (g_M = 1.62 m/s^2, the NASA Moon Fact Sheet), side by side on the same scales.
   In each panel: the graph of the height y = h - (1/2) g t^2 against the time, 0 to 2 s, dashed for the whole fall;
   an accent dot every 0.1 s up to the time t, as in a strobe spread along the time axis, and a larger dot at t; an
   open dot where the ball lands, at sqrt(2 h/g), with its time. To the right of the graph the ball itself, at its
   height above the ground, joined to its dot by a dashed line. The height axis ends at a round number a little
   above h. At the start values, 1.13 m and 1.20 s, both balls have landed and the graphs are the still
   figs/S14/s14-04-moon-earth.py: 0.480 s on the Earth and 1.18 s on the Moon. */
phbFigure("ffa-moon-earth", (function () {
  var W = 600, H = 300, TOL = 1e-9, GS = [9.81, 1.62], PA = [60, 350], PW = 190, TM = 2, PT = 44, PB = 250, CX = 26;
  var TOPS = [0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 2.5, 3, 3.5];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function path(c, p) { return '<polyline class="' + c + '" points="' + pts(p) + '" style="fill:none"/>'; }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function height(h, g, t) { return t >= Math.sqrt(2 * h / g) - TOL ? 0 : h - 0.5 * g * t * t; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.h, t = v.t, tE = Math.sqrt(2 * h / GS[0]), tM = Math.sqrt(2 * h / GS[1]), say;
      var yE = height(h, GS[0], t), yM = height(h, GS[1], t);
      if (t < TOL) say = "start";
      else if (t < tE - TOL) say = "both";
      else if (t < tM - TOL) say = "earth";
      else say = "landed";
      return { tE: tE, tM: tM, ratio: tM / tE, yE: yE, yM: yM, fE: h - yE, fM: h - yM, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var h = v.h, T = v.t, i, k, q;
      var top = TOPS[TOPS.length - 1];
      for (k = 0; k < TOPS.length; k++) if (TOPS[k] >= 1.08 * h - TOL) { top = TOPS[k]; break; }
      var st = [0.05, 0.1, 0.25, 0.5, 1].filter(function (s) { return s >= top / 7.5 - TOL; })[0];
      var nd = Math.abs(st * 10 - Math.round(st * 10)) > 1e-6 ? 2 : (st < 1 ? 1 : 0);
      var names = vi ? ["Trái Đất", "Mặt Trăng"] : ["Earth", "Moon"];
      function Y(y) { return PB - y * (PB - PT) / top; }
      for (i = 0; i < 2; i++) {
        var g = GS[i], tl = Math.sqrt(2 * h / g), x0 = PA[i];
        var X = function (s) { return x0 + s * PW / TM; };
        // the frame
        for (q = 0; q <= TM + TOL; q += 0.5) {
          out.push(ln("grid", X(q), PT, X(q), PB));
          out.push(tx("num", X(q), PB + 14, t.num(q, q % 1 ? 1 : 0), "middle"));
        }
        for (q = 0; q <= top + TOL; q += st) {
          out.push(ln("grid", x0, Y(q), X(TM), Y(q)));
          out.push(tx("num", x0 - 5, Y(q) + 3.5, t.num(q, q ? nd : 0), "end"));
        }
        out.push(ln("axis", x0, PT - 6, x0, PB), ln("axis", x0, PB, X(TM) + 6, PB));
        out.push(tx("lab", x0, PT - 12, it("y") + " (m)", "middle"));
        out.push(tx("lab", X(TM / 2), PB + 32, it("t") + " (s)", "middle"));
        out.push(tx("lab", X(TM), PT - 12, names[i] + ", " + it("g") + " = " + t.num(g, 2) + " m/s²", "end"));
        // the whole fall, dashed, then the strobe dots up to the time t
        var curve = [];
        for (k = 0; k <= 60; k++) { q = tl * k / 60; curve.push([X(q), Y(h - 0.5 * g * q * q)]); }
        out.push(path("alt", curve));
        for (k = 0; k * 0.1 <= Math.min(T, tl) + TOL; k++) {
          q = k * 0.1;
          if (q > tl - TOL) break;
          out.push(circ("dot-a", X(q), Y(h - 0.5 * g * q * q), 2.4));
        }
        out.push(circ("body", X(tl), Y(0), 3.2, ' style="stroke:var(--accent, #a1381b);stroke-width:1.2"'));
        out.push(tx("lab", X(tl) + (tl > 1.6 ? -12 : 5), Y(0) - 7, t.num(tl, tl < 1 ? 3 : 2) + " s", tl > 1.6 ? "end" : "start"));
        // the ball at the time t, on the graph and beside it
        var yn = i ? m.yM : m.yE, te = Math.min(T, tl), xc = X(TM) + CX;
        out.push(ln("ref", X(te), Y(yn), xc - 7, Y(yn)));
        out.push(circ("dot-a", X(te), Y(yn), 3.6));
        out.push(ln("line", xc - 12, PB, xc + 12, PB));
        out.push(circ("soft", xc, Y(yn) - 6, 6));
      }
      return out.join("");
    }
  };
})());
