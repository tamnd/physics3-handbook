/* F2, chapter 9, fig:lsq-cloud. Simulated refits of the pendulum, not measured ones. Each refit draws six values of
   T^2 from normal distributions about the true line T^2 = (4 pi^2/g)(L + c), with g = 9.81 m/s^2 and c = 0.080 m, and
   the standard deviations u(T^2) of the lab, and fits them with the weights 1/u^2(T^2) (eq:lsq-b-w). The numbers come
   from the generator of Python, MT19937 seeded with 9011 as random.Random(9011), with its gauss(), written out here,
   so the first 2000 refits are those of figs/F2/_f2_09.py (CL_A, CL_B, CL_AC), in the same order. The slider takes the
   first 100 to 5000 refits of that one stream. The switch reads the intercept at L = 0 (A) or at the weighted centroid
   0.737 m. Each dot is one fit, the slope B across and the intercept up; the ellipse is the 1-u ellipse of the formulas
   eq:lsq-u-b, eq:lsq-u-a and eq:lsq-u-ab about the true values, and with the centring u(A', B) = 0 and u(A') =
   1/sqrt(W). The readout gives the correlation coefficient r of the cloud and the spreads (sample standard
   deviations) of B and of the intercept. At the start, 2000 refits without the centring, the figure is panel (a) of
   the still picture figs/F2/f2-09-cloud.py: r = -0.879; with the centring, panel (b): r = -0.014. */
phbFigure("lsq-cloud", (function () {
  var W = 400, H = 300, XL = 64, XR = 386, YT = 40, YB = 232, NMAX = 5000;
  var PL = [0.3, 0.54, 0.78, 1.02, 1.26, 1.5];
  var PT2 = [1.5301690000000003, 2.5063639225000003, 3.4659268900000004, 4.428288922500001, 5.3967936100000005,
    6.35695369];
  var PU = [0.005117621563105046, 0.00738385604869262, 0.006404270786985188, 0.007665424492147484,
    0.010306321357087509, 0.008976603292359461];
  var G = 9.81, C = 0.08, K = 4 * (Math.PI * Math.PI) / G, HB = 0.03, HI = 0.026;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the weighted fit of six values y with the weights 1/PU^2, as the class Line of figs/F2/_f2_09.py
  var WT = PU.map(function (u) { return 1 / (u * u); });
  function fit(y) {
    var sw = 0, swx = 0, swy = 0, sxx = 0, sxy = 0, i;
    for (i = 0; i < 6; i++) sw += WT[i];
    for (i = 0; i < 6; i++) swx += WT[i] * PL[i];
    for (i = 0; i < 6; i++) swy += WT[i] * y[i];
    var xm = swx / sw, ym = swy / sw;
    for (i = 0; i < 6; i++) sxx += WT[i] * ((PL[i] - xm) * (PL[i] - xm));
    for (i = 0; i < 6; i++) sxy += WT[i] * (PL[i] - xm) * (y[i] - ym);
    var b = sxy / sxx;
    return { A: ym - b * xm, B: b, xm: xm, W: sw, sxx: sxx };
  }
  var P = fit(PT2), UB = Math.sqrt(1 / P.sxx), UA = Math.sqrt(1 / P.W + P.xm * P.xm / P.sxx), CAB = -P.xm / P.sxx;
  var TRUE = PL.map(function (l) { return K * (l + C); }), AT = K * C, BT = K;
  // MT19937 seeded as Python's random.Random(9011) (init_by_array with the key [9011]), random() with 53 bits, gauss()
  var MT = new Uint32Array(624), MI = 625, NEXT = null;
  function seed(key) {
    var i, j, k, s;
    MT[0] = 19650218;
    for (i = 1; i < 624; i++) { s = MT[i - 1] ^ (MT[i - 1] >>> 30); MT[i] = (Math.imul(1812433253, s) + i) >>> 0; }
    i = 1; j = 0;
    for (k = Math.max(624, key.length); k > 0; k--) {
      s = MT[i - 1] ^ (MT[i - 1] >>> 30);
      MT[i] = (((MT[i] ^ Math.imul(s, 1664525)) >>> 0) + key[j] + j) >>> 0;
      i++; j++;
      if (i >= 624) { MT[0] = MT[623]; i = 1; }
      if (j >= key.length) j = 0;
    }
    for (k = 623; k > 0; k--) {
      s = MT[i - 1] ^ (MT[i - 1] >>> 30);
      MT[i] = (((MT[i] ^ Math.imul(s, 1566083941)) >>> 0) - i) >>> 0;
      i++;
      if (i >= 624) { MT[0] = MT[623]; i = 1; }
    }
    MT[0] = 0x80000000;
    MI = 624;
  }
  function int32() {
    var y, k;
    if (MI >= 624) {
      for (k = 0; k < 624; k++) {
        y = (MT[k] & 0x80000000) | (MT[(k + 1) % 624] & 0x7fffffff);
        MT[k] = MT[(k + 397) % 624] ^ (y >>> 1) ^ (y & 1 ? 0x9908b0df : 0);
      }
      MI = 0;
    }
    y = MT[MI++];
    y ^= y >>> 11;
    y ^= (y << 7) & 0x9d2c5680;
    y ^= (y << 15) & 0xefc60000;
    y ^= y >>> 18;
    return y >>> 0;
  }
  function random() { var a = int32() >>> 5, b = int32() >>> 6; return (a * 67108864 + b) / 9007199254740992; }
  function gauss() {
    var z = NEXT;
    NEXT = null;
    if (z === null) {
      var x2pi = random() * 2 * Math.PI, g2rad = Math.sqrt(-2 * Math.log(1 - random()));
      z = Math.cos(x2pi) * g2rad;
      NEXT = Math.sin(x2pi) * g2rad;
    }
    return z;
  }
  // the refits, made once, in order, when the slider first reaches them
  var FA = new Float64Array(NMAX), FB = new Float64Array(NMAX), FC = new Float64Array(NMAX), DONE = 0;
  function extend(n) {
    if (DONE === 0) seed([9011]);
    for (; DONE < n; DONE++) {
      var y = [], i;
      for (i = 0; i < 6; i++) y.push(TRUE[i] + (0 + gauss() * PU[i]));
      var q = fit(y);
      FA[DONE] = q.A; FB[DONE] = q.B; FC[DONE] = q.A + q.B * P.xm;
    }
  }
  function mean(a, n) { var s = 0; for (var i = 0; i < n; i++) s += a[i]; return s / n; }
  function sd(a, n) {
    var m = mean(a, n), s = 0;
    for (var i = 0; i < n; i++) s += (a[i] - m) * (a[i] - m);
    return Math.sqrt(s / (n - 1));
  }
  function pearson(a, b, n) {
    var ma = mean(a, n), mb = mean(b, n), sab = 0, saa = 0, sbb = 0, i;
    for (i = 0; i < n; i++) sab += (a[i] - ma) * (b[i] - mb);
    for (i = 0; i < n; i++) saa += (a[i] - ma) * (a[i] - ma);
    for (i = 0; i < n; i++) sbb += (b[i] - mb) * (b[i] - mb);
    return sab / Math.sqrt(saa * sbb);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.max(2, Math.min(NMAX, Math.round(100 * v.n100))), cen = v.c >= 0.5, I = cen ? FC : FA;
      extend(n);
      return { n: n, r: pearson(I, FB, n), sB: sd(FB, n), sI: sd(I, n), mB: mean(FB, n), mI: mean(I, n),
        rP: cen ? 0 : CAB / (UA * UB), uB: UB, uI: cen ? Math.sqrt(1 / P.W) : UA, say: cen ? "upright" : "tilted" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], cen = v.c >= 0.5, I = cen ? FC : FA, n = m.n, i, k, dots = [];
      var it0 = cen ? AT + BT * P.xm : AT, ilo = it0 - HI, ihi = it0 + HI, blo = BT - HB, bhi = BT + HB;
      function X(b) { return XL + (b - blo) / (bhi - blo) * (XR - XL); }
      function Y(a) { return YB - (a - ilo) / (ihi - ilo) * (YB - YT); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? t.num(n, 0) + " lần khớp lại mô phỏng của con lắc" : t.num(n, 0) +
        " simulated refits of the pendulum", "start"));
      // the axes, with ticks every 0.01
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YT, XL, YB));
      for (k = Math.ceil(blo / 0.01 - 1e-9); k * 0.01 <= bhi + 1e-9; k++) {
        out.push(ln("tick", X(0.01 * k), YB, X(0.01 * k), YB + 4), tx("num", X(0.01 * k), YB + 15, t.num(0.01 * k, 2)));
      }
      for (k = Math.ceil(ilo / 0.01 - 1e-9); k * 0.01 <= ihi + 1e-9; k++) {
        out.push(ln("tick", XL - 4, Y(0.01 * k), XL, Y(0.01 * k)), tx("num", XL - 6, Y(0.01 * k) + 3.5, t.num(0.01 * k, 2),
          "end"));
      }
      out.push(tx("num", XR - (vi ? 100 : 80), YB + 28, (vi ? "hệ số góc " : "slope ") + it("B") + " (s²/m)", "start"));
      out.push(tx("num", XL - 6, YT - 8, cen ? (vi ? "tung độ gốc tại " : "intercept at ") + it("x̄") + sub("w") + " (s²)"
        : (vi ? "tung độ gốc " : "intercept ") + it("A") + " (s²)", "start"));
      // the fits, one dot each, inside the frame
      for (i = 0; i < n; i++) {
        if (FB[i] > blo && FB[i] < bhi && I[i] > ilo && I[i] < ihi) {
          dots.push('<circle class="dot" cx="' + f(X(FB[i])) + '" cy="' + f(Y(I[i])) + '" r="1.1"/>');
        }
      }
      out.push(dots.join(""));
      // the 1-u ellipse of the formulas about the true values, and the true values
      var rho = m.rP, e = [];
      for (k = 0; k <= 72; k++) {
        var th = 2 * Math.PI * k / 72;
        e.push(f(X(BT + m.uB * Math.cos(th))) + "," + f(Y(it0 + m.uI * (rho * Math.cos(th) +
          Math.sqrt(1 - rho * rho) * Math.sin(th)))));
      }
      out.push('<polyline class="path" points="' + e.join(" ") + '"/>');
      // the true values: an accent plus with a paper halo, on top of the dots and the ellipse
      var px = X(BT), py = Y(it0);
      function rc(c, x, y, w, h) {
        return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) +
          '"/>';
      }
      out.push(rc("bg", px - 9.5, py - 2.7, 19, 5.4), rc("bg", px - 2.7, py - 9.5, 5.4, 19),
        rc("fill-a", px - 8, py - 1.2, 16, 2.4), rc("fill-a", px - 1.2, py - 8, 2.4, 16));
      // the results in words
      out.push(tx("lab a", 8, 276, it("r") + " = " + t.num(m.r, 3) + (vi ? " (công thức: " : " (formula: ") +
        t.num(m.rP, 2) + "), " + (vi ? "độ tản " : "spread ") + it("B") + " " + t.num(m.sB, 4) + ", " +
        (vi ? "tung độ gốc " : "intercept ") + t.num(m.sI, 4), "start"));
      out.push(tx("num", 8, 292, (vi ? "elip 1 " + it("u") + " (công thức): " : "1-" + it("u") + " ellipse (formulas): ") +
        it("u") + "(" + it("B") + ") = " + t.num(m.uB, 4) + (vi ? ", tung độ gốc " : ", intercept ") + t.num(m.uI, 4) +
        "; +: " + (vi ? "giá trị thật" : "true values"), "start"));
      return out.join("");
    },
  };
})());
