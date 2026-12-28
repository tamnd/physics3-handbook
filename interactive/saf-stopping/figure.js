/* B1, chapter 12, fig:saf-stop-speed. The stopping distance d = v t_r + v^2/(2 mu g) of eq:saf-stopping against the
   speed v, 0 to 100 km/h, on a dry road (mu = 0.8) and a wet road (mu = 0.5), with the reaction distance v t_r as a
   dashed line, as the still picture figs/B1/b1-12-stop-speed.py. The reader sets the reaction time and the speed of
   the dots. The curves stop at the top of the picture, 125 m. */
phbFigure("saf-stopping", (function () {
  var W = 480, H = 280, X0 = 58, X1 = 440, YT = 18, YB = 228, VMAX = 100, DMAX = 125, G = 9.80665;
  var MU = { dry: 0.8, wet: 0.5 };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function PX(v) { return X0 + (X1 - X0) * v / VMAX; }
  function PY(d) { return YB - (YB - YT) * d / DMAX; }
  function stop(v, tr, mu) { var u = v / 3.6; return u * tr + u * u / (2 * mu * G); }
  function curve(c, fn) {
    var pts = [], v, d, prev = 0;
    for (v = 0; v <= VMAX; v += 1) {
      d = fn(v);
      if (d > DMAX) { pts.push(f(PX(v - 1 + (DMAX - prev) / (d - prev))) + "," + f(PY(DMAX))); break; }
      pts.push(f(PX(v)) + "," + f(PY(d)));
      prev = d;
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = v.v / 3.6;
      return { v: v.v, dr: u * v.tr, dry: stop(v.v, v.tr, MU.dry), wet: stop(v.v, v.tr, MU.wet), say: "stop" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      for (k = 0; k <= 120; k += 20) {
        out.push(ln("grid", X0, PY(k), X1, PY(k)), tx("num", X0 - 6, PY(k) + 4, t.num(k, 0), "end"));
      }
      for (k = 0; k <= VMAX; k += 20) {
        out.push(ln("grid", PX(k), YB, PX(k), YT), ln("tick", PX(k), YB, PX(k), YB + 4),
          tx("num", PX(k), YB + 16, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("num", X1, YB + 34, it("v") + " (km/h)", "end"));
      out.push(tx("num", X0, YT - 6, it("d") + " (m)", "start"));
      out.push(curve("alt", function (s) { return s / 3.6 * v.tr; }));
      out.push(curve("path", function (s) { return stop(s, v.tr, MU.dry); }));
      out.push(curve("line", function (s) { return stop(s, v.tr, MU.wet); }));
      var dryL = stop(86, v.tr, MU.dry), wetL = stop(62, v.tr, MU.wet), rL = 92 / 3.6 * v.tr;
      if (dryL < DMAX - 8) out.push(tx("lab a", PX(86) + 6, PY(dryL) + 14, vi ? "khô" : "dry", "start"));
      if (wetL < DMAX - 8) out.push(tx("lab", PX(62) - 6, PY(wetL) - 6, vi ? "ướt" : "wet", "end"));
      out.push(tx("lab", PX(92), PY(rL) + 16, vi ? "phản ứng" : "reaction"));
      if (m.wet <= DMAX) out.push('<circle class="dot" cx="' + f(PX(v.v)) + '" cy="' + f(PY(m.wet)) + '" r="4"/>');
      if (m.dry <= DMAX) out.push('<circle class="dot-a" cx="' + f(PX(v.v)) + '" cy="' + f(PY(m.dry)) + '" r="4"/>');
      return out.join("");
    },
  };
})());
