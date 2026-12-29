/* F6 Chapter 6, fig:mce-blocks. The error of a mean from blocks. The sliders set the correlation phi of an AR(1)
   chain, x_t = phi x_(t-1) + sqrt(1 - phi^2) z_t, and the length b = 2^k of the blocks. The chain has 4096 steps,
   and its numbers z_t come from a fixed seed (20260601: mulberry32 and the Box-Muller method), so the same sliders
   give the same chain each time. (a) The first 256 steps, with the mean of each block of b steps drawn as a
   level line across its block. (b) The error of the mean from blocks of 1, 2, 4, ..., 512 steps, in units of the
   true error sqrt(2 tau/4096) with tau = (1 + phi)/(2 (1 - phi)): the dots from the chain, the line the exact
   value sqrt(F(b)/(2 tau)), with F(b) = 2 tau - 2 phi (1 - phi^b)/(b (1 - phi)^2). The readout gives b, the
   error from the blocks, the true error and the number of blocks. */
phbFigure("mce-blocks", (function () {
  var W = 400, H = 250, N = 4096, SHOW = 256, KMAX = 9;
  var AX0 = 30, AX1 = 186, AY = 128, AS = 92 / 3.5;        // panel (a): the trace, -3.5..3.5
  var BX0 = 236, BX1 = 386, BY0 = 220, BY1 = 36, BTOP = 1.5; // panel (b): k = 0..9, ratio 0..1.5
  var Z = [];
  (function () {                                          // the fixed numbers of the chain
    var a = 20260601 >>> 0;
    function rnd() {                                      // mulberry32
      a = (a + 0x6D2B79F5) >>> 0;
      var q = a;
      q = Math.imul(q ^ (q >>> 15), q | 1);
      q ^= q + Math.imul(q ^ (q >>> 7), q | 61);
      return ((q ^ (q >>> 14)) >>> 0) / 4294967296;
    }
    for (var i = 0; i < N; i += 2) {
      var u1 = 1 - rnd(), u2 = rnd(), rr = Math.sqrt(-2 * Math.log(u1));
      Z.push(rr * Math.cos(2 * Math.PI * u2), rr * Math.sin(2 * Math.PI * u2));
    }
  })();
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function blockErr(x, b) {                               // the error of the mean from blocks of b steps
    var nb = Math.floor(x.length / b), means = [], m = 0, q = 0, i, j;
    for (j = 0; j < nb; j++) {
      var s = 0;
      for (i = j * b; i < (j + 1) * b; i++) s += x[i];
      means.push(s / b);
      m += s / b;
    }
    m /= nb;
    for (j = 0; j < nb; j++) q += (means[j] - m) * (means[j] - m);
    return Math.sqrt(q / (nb - 1) / nb);
  }
  function exact(phi, b) {                                // F(b), b times the variance of a block mean
    var tau = (1 + phi) / (2 * (1 - phi));
    return 2 * tau - 2 * phi * (1 - Math.pow(phi, b)) / (b * (1 - phi) * (1 - phi));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var phi = clamp(v.phi, 0, 0.99), k = Math.round(clamp(v.k, 0, KMAX)), b = Math.pow(2, k);
      var c = Math.sqrt(1 - phi * phi), x = [], y = Z[0], i;
      for (i = 0; i < N; i++) {
        if (i > 0) y = phi * y + c * Z[i];
        x.push(y);
      }
      var tau = (1 + phi) / (2 * (1 - phi)), truth = Math.sqrt(2 * tau / N), errs = [];
      for (i = 0; i <= KMAX; i++) errs.push(blockErr(x, Math.pow(2, i)));
      var nb = N / b, frac = exact(phi, b) / (2 * tau);
      return {
        phi: phi, k: k, b: b, x: x, errs: errs, tau: tau, err: errs[k], truth: truth, blocks: nb,
        say: nb < 32 ? "few" : frac < 0.9 ? "short" : "plateau",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, j, y0 = AY + 3.5 * AS, y1 = AY - 3.5 * AS;
      function ax(s) { return AX0 + (AX1 - AX0) * s / SHOW; }
      function ay(x) { return AY - AS * clamp(x, -3.5, 3.5); }
      function bx(k) { return BX0 + (BX1 - BX0) * k / KMAX; }
      function by(r) { return BY0 - (BY0 - BY1) * r / BTOP; }
      out.push(tx("lab", 8, 14, "(a) " + (vi ? "chuỗi và trung bình của các khối" : "the chain and its block means"),
        "start"));
      out.push(tx("lab", BX0 - 22, 14, "(b) " + (vi ? "sai số từ các khối" : "the error from blocks"), "start"));
      // (a) the trace and the block means
      out.push(ln("axis", AX0, y0, AX1, y0), ln("axis", AX0, y0, AX0, y1), ln("grid", AX0, AY, AX1, AY));
      [-3, 0, 3].forEach(function (k) {
        out.push(ln("tick", AX0 - 4, ay(k), AX0, ay(k)), tx("num", AX0 - 6, ay(k) + 3, t.num(k, 0), "end"));
      });
      [0, 128, 256].forEach(function (s) {
        out.push(ln("tick", ax(s), y0, ax(s), y0 + 4), tx("num", ax(s), y0 + 14, t.num(s, 0)));
      });
      out.push(tx("num", (AX0 + 3 * AX1) / 4, y0 + 14, vi ? "bước" : "step"), tx("lab", AX0 + 6, y1 + 4, it("x"), "start"));
      var p = [];
      for (i = 0; i < SHOW; i++) p.push((i ? "L" : "M") + f(ax(i + 0.5)) + "," + f(ay(m.x[i])));
      out.push('<path class="line" style="stroke-width:0.6" d="' + p.join("") + '"/>');
      for (j = 0; j * m.b < SHOW; j++) {
        var s = 0;
        for (i = j * m.b; i < (j + 1) * m.b; i++) s += m.x[i];
        out.push(ln("path", ax(j * m.b), ay(s / m.b), ax(Math.min(SHOW, (j + 1) * m.b)), ay(s / m.b)));
      }
      // (b) the error against the length of the blocks
      out.push(ln("axis", BX0, BY0, BX1, BY0), ln("axis", BX0, BY0, BX0, BY1));
      out.push('<line class="ref" style="stroke-dasharray:3 2" x1="' + f(BX0) + '" y1="' + f(by(1)) + '" x2="' + f(BX1) +
        '" y2="' + f(by(1)) + '"/>');
      [0, 0.5, 1, 1.5].forEach(function (r) {
        out.push(ln("tick", BX0 - 4, by(r), BX0, by(r)), tx("num", BX0 - 6, by(r) + 3, t.num(r, 1), "end"));
      });
      [0, 3, 6, 9].forEach(function (k) {
        out.push(ln("tick", bx(k), BY0, bx(k), BY0 + 4), tx("num", bx(k), BY0 + 14, t.num(Math.pow(2, k), 0)));
      });
      out.push(tx("num", (BX0 + BX1) / 2, BY0 + 26, (vi ? "độ dài khối " : "block length ") + it("b")));
      out.push(tx("lab", BX0 + 6, BY1 - 6, vi ? "sai số / sai số thật" : "error / true error", "start"));
      p = [];
      for (i = 0; i <= 90; i++) {
        var kk = KMAX * i / 90;
        p.push((i ? "L" : "M") + f(bx(kk)) + "," + f(by(Math.sqrt(exact(m.phi, Math.pow(2, kk)) / (2 * m.tau)))));
      }
      out.push('<path class="line" d="' + p.join("") + '"/>');
      for (i = 0; i <= KMAX; i++) {                       // dots above the axes are left out
        var r = m.errs[i] / m.truth;
        if (r > BTOP) continue;
        out.push('<circle class="' + (i === m.k ? "dot-a" : "dot") + '" cx="' + f(bx(i)) + '" cy="' + f(by(r)) + '" r="' +
          (i === m.k ? 3 : 2) + '"/>');
      }
      return out.join("");
    },
  };
})());
