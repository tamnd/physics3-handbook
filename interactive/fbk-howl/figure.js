/* E2, chapter 6, fig:fbk-howl. The loop gain of a microphone at d metres from its speaker, eq:fbk-howl:
   L = (k/d) B(f) exp(-2 pi i f d/c), with the band B(f) = 1/(1 + i Q (f/f_s - f_s/f)), f_s = 2.5 kHz, Q = 1.5 and
   c = 343 m/s, as the still program figs/E2/e2-06-howl.py. The allowed pitches are those where the phase is a whole
   number of turns, 2 pi f d/c + arctan(Q (f/f_s - f_s/f)) = 2 pi n, found by halving between 1 Hz and 6 kHz; the
   winner is the allowed pitch with the largest |B|. The reader sets the distance and the gain at 1 m. The start, 1.0 m
   and k = 1.05, is the case of the text: 2407 Hz with |L| = 1.043. */
phbFigure("fbk-howl", (function () {
  var W = 400, H = 250, X0 = 52, X1 = 372, Y0 = 206, Y1 = 30;
  var C = 343, FS = 2500, Q = 1.5, LO = 1000, HI = 4500;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function band(fr) { var u = Q * (fr / FS - FS / fr); return 1 / Math.sqrt(1 + u * u); }
  function turn(fr, d) { return 2 * Math.PI * fr * d / C + Math.atan(Q * (fr / FS - FS / fr)); }
  // the allowed pitches up to 6 kHz: turn(f) rises from -pi/2, so each n >= 0 has one root
  function allowed(d) {
    var out = [], n, lo, hi, k;
    for (n = 0; turn(6000, d) >= 2 * Math.PI * n; n++) {
      lo = 1; hi = 6000;
      for (k = 0; k < 80; k++) {
        var m = (lo + hi) / 2;
        if (turn(m, d) < 2 * Math.PI * n) { lo = m; } else { hi = m; }
      }
      out.push((lo + hi) / 2);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var al = allowed(v.d), i, best = 0;
      for (i = 1; i < al.length; i++) { if (band(al[i]) > band(al[best])) { best = i; } }
      var fw = al[best], lw = v.k / v.d * band(fw);
      var sp = best + 1 < al.length ? al[best + 1] - fw : fw - al[best - 1];
      return { tau: 1000 * v.d / C, fw: fw, lw: lw, sp: sp, say: lw > 1 ? "howl" : "quiet", al: al };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var top = Math.max(1.5, Math.ceil(1.15 * v.k / v.d * 2) / 2), step = top > 3 ? 1 : 0.5;
      function X(fr) { return X0 + (X1 - X0) * (fr - LO) / (HI - LO); }
      function Y(y) { return Y0 - (Y0 - Y1) * y / top; }
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      for (k = 1; k <= 4; k++) {
        out.push(ln("tick", X(1000 * k), Y0, X(1000 * k), Y0 + 4), tx("num", X(1000 * k), Y0 + 15, String(k)));
      }
      for (k = 0; k <= top + 1e-9; k += step) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 6, Y(k) + 3.5, t.num(k, step < 1 ? 1 : 0), "end"));
      }
      out.push(tx("lab", X0 - 6, Y1 - 12, "|" + it("L") + "|", "start"));
      out.push(tx("lab", X1 + 8, Y0 + 32, it("f") + " (kHz)", "end"));
      out.push(ln("alt", X0, Y(1), X1, Y(1)));
      var pb = [];
      for (k = 0; k <= 300; k++) {
        var fr = LO + (HI - LO) * k / 300;
        pb.push(f(X(fr)) + "," + f(Y(v.k / v.d * band(fr))));
      }
      out.push('<polyline class="alt" fill="none" points="' + pb.join(" ") + '"/>');
      m.al.forEach(function (p) {
        if (p < LO || p > HI) { return; }
        var y = Y(v.k / v.d * band(p)), win = p === m.fw;
        out.push(ln(win ? "path" : "line", X(p), Y0, X(p), y), circ(win ? "dot-a" : "dot", X(p), y, win ? 3.6 : 2.6));
      });
      var lab = t.num(m.fw, 0) + " Hz, |" + it("L") + "| = " + t.num(m.lw, 3);
      out.push(tx("lab a", X1 + 8, Y1 - 12, lab, "end"));
      return out.join("");
    },
  };
})());
