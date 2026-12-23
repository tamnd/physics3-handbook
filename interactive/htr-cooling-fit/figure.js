/* T1, chapter 5, fig:htr-lab-curves. The simulated readings of the two mugs every fifth minute, copied from
   figs/T1/_t1_05_lab.py, with the curve T = 21 + (T0 - 21) exp(-t/tau) that the reader fits. On the left the
   temperature, on the right the logarithm of the excess over the room, where the curve is a straight line, as in the
   still program figs/T1/t1-05-lab-curves.py. */
phbFigure("htr-cooling-fit", (function () {
  var DATA = [[74.0625, 70.6875, 67.3125, 64.4375, 61.625, 59.125, 56.625, 54.375, 52.25, 50.1875, 48.4375, 46.625, 44.875,
    43.4375, 41.9375, 40.6875, 39.4375, 38.25, 37.125], [72.9375, 67.25, 62.5, 58.3125, 54.6875, 51.5, 48.75, 46.1875,
    43.875, 41.9375, 40.0, 38.375, 36.8125, 35.4375, 34.1875, 33.0, 32.0, 31.0, 30.125]];
  var TA = 21, C = 1270, END = 90;
  var W = 380, H = 214, YB = 178, YT = 26, AX = 34, AW = 142, BX = 230, BW = 138;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function fit(v, t) { return TA + (v.T0 - TA) * Math.exp(-t / v.tau); }
  function YA(T) { return YB - (YB - YT) * (T - 20) / 62; }
  function YL(T) { return YB - (YB - YT) * (Math.log(T - TA) - 1) / 3.3; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = DATA[v.mug - 1], i, e, s = 0, sq = 0, rms, say;
      for (i = 0; i < d.length; i++) { e = fit(v, 5 * i) - d[i]; s += e; sq += e * e; }
      rms = Math.sqrt(sq / d.length);
      if (v.mug === 1 && rms < 0.15) say = "good";
      else if (v.mug === 2 && rms < 0.7) say = "bends";
      else say = s > 0 ? "above" : "below";
      return { rms: rms, ha: C / (60 * v.tau), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = DATA[v.mug - 1], pts = [], k;
      out.push(ln("axis", AX, YB, AX + AW, YB), ln("axis", AX, YB, AX, YT - 6));
      out.push(ln("axis", BX, YB, BX + BW, YB), ln("axis", BX, YB, BX, YT - 6));
      for (k = 0; k <= END; k += 30) {
        out.push(ln("tick", AX + AW * k / END, YB, AX + AW * k / END, YB + 4), tx("num", AX + AW * k / END, YB + 15, t.num(k, 0)));
        out.push(ln("tick", BX + BW * k / END, YB, BX + BW * k / END, YB + 4), tx("num", BX + BW * k / END, YB + 15, t.num(k, 0)));
      }
      for (k = 20; k <= 80; k += 20) out.push(ln("tick", AX - 4, YA(k), AX, YA(k)), tx("num", AX - 6, YA(k) + 3.5, t.num(k, 0), "end"));
      for (k = 1; k <= 4; k++) {
        out.push(ln("tick", BX - 4, YL(TA + Math.exp(k)), BX, YL(TA + Math.exp(k))),
          tx("num", BX - 6, YL(TA + Math.exp(k)) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 0; k <= END; k += 1) pts.push(f(AX + AW * k / END) + "," + f(YA(fit(v, k))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("path", BX, YL(fit(v, 0)), BX + BW, YL(fit(v, END))));
      for (k = 0; k < d.length; k++) {
        out.push('<circle class="dot" cx="' + f(AX + AW * 5 * k / END) + '" cy="' + f(YA(d[k])) + '" r="2.4"/>');
        out.push('<circle class="dot" cx="' + f(BX + BW * 5 * k / END) + '" cy="' + f(YL(d[k])) + '" r="2.4"/>');
      }
      out.push(tx("lab", AX - 6, YT - 12, '<tspan class="it">T</tspan> (°C)', "start"));
      out.push(tx("lab", BX - 6, YT - 12, 'ln (<tspan class="it">T</tspan> − <tspan class="it">T</tspan>' +
        '<tspan class="sub" dy="3">a</tspan><tspan dy="-3">)/K</tspan>', "start"));
      out.push(tx("lab", AX + AW, YB + 29, '<tspan class="it">t</tspan> (min)', "end"));
      out.push(tx("lab", BX + BW, YB + 29, '<tspan class="it">t</tspan> (min)', "end"));
      return out.join("");
    },
  };
})());
