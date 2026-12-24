/* F4, chapter 8, fig:stl-two-density. The string of ex:stl-two-densities: 1.0 m long, held at both ends, at the
   tension 4.0 N, with the density mu1 on the left half and mu2 on the right half. The reader sets mu1 and mu2 from
   0.5 g/m to 8 g/m. The modes are sin(k1 x) on the left half and C sin(k2 (L - x)) on the right half, with
   k = omega/c on each half; the frequencies are the roots of k2 sin(k1 a) cos(k2 b) + k1 cos(k1 a) sin(k2 b) = 0,
   found by a scan in steps of 0.05 Hz and bisection. The three rows show modes 1 to 3, each scaled to a peak of 1;
   the heavier half is shaded. Computed from the formula, not simulated. At the start, 1 g/m and 4 g/m, the figure
   is the still picture figs/F4/f4-08-two-density.py: 19.232, 44.013 and 63.246 Hz. */
phbFigure("stl-string", (function () {
  var W = 400, H = 240, T = 4.0, L = 1.0, A = 0.5;
  var X0 = 40, X1 = 290, ROWS = [62, 132, 202], AMP = 24;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function dens(v) { return [clamp(Number(v.mu1) || 1, 0.5, 8), clamp(Number(v.mu2) || 4, 0.5, 8)]; }
  function speeds(v) { var m = dens(v); return [Math.sqrt(T / (1e-3 * m[0])), Math.sqrt(T / (1e-3 * m[1]))]; }
  function F(fr, c) {
    var w = 2 * Math.PI * fr, k1 = w / c[0], k2 = w / c[1];
    return k2 * Math.sin(k1 * A) * Math.cos(k2 * (L - A)) + k1 * Math.cos(k1 * A) * Math.sin(k2 * (L - A));
  }
  function freqs(c) {
    var out = [], lo = 0.05, flo = F(lo, c), hi, fhi, k, mid, fm;
    while (out.length < 3 && lo < 400) {
      hi = lo + 0.05; fhi = F(hi, c);
      if ((flo < 0) !== (fhi < 0)) {
        var a = lo, b = hi, fa = flo;
        for (k = 0; k < 60; k++) {
          mid = (a + b) / 2; fm = F(mid, c);
          if ((fa < 0) === (fm < 0)) { a = mid; fa = fm; } else { b = mid; }
        }
        out.push((a + b) / 2);
      }
      lo = hi; flo = fhi;
    }
    return out;
  }
  function shape(fr, c, x) {
    var w = 2 * Math.PI * fr, k1 = w / c[0], k2 = w / c[1], s = Math.sin(k2 * (L - A)), C;
    C = Math.abs(s) > 1e-6 ? Math.sin(k1 * A) / s : -k1 * Math.cos(k1 * A) / (k2 * Math.cos(k2 * (L - A)));
    return x < A ? Math.sin(k1 * x) : C * Math.sin(k2 * (L - x));
  }
  function PX(x) { return X0 + (X1 - X0) * x / L; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = dens(v), fr = freqs(speeds(v)), say;
      if (Math.abs(m[0] - m[1]) < 0.05) { say = "uniform"; }
      else if (m[1] > m[0]) { say = "right"; }
      else { say = "left"; }
      return { f1: fr[0], f2: fr[1], f3: fr[2], ratio: fr[1] / fr[0], say: say };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var d = dens(v), c = speeds(v), fr = [m.f1, m.f2, m.f3];
      ROWS.forEach(function (y0, i) {
        var n = 200, pts = [], ys = [], k, x, top = 0;
        if (Math.abs(d[0] - d[1]) >= 0.05) {
          var xa = d[1] > d[0] ? PX(A) : PX(0);
          out.push('<rect class="fill-grid" x="' + f(xa) + '" y="' + f(y0 - AMP - 6) + '" width="' + f(PX(A) - PX(0)) +
            '" height="' + f(2 * AMP + 12) + '"/>');
        }
        out.push(ln("axis", PX(0), y0, PX(L), y0));
        for (k = 0; k <= n; k++) { x = L * k / n; ys.push(shape(fr[i], c, x)); top = Math.max(top, Math.abs(ys[k])); }
        for (k = 0; k <= n; k++) { pts.push(f(PX(L * k / n)) + "," + f(y0 - AMP * ys[k] / top)); }
        out.push('<polyline class="' + (i === 0 ? "path" : "line") + '" points="' + pts.join(" ") + '"/>');
        out.push('<circle class="dot" cx="' + f(PX(0)) + '" cy="' + f(y0) + '" r="2.5"/>');
        out.push('<circle class="dot" cx="' + f(PX(L)) + '" cy="' + f(y0) + '" r="2.5"/>');
        out.push(tx("num", X1 + 14, y0 + 4, it("f") + sub(String(i + 1)) + " = " + tr.num(fr[i], 2) + " Hz", "start"));
      });
      out.push(tx("num", PX(A / 2), 20, it("μ") + sub("1") + " = " + tr.num(d[0], 1) + " g/m"));
      out.push(tx("num", PX(A + (L - A) / 2), 20, it("μ") + sub("2") + " = " + tr.num(d[1], 1) + " g/m"));
      return out.join("");
    },
  };
})());
