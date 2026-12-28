/* B1, chapter 12, fig:saf-risk. The risk of death of a pedestrian hit by the front of a car, P = 1/(1 + exp(-z)) with
   z = -7.850 + 0.1095 v (eq:saf-risk, Richards 2010), with its ranges of 95 percent confidence at 20 to 70 miles per
   hour and the weighted fits of Ashton and Mackay (open circles) and GIDAS (dots) at 30 and 40 miles per hour, drawn
   2.5 km/h to each side, as the still picture figs/B1/b1-12-risk.py and data/B1/pedestrian-risk/extract. The reader
   sets a speed, marked by a dot on the curve, and a factor f of outcome-based sampling: a sample with f times too many
   deaths for each survivor, fitted without weights, gives the odds f P/(1 - P), drawn dashed. */
phbFigure("saf-risk", (function () {
  var W = 480, H = 280, X0 = 58, X1 = 440, YT = 18, YB = 228, B0 = -7.850, B1 = 0.1095, DODGE = 2.5;
  var BARS = [[32.19, 0.003, 0.054], [48.28, 0.025, 0.190], [64.37, 0.078, 0.702], [80.47, 0.164, 0.972],
    [96.56, 0.291, 0.998], [112.65, 0.455, 1.000]];
  var AM = [[48.28, 9], [64.37, 50]], GI = [[48.28, 7], [64.37, 25]];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function PX(v) { return X0 + (X1 - X0) * v / 120; }
  function PY(p) { return YB - (YB - YT) * p / 100; }
  function risk(v, fac) { var o = fac * Math.exp(B0 + B1 * v); return 100 * o / (1 + o); }
  function curve(c, fac) {
    var q = [], s;
    for (s = 0; s <= 120; s += 1) q.push(f(PX(s)) + "," + f(PY(risk(s, fac))));
    return '<polyline class="' + c + '" points="' + q.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { v: v.v, f: v.f, P: risk(v.v, 1), Pu: risk(v.v, v.f), say: v.f > 1 ? "biased" : "fit" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      for (k = 0; k <= 100; k += 25) {
        out.push(ln("tick", X0 - 4, PY(k), X0, PY(k)), tx("num", X0 - 7, PY(k) + 4, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 120; k += 20) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4), tx("num", PX(k), YB + 16, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("num", X1, YB + 34, it("v") + " (km/h)", "end"));
      out.push(tx("num", X0, YT - 6, it("P") + " (%)", "start"));
      if (v.f > 1) out.push(curve("alt", v.f));
      out.push(curve("path", 1));
      BARS.forEach(function (b) {
        out.push(ln("soft", PX(b[0]), PY(100 * b[1]), PX(b[0]), PY(100 * b[2])),
          ln("soft", PX(b[0]) - 3, PY(100 * b[1]), PX(b[0]) + 3, PY(100 * b[1])),
          ln("soft", PX(b[0]) - 3, PY(100 * b[2]), PX(b[0]) + 3, PY(100 * b[2])));
      });
      AM.forEach(function (p) {
        out.push('<circle class="body" cx="' + f(PX(p[0] - DODGE)) + '" cy="' + f(PY(p[1])) + '" r="3.5"/>');
      });
      GI.forEach(function (p) {
        out.push('<circle class="dot" cx="' + f(PX(p[0] + DODGE)) + '" cy="' + f(PY(p[1])) + '" r="3"/>');
      });
      out.push(tx("lab", PX(64.37 - DODGE - 2) - 4, PY(50) + 4, vi ? "Ashton và Mackay" : "Ashton and Mackay", "end"));
      out.push(tx("lab", PX(64.37 + DODGE + 0.5) + 5, PY(25) + 4, "GIDAS", "start"));
      out.push('<circle class="dot-a" cx="' + f(PX(v.v)) + '" cy="' + f(PY(m.P)) + '" r="4.5"/>');
      if (v.f > 1) {
        // the label of the dashed curve, to the left of the point where it reaches 80 percent
        k = (Math.log(4 / v.f) - B0) / B1;
        out.push(tx("lab", PX(k) - 6, PY(80) + 4, vi ? "không có trọng số" : "no weights", "end"));
        out.push('<circle class="soft" cx="' + f(PX(v.v)) + '" cy="' + f(PY(m.Pu)) + '" r="4"/>');
      }
      return out.join("");
    },
  };
})());
