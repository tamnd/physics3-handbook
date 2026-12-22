/* T1, chapter 4, fig:cal-lab-fit. The model behind the simulated readings of part 1 of lab:cal-kettle: a kettle of
   power P and heat capacity Ck heats m of water (4186 J/(kg K)) from 15 to 60 °C, and loses k watts for each kelvin
   above a room at 20 °C. Then C dtheta/dt = P - k (theta - 20), with C = m 4186 + Ck, and the time of the heating is
   t = (C/k) ln[(P - k(15 - 20))/(P - k(60 - 20))], or C 45/P with no loss. The meter reads E = P t. For the five masses
   of the lab, 0.50 to 1.50 kg, the figure fits a straight line of E against m 45 K by least squares. The dashed line
   is E = 4186 m 45 K, the energy of the water by itself. At the start values (2.2 kW, 620 J/K, 2.5 W/K) the model is
   the one of the still program figs/T1/t1-04-lab-fit.py, before its readings were rounded to the steps of the probe
   and of the meter. */
phbFigure("cal-kettle", (function () {
  var C = 4186, TA = 15, TB = 60, ROOM = 20, DT = TB - TA, MS = [0.5, 0.75, 1, 1.25, 1.5];
  var XHI = 70, EHI = 400;
  var W = 380, H = 232, GX0 = 42, GX1 = 362, YB = 200, YT = 26;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function X(x) { return GX0 + (GX1 - GX0) * x / XHI; }
  function Y(e) { return YB - (YB - YT) * e / EHI; }
  // the energy in kJ that the meter counts for the mass m
  function energy(v, m) {
    var cap = m * C + v.ck, t;
    if (v.loss < 1e-9) t = cap * DT / v.p;
    else t = cap / v.loss * Math.log((v.p - v.loss * (TA - ROOM)) / (v.p - v.loss * (TB - ROOM)));
    return v.p * t / 1000;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = MS.length, sx = 0, sy = 0, sxx = 0, sxy = 0, k, x, e, slope, icpt;
      for (k = 0; k < n; k++) {
        x = MS[k] * DT; e = energy(v, MS[k]);
        sx += x; sy += e; sxx += x * x; sxy += x * e;
      }
      slope = (n * sxy - sx * sy) / (n * sxx - sx * sx);
      icpt = (sy - slope * sx) / n;
      var err = 100 * (slope / (C / 1000) - 1);
      return { slope: slope, icpt: icpt, ckfit: icpt / DT, err: err, say: err < 0.05 ? "no-loss" : "loss" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x;
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= XHI; k += 10) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      }
      for (k = 0; k <= EHI; k += 100) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("E") + " (kJ)", "start"));
      out.push(tx("lab", GX1, YB + 28, it("m") + " Δ" + it("θ") + " (kg K)", "end"));
      out.push(ln("alt", X(0), Y(0), X(XHI), Y(C / 1000 * XHI)));
      out.push(ln("path", X(0), Y(m.icpt), X(XHI), Y(m.icpt + m.slope * XHI)));
      for (k = 0; k < MS.length; k++) {
        x = MS[k] * DT;
        out.push('<circle class="dot" cx="' + f(X(x)) + '" cy="' + f(Y(energy(v, MS[k]))) + '" r="3"/>');
      }
      out.push(tx("lab a", X(4), Y(m.icpt) - 7, (vi ? "hệ số chặn " : "intercept ") + t.num(m.icpt, 1) + " kJ", "start"));
      out.push(tx("lab", X(42), Y(C / 1000 * 42) + 16, (vi ? "chỉ riêng nước" : "the water by itself"), "start"));
      out.push(tx("lab a", X(6), YT, (vi ? "độ dốc " : "slope ") + t.num(m.slope, 3) + " kJ/(kg K)", "start"));
      return out.join("");
    },
  };
})());
