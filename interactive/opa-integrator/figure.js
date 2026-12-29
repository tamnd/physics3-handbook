/* E2, chapter 5, fig:opa-integrator-wave. The integrator of ex:opa-slope (R = 10 kohm, C = 100 nF, RC = 1.0 ms, with
   R_p = 1 Mohm across C) on one supply of 5.0 V, V_ref = 2.5 V, fed a square wave of +-va about V_ref at the
   frequency f, as panel (a) of figs/E2/e2-05-integrator-wave.py. With R_p the steady output u about its middle obeys
   R_p C du/dt = -u -+ (R_p/R) va, so each half period is an arc of an exponential with the time constant
   tau = R_p C = 0.10 s, and the size from peak to peak is 2 (R_p/R) va tanh(1/(4 f tau)). An offset V_OS of the
   op-amp moves the middle by V_OS (1 + R_p/R). The output cannot pass 25 mV from either supply, and the drawing
   stops it there;
   the size from peak to peak in the readout is that of the drawn wave. The start values, 0.20 V at 100 Hz with no
   offset, give the triangle of the text: 200 V/s and 1.0 V from peak to peak, from 2.0 V to 3.0 V. */
phbFigure("opa-integrator", (function () {
  var W = 400, H = 270, X0 = 52, X1 = 360;
  var R = 10e3, C = 100e-9, RP = 1e6, TAU = RP * C, VREF = 2.5, LO = 0.025, HI = 4.975;
  var TY0 = 62, TY1 = 22, BY0 = 236, BY1 = 92;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dx="1" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  // the time runs over two periods; the input is drawn on +-1.2 V, the output on 0 to 5 V
  function X(ph) { return X0 + (X1 - X0) * ph / 2; }
  function TY(v) { return TY0 - (TY0 - TY1) * (v + 1.2) / 2.4; }
  function BY(v) { return BY0 - (BY0 - BY1) * v / 5; }
  // the steady output about its middle at the phase ph (in periods) for the size K = (R_p/R) va and A = K tanh(x)
  function u(ph, per, K, A) {
    var p = ph % 1, half = p < 0.5;
    var t = (half ? p : p - 0.5) * per;
    return half ? -K + (A + K) * Math.exp(-t / TAU) : K - (A + K) * Math.exp(-t / TAU);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var per = 1 / v.f, K = RP / R * v.va, A = K * Math.tanh(per / (4 * TAU));
      var mid = VREF + v.vos / 1000 * (1 + RP / R), top = mid + A, bot = mid - A;
      var ideal = v.va * per / (2 * R * C);
      var pp = Math.min(top, HI) - Math.max(bot, LO);
      return { slope: v.va / (R * C), pp: pp, pct: 100 * pp / ideal, mid: mid, A: A,
        say: top > HI || bot < LO ? "clip" : pp < 0.98 * ideal ? "leak" : "good" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var per = 1 / v.f, K = RP / R * v.va, A = m.A, ms = 1000 * per;
      // the input, above
      out.push(ln("axis", X0, TY(0), X1 + 8, TY(0)), ln("axis", X0, TY0 + 4, X0, TY1 - 4));
      out.push(tx("lab", X0 - 6, TY1 - 8, it("v") + sub("in") + " (V)", "start"));
      out.push(tx("num", X0 - 6, TY(1) + 3.5, "1", "end"), tx("num", X0 - 6, TY(0) + 3.5, "0", "end"),
        tx("num", X0 - 6, TY(-1) + 3.5, "−1", "end"));
      out.push(ln("tick", X0 - 4, TY(1), X0, TY(1)), ln("tick", X0 - 4, TY(-1), X0, TY(-1)));
      var sq = [];
      for (k = 0; k < 4; k++) {
        var s = k % 2 === 0 ? v.va : -v.va;
        sq.push(f(X(k / 2)) + "," + f(TY(s)), f(X((k + 1) / 2)) + "," + f(TY(s)));
      }
      out.push('<polyline class="path" points="' + sq.join(" ") + '"/>');
      // the output, below, with the supply limits and V_ref dashed
      out.push(ln("axis", X0, BY0, X1 + 8, BY0), ln("axis", X0, BY0, X0, BY1 - 6));
      out.push(tx("lab", X0 - 6, BY1 - 12, it("v") + sub("out") + " (V)", "start"));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", X0 - 4, BY(k), X0, BY(k)), tx("num", X0 - 6, BY(k) + 3.5, String(k), "end"));
      }
      out.push(ln("alt", X0, BY(VREF), X1, BY(VREF)), tx("lab", X1 + 4, BY(VREF) + 4, it("V") + sub("ref"), "start"));
      out.push(ln("alt", X0, BY(5), X1, BY(5)));
      for (k = 0; k <= 2; k++) {
        out.push(ln("tick", X(k), BY0, X(k), BY0 + 4), tx("num", X(k), BY0 + 15, t.num(k * ms, ms < 10 ? 1 : 0)));
      }
      out.push(tx("lab", X1 + 8, BY0 + 30, it("t") + " (ms)", "end"));
      var pts = [];
      for (k = 0; k <= 400; k++) {
        var ph = 2 * k / 400, y = Math.min(HI, Math.max(LO, m.mid + u(ph === 2 ? 0 : ph, per, K, A)));
        pts.push(f(X(ph)) + "," + f(BY(y)));
      }
      out.push('<polyline class="path a" points="' + pts.join(" ") + '"/>');
      var pp = t.num(m.pp, 2) + " V " + (t.lang === "vi" ? "từ đỉnh tới đỉnh" : "peak to peak");
      out.push(tx("lab a", X1 + 8, TY1 - 8, pp, "end"));
      return out.join("");
    },
  };
})());
