/* T1, chapter 4, fig:cal-adiabat. An isotherm (dashed) and an adiabat (accent) through the state 100 kPa, 1.0 L and
   20 °C. The isotherm is p V = 100 J; the adiabat is p V^gamma fixed (eq:hwk-adiabat), and along it T V^(gamma - 1)
   is fixed (eq:cal-adiabat-temp). The volume V moves the second state along both curves. At the start values (air,
   gamma = 1.40, V = 0.5 L) the pressures are 200 and 263.9 kPa, as in the still program figs/T1/t1-04-adiabat.py,
   which draws the same curves on a pressure axis that ends at 300 kPa. */
phbFigure("cal-adiabat", (function () {
  var P0 = 100, V0 = 1.0, T0 = 293.15, VLO = 0.2, VHI = 2.2, PHI = 500;
  var W = 380, H = 232, GX0 = 42, GX1 = 362, YB = 200, YT = 26;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(V) { return GX0 + (GX1 - GX0) * V / VHI; }
  function Y(p) { return YB - (YB - YT) * p / PHI; }
  // the points of a curve p(V) that lie inside the graph
  function curve(p) {
    var pts = [], k, V;
    for (k = 0; k <= 200; k++) {
      V = VLO + (VHI - VLO) * k / 200;
      if (p(V) <= PHI) pts.push(f(X(V)) + "," + f(Y(p(V))));
    }
    return pts.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = V0 / v.V, ti = Math.pow(r, v.gamma - 1), say;
      if (v.gamma < 1.005) say = "isothermal";
      else if (v.V < 0.975) say = "squeeze";
      else if (v.V > 1.025) say = "expand";
      else say = "start";
      return { piso: P0 * r, padi: P0 * Math.pow(r, v.gamma), factor: ti, tc: T0 * ti - 273.15, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= 4; k++) {
        out.push(ln("tick", X(0.5 * k), YB, X(0.5 * k), YB + 4), tx("num", X(0.5 * k), YB + 15, t.num(0.5 * k, 1)));
      }
      for (k = 0; k <= PHI; k += 100) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("p") + " (kPa)", "start"));
      out.push(tx("lab", GX1, YB + 28, it("V") + " (L)", "end"));
      out.push(ln("ref", X(v.V), YB, X(v.V), Y(Math.min(Math.max(m.piso, m.padi), PHI))));
      out.push('<polyline class="alt" points="' + curve(function (V) { return P0 * V0 / V; }) + '"/>');
      out.push('<polyline class="path" points="' + curve(function (V) { return P0 * Math.pow(V0 / V, v.gamma); }) + '"/>');
      out.push(circ("dot", X(V0), Y(P0), 3.2));
      if (m.piso <= PHI) out.push(circ("dot", X(v.V), Y(m.piso), 3));
      if (m.padi <= PHI) out.push(circ("dot-a", X(v.V), Y(m.padi), 3.4));
      out.push(tx("lab", X(2.05), Y(P0 * V0 / 2.05) - 8, vi ? "đẳng nhiệt" : "isotherm", "end"));
      out.push(tx("lab a", X(1.45), Y(P0 * Math.pow(V0 / 1.45, v.gamma)) + 16, vi ? "đoạn nhiệt" : "adiabat", "end"));
      out.push(tx("lab", GX1, YT, it("γ") + " = " + t.num(v.gamma, 2), "end"));
      return out.join("");
    },
  };
})());
