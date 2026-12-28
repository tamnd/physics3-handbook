/* E3, chapter 10, fig:dif-fresnel-number. The light behind a long slit from the near field to the far field
   (eq:dif-huygens-fresnel, eq:dif-fresnel-number), computed, not simulated. A slit a = 1.0 mm wide (b = 0.50 mm) in red
   light of 650 nm, lit straight on. The reader moves the screen on a log scale: the input g is log10 of the distance
   L in metres, from -3 (1 mm) to 1 (10 m), since the sliders are linear. With w = (x' - X) sqrt(2 / (lambda L)) the
   irradiance relative to the open beam is
     I / I_A = (1/2) {[C(w2) - C(w1)]^2 + [S(w2) - S(w1)]^2},
   w1 = (-b - X) sqrt(2 / (lambda L)), w2 = (b - X) sqrt(2 / (lambda L)), with the Fresnel integrals
   C(w), S(w) = integral from 0 to w of cos, sin (pi t^2 / 2) dt. They come from the power series for |w| <= 1.5 and from
   the continued fraction of the complementary error function above (Numerical Recipes, frenel), both good to about
   1e-15, at every w up to the 110 or so that the plot reaches at L = 1 mm.
   The readout gives L, the Fresnel number N_F = b^2 / (lambda L), the far width 2 lambda L / a of the central band
   (eq:dif-band-width) and I / I_A in the middle. The model also finds, for N_F <= 0.2, the first minimum of the pattern
   beside the middle (xm, in mm), by steps of 1/200 of lambda L / a refined by a golden-section search. The sentence
   says near for N_F >= 3, far for N_F <= 0.1 and mid between.
   The plot: I / I_A against X in mm over +-max(1.5 mm, 2.5 lambda L / a), with a grey band for the slit and a dashed
   line at the open beam when it lies on the scale. The vertical scale follows the peak. Each pixel column takes 12
   samples. A column that turns inside gives its least and greatest, so ripples finer than a pixel (near the edges at small L, where the fringe
   scale sqrt(lambda L / 2) is 18 um) show as a band, not as a false wave. At the start, L = 1.0 m, N_F = 0.385: one
   hump about as wide as the slit, panel (b) of the still figure e3-10-fresnel-number. */
phbFigure("dif-near-far", (function () {
  var W = 400, H = 250, LAM = 650e-9, B = 0.5e-3, A = 1.0e-3;
  var PX = [44, 384], PT = 40, PB = 196, SUB = 12;
  var SCALES = [0.2, 0.4, 0.6, 1, 1.5, 2];
  var WORDS = {
    en: { irr: "irradiance", slit: "slit", open: "open beam", x: "on the screen" },
    vi: { irr: "độ rọi năng lượng", slit: "khe", open: "chùm sáng không bị chắn", x: "trên màn" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) { return { g: clamp(v.g, -3, 1) }; }

  // the Fresnel integrals [C(x), S(x)], with the argument pi t^2 / 2 (Numerical Recipes, frenel)
  function fresnel(x) {
    var ax = Math.abs(x), EPS = 1e-16, c, s, k;
    if (ax < 1e-150) { c = ax; s = 0; }
    else if (ax <= 1.5) {
      var sum = 0, sums = 0, sumc = ax, sign = 1, fact = Math.PI / 2 * ax * ax, odd = true, term = ax, n = 3;
      for (k = 1; k <= 100; k++) {
        term *= fact / k;
        sum += sign * term / n;
        var test = Math.abs(sum) * EPS;
        if (odd) { sign = -sign; sums = sum; sum = sumc; } else { sumc = sum; sum = sums; }
        if (term < test) break;
        odd = !odd;
        n += 2;
      }
      c = sumc; s = sums;
    } else {
      // the continued fraction, by the modified Lentz method, in complex numbers [re, im]
      var pix2 = Math.PI * ax * ax, br = 1, bi = -pix2, ccr = 1e300, cci = 0, m = br * br + bi * bi;
      var dr = br / m, di = -bi / m, hr = dr, hi = di, nn = -1;
      for (k = 2; k <= 100; k++) {
        nn += 2;
        var a = -nn * (nn + 1);
        br += 4;
        var tr = a * dr + br, ti = a * di + bi;          // d = 1 / (a d + b)
        m = tr * tr + ti * ti; dr = tr / m; di = -ti / m;
        m = ccr * ccr + cci * cci;                         // cc = b + a / cc
        ccr = br + a * ccr / m; cci = bi - a * cci / m;
        var er = ccr * dr - cci * di, ei = ccr * di + cci * dr;   // del = cc d
        var h2r = hr * er - hi * ei; hi = hr * ei + hi * er; hr = h2r;
        if (Math.abs(er - 1) + Math.abs(ei) < EPS) break;
      }
      var gr = ax * hr + ax * hi, gi = ax * hi - ax * hr;            // h = (ax - i ax) h
      var co = Math.cos(0.5 * pix2), si = Math.sin(0.5 * pix2);
      var ur = 1 - (co * gr - si * gi), ui = -(co * gi + si * gr);   // 1 - e^{i pix2/2} h
      c = 0.5 * ur - 0.5 * ui; s = 0.5 * ui + 0.5 * ur;              // (1 + i)/2 times it
    }
    return x < 0 ? [-c, -s] : [c, s];
  }
  // I / I_A at X (m) on a screen at L (m)
  function irr(X, L) {
    var q = Math.sqrt(2 / (LAM * L)), p = fresnel((B - X) * q), o = fresnel((-B - X) * q);
    var dc = p[0] - o[0], ds = p[1] - o[1];
    return 0.5 * (dc * dc + ds * ds);
  }
  // the first minimum beside the middle, for X > 0 (m)
  function firstMin(L) {
    var h = LAM * L / A / 200, x = 0, y = irr(0, L), k;
    for (k = 0; k < 4000; k++) {
      var yn = irr(x + h, L);
      if (yn > y) break;
      x += h; y = yn;
    }
    var lo = Math.max(0, x - h), hi = x + h, gr = (Math.sqrt(5) - 1) / 2;
    var c = hi - gr * (hi - lo), d = lo + gr * (hi - lo), fc = irr(c, L), fd = irr(d, L);
    for (k = 0; k < 80; k++) {
      if (fc < fd) { hi = d; d = c; fd = fc; c = hi - gr * (hi - lo); fc = irr(c, L); }
      else { lo = c; c = d; fc = fd; d = lo + gr * (hi - lo); fd = irr(d, L); }
    }
    var xm = (lo + hi) / 2;
    return [xm, irr(xm, L)];
  }

  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], L = m.L, XR = m.XR, k, j, cols = [], top = 0;
    function X(q) { return x0 + (x1 - x0) * (q + XR) / (2 * XR); }
    // the samples: the least and the greatest of SUB samples in each pixel column
    var nc = Math.round(x1 - x0);
    for (j = 0; j < nc; j++) {
      var lo = Infinity, hi = -Infinity, ys = [];
      for (k = 0; k < SUB; k++) {
        var y = irr((-XR + 2 * XR * (j + (k + 0.5) / SUB) / nc) * 1e-3, L);
        ys.push(y);
        if (y < lo) lo = y;
        if (y > hi) hi = y;
      }
      // a column that rises or falls the whole way gives one point; one that turns inside gives its least and greatest
      var mono = (ys[0] === lo && ys[SUB - 1] === hi) || (ys[0] === hi && ys[SUB - 1] === lo);
      cols.push([lo, hi, mono, (ys[SUB / 2 - 1] + ys[SUB / 2]) / 2]);
      if (hi > top) top = hi;
    }
    var YM = SCALES[SCALES.length - 1];
    for (k = 0; k < SCALES.length; k++) if (SCALES[k] >= 1.08 * top) { YM = SCALES[k]; break; }
    function Y(q) { return PB - (PB - PT) * q / YM; }
    var dg = YM < 1 ? 1 : 2;
    out.push(tx("num", 10, 14, w.irr + " " + it("I") + "/" + sym("I", "A")));
    out.push(tx("num", x1 - 70, 14, it("L") + " = " + t.num(L < 0.1 ? L * 1000 : L, L < 0.1 ? 1 : 2) +
      (L < 0.1 ? " mm" : " m")));
    // the slit, as a grey band
    out.push('<rect class="fill-grid" x="' + f(X(-0.5)) + '" y="' + f(PT - 4) + '" width="' + f(X(0.5) - X(-0.5)) +
      '" height="' + f(PB - PT + 4) + '"/>');
    out.push(tx("num", X(0), PT - 8, w.slit, "middle"));
    for (k = 0; k <= 2; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(YM * k / 2), x1, Y(YM * k / 2)));
      out.push(tx("num", x0 - 4, Y(YM * k / 2) + 3.5, t.num(YM * k / 2, k === 0 ? 0 : dg), "end"));
    }
    if (YM >= 1) {
      out.push(ln("ref", x0, Y(1), x1, Y(1)));
      if (YM > 1) out.push(tx("num", x1 - 2, Y(1) - 4, w.open, "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    // ticks: a step of 0.5, 1, 2 or 5 mm, labels on every other tick
    var st = XR <= 2 ? 0.5 : XR <= 4 ? 1 : XR <= 8 ? 2 : 5, nd = st < 1 ? 1 : 0;
    for (k = -Math.floor(XR / st); k <= Math.floor(XR / st); k++) {
      out.push(ln("tick", X(k * st), PB, X(k * st), PB - (k % 2 ? 2.5 : 4)));
      if (k % 2 === 0) out.push(tx("num", X(k * st), PB + 13, t.num(k * st, k === 0 ? 0 : nd).replace("-", "\u2212"), "middle"));
    }
    // text with a tspan is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("num", (x0 + x1) / 2 - (t.lang === "vi" ? 32 : 38), PB + 30, it("X") + " " + w.x + " (mm)"));
    var pts = [], prev = null;
    for (j = 0; j < nc; j++) {
      var xp = x0 + j + 0.5, a = Y(cols[j][0]), b = Y(cols[j][1]);
      if (cols[j][2] || b > a - 0.3) pts.push(f(xp) + "," + f(Y(cols[j][3])));
      else if (prev !== null && Math.abs(prev - a) < Math.abs(prev - b)) pts.push(f(xp) + "," + f(a), f(xp) + "," + f(b));
      else pts.push(f(xp) + "," + f(b), f(xp) + "," + f(a));
      prev = Number(pts[pts.length - 1].split(",")[1]);
    }
    out.push('<polyline class="path" style="stroke-width:1.6" points="' + pts.join(" ") + '"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), L = Math.pow(10, v.g), NF = B * B / (LAM * L), Wf = 2 * LAM * L / A;
      var mn = NF <= 0.2 ? firstMin(L) : null;
      var say = NF >= 3 ? "near" : NF <= 0.1 ? "far" : "mid";
      return { g: v.g, L: L, NF: NF, Wf: Wf * 1e3, I0: irr(0, L), Ib: irr(B, L), xm: mn ? mn[0] * 1e3 : null,
        Im: mn ? mn[1] : null, XR: Math.max(1.5, 2.5 * LAM * L / A * 1e3), say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + plot(v, m, t, w);
    },
  };
})());
