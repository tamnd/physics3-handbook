/* E2, chapter 6, fig:fbk-chatter. A ramp from 2.1 V at 10 V/s over 80 ms, sampled each 0.1 ms, with a noise that is
   the same on every run: each sample adds sigma times the sum of 12 uniform numbers less 6, from the generator
   s -> (1664525 s + 1013904223) mod 2^32 started at 12345, as figs/E2/_e2_06.noise (the products stay below 2^53, so
   the numbers are exact). The ramp goes to the inverting input of a comparator with its threshold at 2.5 V, and of a
   Schmitt trigger with its thresholds at 2.5 V plus and minus half the gap. Both outputs start high. The reader sets
   the noise and the gap; the changes of the two outputs are read out. The start, 20 mV and 0.45 V, is the case of
   the text: 27 changes against 1. */
phbFigure("fbk-schmitt", (function () {
  var W = 400, H = 262, X0 = 52, X1 = 372;
  var N = 800, DT = 1e-4, V0 = 2.1, SLOPE = 10.0, VM = 2.5, VLO = 1.9, VHI = 3.1;
  var YI0 = 118, YI1 = 26;                    // the input plot: 1.9 V at YI0, 3.1 V at YI1, the noise clipped there
  var YC = 162, YS = 214, HS = 22;            // the two output strips: low at YC and YS, high HS above
  var Z = (function () {
    var s = 12345, out = [], i, j, acc;
    for (i = 0; i < N; i++) {
      acc = 0.0;
      for (j = 0; j < 12; j++) {
        s = (1664525 * s + 1013904223) % 4294967296;
        acc += (s + 0.5) / 4294967296;
      }
      out.push(acc - 6.0);
    }
    return out;
  })();

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function vin(k, sig) { return V0 + SLOPE * DT * k + sig * Z[k]; }
  // the outputs (true for high) and the number of changes, gap 0 being the comparator
  function run(sig, gap) {
    var hi = true, outs = [], flips = 0, k, v, nw;
    for (k = 0; k < N; k++) {
      v = vin(k, sig);
      if (gap <= 0) { nw = v < VM; } else { nw = hi ? v < VM + gap / 2 : v < VM - gap / 2; }
      if (nw !== hi) { flips++; hi = nw; }
      outs.push(hi);
    }
    return { outs: outs, flips: flips };
  }
  function X(k) { return X0 + (X1 - X0) * k / N; }
  function strip(cls, outs, y0) {
    var pts = [], k, y, prev = null;
    for (k = 0; k < N; k++) {
      y = outs[k] ? y0 - HS : y0;
      if (prev !== null && y !== prev) { pts.push(f(X(k)) + "," + f(prev)); }
      pts.push(f(X(k)) + "," + f(y));
      prev = y;
    }
    return '<polyline class="' + cls + '" fill="none" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = run(v.sig, 0), s = run(v.sig, v.gap);
      var say = s.flips > 1 ? "chatter" : (c.flips > 1 ? "clean" : "calm");
      return { n0: c.flips, n1: s.flips, say: say, o0: c.outs, o1: s.outs };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, pts = [];
      function Y(u) { u = Math.max(VLO, Math.min(VHI, u)); return YI0 + (YI1 - YI0) * (u - VLO) / (VHI - VLO); }
      out.push(ln("axis", X0, YI0, X1 + 8, YI0), ln("axis", X0, YI0, X0, YI1 - 8));
      [2.0, 2.5, 3.0].forEach(function (u) {
        out.push(ln("tick", X0 - 4, Y(u), X0, Y(u)), tx("num", X0 - 6, Y(u) + 3.5, t.num(u, 1), "end"));
      });
      out.push(tx("lab", X0 + 4, YI1 - 12, it("v") + "<tspan class=\"sub\">in</tspan> (V)", "start"));
      for (k = 0; k < N; k++) { pts.push(f(X(k)) + "," + f(Y(vin(k, v.sig)))); }
      out.push('<polyline class="path" fill="none" points="' + pts.join(" ") + '"/>');
      if (v.gap > 0) {
        out.push(ln("ref", X0, Y(VM + v.gap / 2), X1, Y(VM + v.gap / 2)));
        out.push(ln("ref", X0, Y(VM - v.gap / 2), X1, Y(VM - v.gap / 2)));
      }
      out.push(ln("alt", X0, Y(VM), X1, Y(VM)));
      out.push(tx("lab", X0, YC - HS - 6, vi ? "Bộ so sánh" : "Comparator", "start"));
      out.push(tx("lab", X1, YC - HS - 6, t.num(m.n0, 0) + (vi ? " lần đổi" : (m.n0 === 1 ? " change" : " changes")), "end"));
      out.push(strip("line", m.o0, YC));
      out.push(tx("lab a", X0, YS - HS - 6, vi ? "Trigơ Schmitt" : "Schmitt trigger", "start"));
      out.push(tx("lab a", X1, YS - HS - 6, t.num(m.n1, 0) + (vi ? " lần đổi" : (m.n1 === 1 ? " change" : " changes")), "end"));
      out.push(strip("path", m.o1, YS));
      out.push(ln("axis", X0, YS + 6, X1 + 8, YS + 6));
      for (k = 0; k <= 80; k += 20) {
        out.push(ln("tick", X(k * 10), YS + 6, X(k * 10), YS + 10), tx("num", X(k * 10), YS + 21, String(k)));
      }
      out.push(tx("lab", X1 + 8, YS + 36, it("t") + " (ms)", "end"));
      return out.join("");
    },
  };
})());
