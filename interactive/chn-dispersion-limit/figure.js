/* M2, chapter 5, fig:chn-long-wave. The cord of ex:chn-ten-nuts, F_T = 20 N, mu = 0.10 kg/m and L = 1.10 m between
   the posts, made into a chain of N beads with L, mu and F_T fixed: a = L/(N + 1), m = mu a, omega_0 = v/a with
   v = sqrt(F_T/mu) = 14.14 m/s. The chain has f_n = (omega_0/pi) sin(n pi/(2(N + 1))) (eq:chn-omega-n) and the
   highest frequency omega_0/pi; the smooth cord has f_n = n v/(2L) = 6.428 n Hz. (a) f_n for the modes 1 to 10 (to N
   when N < 10): the chain in the accent, the smooth cord grey. (b) omega_1/(pi v/L) = (2(N + 1)/pi) sin(pi/(2(N + 1)))
   against N on a logarithmic scale, the values of the program `chain` (limit.csv) by the same formula; the grey dots
   are N = 3, 10 and 50 of the text. At N = 10 the picture is the still picture, figs/M2/m2-05-long-wave.py. */
phbFigure("chn-dispersion-limit", (function () {
  var FT = 20, MU = 0.10, L = 1.10, V = Math.sqrt(FT / MU), F1S = V / (2 * L);
  var W = 340, H = 212, Y0 = 180, YH = 150;
  var AX = 34, AW = 130;                   // panel (a): n from 0 to 10.5, f from 0 to 70 Hz
  var BX = 218, BW = 112;                  // panel (b): log N from log 1.5 to log 300, the ratio from 0.97 to 1.003
  var LO = Math.log(1.5) / Math.LN10, L3 = Math.log(3) / Math.LN10, HI = Math.log(300) / Math.LN10;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function ratio(N) { return (2 * (N + 1) / Math.PI) * Math.sin(Math.PI / (2 * (N + 1))); }
  function fmax(N) { return V * (N + 1) / L / Math.PI; }
  function fn(n, N) { return fmax(N) * Math.sin(n * Math.PI / (2 * (N + 1))); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var N = v.N, m = { N: N, ratio: ratio(N), f1: fn(1, N), fmax: fmax(N), say: N < 10 ? "few" : "many" };
      if (N >= 10) { m.f10 = fn(10, N); m.s10 = 100 * (1 - m.f10 / (10 * F1S)); }
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], N = v.N, n, k, pts = [];
      function XA(n) { return AX + AW * n / 10.5; }
      function YA(fr) { return Y0 - YH * fr / 70; }
      function XB(N) { return BX + BW * (Math.log(N) / Math.LN10 - LO) / (HI - LO); }
      function YB(r) { return Y0 - YH * (r - 0.97) / 0.033; }
      // (a) the frequencies
      [20, 40, 60].forEach(function (fr) { out.push(ln("grid", XA(0), YA(fr), XA(10.5), YA(fr))); });
      [0, 20, 40, 60].forEach(function (fr) { out.push(tx("num", AX - 4, YA(fr) + 3.5, String(fr), "end")); });
      [0, 2, 4, 6, 8, 10].forEach(function (k) { out.push(tx("num", XA(k), Y0 + 13, String(k))); });
      out.push(ln("axis", XA(0), Y0, XA(10.5), Y0), ln("axis", XA(0), Y0, XA(0), YA(70)));
      out.push(tx("lab", AX + 4, 16, '<tspan class="it">f</tspan> (Hz)', "start"));
      out.push(tx("lab", XA(10.5), Y0 + 26, '<tspan class="it">n</tspan>', "end"));
      if (m.fmax <= 70) {
        out.push(ln("ref", XA(0), YA(m.fmax), XA(10.5), YA(m.fmax)));
        var lab = t.num(m.fmax, 1) + " Hz";
        out.push(m.fmax > 30 ? tx("num", XA(0.25), YA(m.fmax) - 4, lab, "start")
          : tx("num", XA(10.4), YA(m.fmax) - 4, lab, "end"));
      }
      out.push(ln("muted", XA(0), YA(0), XA(10.5), YA(F1S * 10.5)));
      out.push(tx("num", XA(7.6) - 4, YA(F1S * 7.6) - 4, '<tspan class="it">n</tspan><tspan class="it">v</tspan>/(2' +
        '<tspan class="it">L</tspan>)', "end"));
      for (n = 1; n <= 10; n++) out.push(circ("muted", XA(n), YA(F1S * n), 2.4));
      for (n = 1; n <= Math.min(N, 10); n++) out.push(circ("dot-a", XA(n), YA(fn(n, N)), 2.8));
      // (b) the ratio of mode 1 to the smooth cord
      [0.98, 0.99, 1].forEach(function (r) { out.push(ln("grid", XB(1.5), YB(r), XB(300), YB(r))); });
      [0.97, 0.98, 0.99].forEach(function (r) { out.push(tx("num", BX - 4, YB(r) + 3.5, t.num(r, 2), "end")); });
      out.push(tx("num", BX - 4, YB(1) + 3.5, "1", "end"));
      [3, 10, 30, 100].forEach(function (k) { out.push(tx("num", XB(k), Y0 + 13, String(k))); });
      out.push(ln("axis", XB(1.5), Y0, XB(300), Y0), ln("axis", XB(1.5), Y0, XB(1.5), YB(1.003)));
      out.push(ln("ref", XB(1.5), YB(1), XB(300), YB(1)));
      out.push(tx("lab", BX + 4, 16, '<tspan class="it">ω</tspan><tspan class="sub" dy="3">1</tspan>' +
        '<tspan dy="-3">/(π</tspan><tspan class="it">v</tspan>/<tspan class="it">L</tspan>)', "start"));
      out.push(tx("lab", W - 4, Y0 + 26, '<tspan class="it">N</tspan>', "end"));
      for (k = 0; k <= 100; k++) {
        var NN = Math.pow(10, L3 + (HI - L3) * k / 100);
        pts.push(f(XB(NN)) + "," + f(YB(ratio(NN))));
      }
      out.push('<polyline class="muted" points="' + pts.join(" ") + '"/>');
      [3, 10, 50].forEach(function (k) { if (k !== N) out.push(circ("muted", XB(k), YB(ratio(k)), 2.4)); });
      out.push(circ("dot-a", XB(N), YB(m.ratio), 3.4));
      return out.join("");
    },
  };
})());
