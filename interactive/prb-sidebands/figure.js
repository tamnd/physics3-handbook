/* F6 Chapter 1, fig:prb-lab-spectrum. A window and two sidebands on the spectrum of four leptons. The sliders set the
   centre c and the width w of the window, the gap g between the window and each sideband, and the width s of each
   sideband. The model counts the events N in the window and n_sb in the two sidebands, scales the sidebands to the
   window, b = n_sb w / (2 s) with u(b) = sqrt(n_sb) w / (2 s), and adds the Poisson tail P(N or more | b) as Tail in
   examples/F6/counts/counts.go. The masses are those of the 123 events from 60 to 190 GeV of data/F6/cms-higgs4l,
   rebuilt from the four energies and momenta as Mass in examples/F6/fourlep, to 0.001 GeV; no mass lies within
   0.0025 GeV of a multiple of 0.5 GeV, so the rounding moves no event across an edge. */
phbFigure("prb-sidebands", (function () {
  var W = 400, H = 300, XL = 44, XR = 388, YT = 44, YB = 190, X0 = 64, X1 = 187, Y1 = 18;
  var MASS = [79.385, 84.643, 84.666, 85.805, 86.288, 86.291, 86.351, 86.656, 87.149, 87.301, 87.461, 88.678, 89.017,
    89.261, 89.322, 89.392, 89.396, 89.666, 89.811, 90.007, 90.022, 90.024, 90.114, 90.238, 90.679, 90.756, 90.759,
    91.307, 91.452, 91.690, 91.697, 91.812, 92.165, 92.279, 92.306, 92.361, 92.597, 92.995, 93.237, 95.009, 95.196,
    95.426, 95.882, 96.215, 96.312, 96.338, 96.610, 97.492, 100.179, 100.867, 100.923, 109.725, 109.823, 113.797,
    118.801, 119.290, 120.530, 121.563, 121.805, 122.003, 124.634, 125.163, 125.343, 125.374, 125.528, 126.292,
    126.477, 128.583, 129.913, 136.477, 138.193, 140.127, 141.926, 144.289, 144.325, 144.447, 144.838, 145.663,
    147.016, 147.768, 148.950, 153.917, 154.949, 156.114, 157.516, 157.870, 160.541, 160.655, 161.960, 163.112,
    164.029, 165.086, 169.947, 172.234, 172.658, 172.723, 175.023, 177.277, 177.545, 180.431, 180.834, 180.995,
    182.313, 182.484, 182.857, 183.367, 184.108, 185.042, 185.693, 185.881, 186.730, 186.915, 187.283, 187.406,
    187.414, 187.577, 188.222, 188.506, 188.527, 188.724, 188.934, 189.588, 189.823];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  // x as m × 10^e with two decimals of m, through t.num for the decimal mark of the page
  function sci(t, x) {
    if (x === 0) return t.num(0, 0);
    var e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
    if (Number(m.toFixed(2)) >= 10) { e += 1; m /= 10; }
    return e >= -1 && e <= 0 ? t.num(x, 3) : t.num(m, 2) + " × 10" + sup(t.num(e, 0));
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function count(lo, hi) {
    var n = 0, i;
    for (i = 0; i < MASS.length; i++) if (MASS[i] >= lo && MASS[i] < hi) n++;
    return n;
  }
  function lfact(j) { var s = 0, i; for (i = 2; i <= j; i++) s += Math.log(i); return s; }
  function pois(j, b) { return Math.exp(j * Math.log(b) - b - lfact(j)); }
  // P(k or more | b), adding the terms from k upward, as Tail in counts.go
  function tail(k, b) {
    if (k <= 0) return 1;
    if (b <= 0) return 0;
    var s = 0, term = pois(k, b), j;
    for (j = k; term > 1e-17 * s || j < Math.floor(b) + 1; j++) { s += term; term *= b / (j + 1); }
    return s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = clamp(v.c, 110, 140), w = clamp(v.w, 3, 15), g = clamp(v.g, 0, 10), s = clamp(v.s, 3, 25);
      var lo = c - w / 2, hi = c + w / 2, a0 = lo - g - s, a1 = lo - g, b0 = hi + g, b1 = hi + g + s;
      var n = count(lo, hi), nsb = count(a0, a1) + count(b0, b1), b = nsb * w / (2 * s), p = tail(n, b);
      var say = a0 < 100 ? "peak" : (nsb < 5 ? "thin" : (p > 0.05 ? "common" : (p > 0.001 ? "rare" : "very")));
      return { lo: lo, hi: hi, a0: a0, a1: a1, b0: b0, b1: b1, n: n, nsb: nsb, b: b,
        ub: Math.sqrt(nsb) * w / (2 * s), p: p, one: p > 0 ? 1 / p : 0, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, x, k, y;
      function X(x) { return XL + (x - X0) / (X1 - X0) * (XR - XL); }
      function Y(n) { return YB - n / Y1 * (YB - YT); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Phổ khối lượng của bốn lepton, với một cửa sổ và hai dải biên" :
        "The spectrum of four leptons, with a window and two sidebands", "start"));
      out.push(rect("fill-soft", X(m.lo), YT, X(m.hi) - X(m.lo), YB - YT));
      for (i = 0; i < 41; i++) {
        x = X0 + 3 * i;
        k = count(x, x + 3);
        if (k > 0) {
          y = Y(k);
          out.push(rect(x + 1.5 >= m.lo && x + 1.5 < m.hi ? "soft" : "ground", X(x), y, X(x + 3) - X(x),
            YB - y));
        }
      }
      out.push(rect("ref", X(m.a0), YT, X(m.a1) - X(m.a0), YB - YT),
        rect("ref", X(m.b0), YT, X(m.b1) - X(m.b0), YB - YT));
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT));
      for (x = 70; x <= 170; x += 20) {
        out.push(ln("tick", X(x), YB, X(x), YB + 4), tx("num", X(x), YB + 15, t.num(x, 0)));
      }
      for (k = 0; k <= 15; k += 5) {
        out.push(ln("tick", XL - 4, Y(k), XL, Y(k)), tx("num", XL - 6, Y(k) + 4, t.num(k, 0), "end"));
      }
      out.push(tx("lab", XR, YB + 30, it("m") + sub("4ℓ") + " (GeV)", "end"));
      out.push(tx("lab", 8, YT - 10, vi ? "sự kiện mỗi 3 GeV" : "events per 3 GeV", "start"));
      out.push(tx("num", 8, 240, (vi ? "cửa sổ (tô màu) từ " : "shaded window from ") + t.num(m.lo, 1) +
        (vi ? " đến " : " to ") + t.num(m.hi, 1) + " GeV:  " + it("N") + " = " + t.num(m.n, 0), "start"));
      out.push(tx("num", 8, 257, (vi ? "dải biên (nét đứt): " : "dashed sidebands: ") + it("n") + sub("sb") + " = " +
        t.num(m.nsb, 0) + ",  " + it("b") + " = " + t.num(m.b, 2) + " ± " + t.num(m.ub, 2), "start"));
      var once = m.one < 1e5 ? t.num(m.one, 0) : sci(t, m.one);
      out.push(tx("num", 8, 274, it("P") + "(" + (vi ? "từ " + it("N") + " trở lên" : it("N") + " or more") + " | " +
        it("b") + ") = " + sci(t, m.p) +
        (m.p > 0 && m.p < 0.5 ? (vi ? ",  khoảng một lần trong " : ",  about one in ") + once : ""), "start"));
      return out.join("");
    },
  };
})());
