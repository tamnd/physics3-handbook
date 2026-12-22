/* F2, chapter 4, fig:dis-dice-sums. The central limit theorem in simulated sums, not measured ones. The reader picks
   the kind of input and the number n of inputs (1 to 30). For each kind, one seeded generator (mulberry32, seed
   20261222 + kind) makes 4000 rows of inputs, one column at a time for every row, so the values are the same on every
   page whatever the order of the steps; the sum of n inputs of a row is its running sum after n columns, computed
   once, when n first reaches it. In a browser the columns are also made one at a time while the page is idle. A step
   that finds its column ready costs about 1 ms; the first visit of a kind at n = 30 makes 120 000 inputs, about 4 ms
   of CPU time with warm code (node on server3). The kinds, and the centre c and the scale d that standardize a sum S as
   z = (S - c)/d, all exact, not taken from the simulated sums:
   1  a uniform error on (-1, 1): c = 0, d = sqrt(n/3);
   2  a fair die, 1 to 6: c = 3.5 n, d = sqrt(35 n/12);
   3  an exponential input of mean 1, which is skewed: c = n, d = sqrt(n);
   4  n uniform errors on (-1, 1) plus one uniform error on (-10, 10), ten times wider: c = 0, d = sqrt((n + 100)/3);
      the wide one holds 100/(n + 100) of the variance, 77 percent at n = 30, so the sum keeps a flat top;
   5  a Cauchy input, tan(pi (u - 1/2)), with no finite variance: the sum of n has the median 0 and the interquartile
      range 2n, and d = 2n/1.34898, the interquartile range over that of the standard normal distribution. The sum of
      n is distributed as n times one input, so the shape never changes: 0.622 of the sums lie within +-1 and 0.141
      beyond +-3, at every n.
   The histogram of the 4000 standardized sums is drawn as a density, in bins of 0.25 from -4 to 4; for the die, one
   bar for each value of the sum, of width 1/d, so that the steps of the sum do not make a comb. Over it is the
   standard normal density. The readout gives the fraction of the sums within +-1, against 0.683 for the normal
   distribution, and the fraction beyond +-3, against 0.0027. The still picture is figs/F2/f2-04-dice-sums.py, which
   draws the sums of n = 1, 2, 5 and 20 dice. */
phbFigure("central-limit", (function () {
  var W = 360, H = 262, M = 4000, NMAX = 30, ZM = 4, BIN = 0.25, NB = 32, IQR1 = 1.3489795003921634;
  var XL = 40, XR = 344, YB = 222, TB = 48;
  var STATE = [0, 0, 0, 0, 0, 0];
  function f(x) { return Number(x).toFixed(2); }
  function X(z) { return XL + (z + ZM + 0.2) / (2 * ZM + 0.4) * (XR - XL); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  // the running sums of each kind in one buffer, column after column: SUMS[kind][(n - 1) M + i] is the sum of the
  // first n inputs of row i. A column is made when n first reaches it: the uniform numbers first, in one tight loop
  // with the generator written out, then the input of the kind, added to the column before.
  var SUMS = [null, null, null, null, null, null], DONE = [0, 0, 0, 0, 0, 0];
  function extend(kind, n) {
    if (!SUMS[kind]) {
      SUMS[kind] = new Float64Array(M * NMAX);
      STATE[kind] = (20261222 + kind) >>> 0;
    }
    var S = SUMS[kind], s = STATE[kind], i, r, k, o, u;
    for (k = DONE[kind]; k < n; k += 1) {
      o = k * M;
      for (i = 0; i < M; i += 1) {
        s = (s + 0x6D2B79F5) >>> 0;
        r = Math.imul(s ^ (s >>> 15), 1 | s);
        r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
        S[o + i] = ((r ^ (r >>> 14)) >>> 0) / 4294967296;
      }
      if (kind === 1) for (i = 0; i < M; i += 1) S[o + i] = 2 * S[o + i] - 1;
      else if (kind === 2) for (i = 0; i < M; i += 1) S[o + i] = 1 + Math.floor(6 * S[o + i]);
      else if (kind === 3) for (i = 0; i < M; i += 1) S[o + i] = -Math.log(1 - S[o + i]);
      else if (kind === 5) for (i = 0; i < M; i += 1) S[o + i] = Math.tan(Math.PI * (S[o + i] - 0.5));
      else {
        for (i = 0; i < M; i += 1) S[o + i] = 2 * S[o + i] - 1;
        if (k === 0) {   // the wide error of kind 4, one for each row, from the numbers that follow
          for (i = 0; i < M; i += 1) {
            s = (s + 0x6D2B79F5) >>> 0;
            r = Math.imul(s ^ (s >>> 15), 1 | s);
            r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
            S[i] += 20 * (((r ^ (r >>> 14)) >>> 0) / 4294967296) - 10;
          }
        }
      }
      if (k > 0) for (i = 0; i < M; i += 1) S[o + i] += S[o - M + i];
    }
    STATE[kind] = s;
    DONE[kind] = Math.max(DONE[kind], n);
    return S.subarray((n - 1) * M, n * M);
  }
  // in a browser, the columns of all kinds are made one at a time while the page is idle, so that a first move of
  // either slider finds them ready; the columns of each kind come in order, so the values are the same either way
  if (typeof window !== "undefined" && typeof setTimeout === "function") {
    var idle = window.requestIdleCallback ? function (fn) { window.requestIdleCallback(fn); } :
      function (fn) { setTimeout(fn, 30); };
    var warm = function () {
      for (var kind = 1; kind <= 5; kind += 1) {
        if (DONE[kind] < NMAX) {
          extend(kind, DONE[kind] + 1);
          idle(warm);
          return;
        }
      }
    };
    idle(warm);
  }
  function scale(kind, n) {
    if (kind === 1) return [0, Math.sqrt(n / 3)];
    if (kind === 2) return [3.5 * n, Math.sqrt(35 * n / 12)];
    if (kind === 3) return [n, Math.sqrt(n)];
    if (kind === 4) return [0, Math.sqrt((n + 100) / 3)];
    return [0, 2 * n / IQR1];
  }
  var SAY = ["", "uniform", "die", "skewed", "dominant", "cauchy"];
  var NAMES = {
    en: ["", "uniform errors", "throws of a die", "exponential inputs (skewed)",
      "small uniform errors + one 10 times wider", "Cauchy inputs (heavy tails)"],
    vi: ["", "sai số phân bố đều", "lần gieo xúc xắc", "đầu vào phân bố mũ (lệch)",
      "sai số đều nhỏ + một sai số rộng gấp 10", "đầu vào Cauchy (đuôi dày)"],
  };

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var kind = Math.max(1, Math.min(5, Math.round(v.kind))), n = Math.max(1, Math.min(NMAX, Math.round(v.n)));
      var col = extend(kind, n), cd = scale(kind, n), c = cd[0], d = cd[1], i, z, within = 0, beyond = 0, far = 0;
      var bars = [], cnt;
      if (kind === 2) {
        cnt = new Float64Array(5 * n + 1);
        for (i = 0; i < M; i += 1) cnt[col[i] - n] += 1;
        for (i = 0; i <= 5 * n; i += 1) {
          if (cnt[i] > 0) bars.push([(i + n - c - 0.5) / d, 1 / d, cnt[i] / (M / d)]);
        }
      } else {
        cnt = new Float64Array(NB);
        for (i = 0; i < M; i += 1) {
          z = (col[i] - c) / d;
          if (z >= -ZM && z < ZM) cnt[Math.floor((z + ZM) / BIN)] += 1;
        }
        for (i = 0; i < NB; i += 1) if (cnt[i] > 0) bars.push([-ZM + i * BIN, BIN, cnt[i] / (M * BIN)]);
      }
      for (i = 0; i < M; i += 1) {
        z = Math.abs((col[i] - c) / d);
        if (z <= 1) within += 1;
        if (z > 3) beyond += 1;
        if (z > ZM) far += 1;
      }
      return { kind: kind, n: n, within: within / M, beyond: beyond / M, far: far / M, share: 100 / (n + 100),
        bars: bars, say: SAY[kind] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, z, top = 0.45;
      for (k = 0; k < m.bars.length; k += 1) top = Math.max(top, m.bars[k][2]);
      var ys = top > 0.6 ? 0.2 : 0.1, ymax = Math.ceil(top * 1.04 / ys) * ys;
      function Y(p) { return YB - p / ymax * (YB - TB); }
      out.push('<defs><clipPath id="central-limit-clip"><rect x="' + f(X(-ZM)) + '" y="0" width="' +
        f(X(ZM) - X(-ZM)) + '" height="' + H + '"/></clipPath></defs>');
      out.push('<g clip-path="url(#central-limit-clip)">');
      for (k = 0; k < m.bars.length; k += 1) {
        var b = m.bars[k];
        out.push('<rect class="soft" x="' + f(X(b[0])) + '" y="' + f(Y(b[2])) + '" width="' +
          f(X(b[0] + b[1]) - X(b[0])) + '" height="' + f(YB - Y(b[2])) + '"/>');
      }
      out.push("</g>");
      var pts = [];
      for (k = 0; k <= 320; k += 1) {
        z = -ZM + k * 2 * ZM / 320;
        pts.push(f(X(z)) + "," + f(Y(Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", X(-1), YB, X(-1), TB - 4), ln("ref", X(1), YB, X(1), TB - 4));
      out.push(ln("axis", XL - 4, YB, XR + 4, YB), ln("axis", XL, YB, XL, TB - 8));
      for (k = -4; k <= 4; k += 1) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      }
      for (k = 0; k * ys <= ymax + 1e-9; k += 1) {
        out.push(ln("tick", XL - 4, Y(k * ys), XL, Y(k * ys)));
        out.push(tx("num", XL - 6, Y(k * ys) + 3.5, t.num(k * ys, 1), "end"));
      }
      out.push(tx("num", XR + 4, YB + 30, vi ? "tổng đã chuẩn hoá, " + it("z") : "standardized sum, " + it("z"),
        "end"));
      out.push(tx("lab", 8, 16, NAMES[vi ? "vi" : "en"][m.kind] + ", " + it("n") + " = " + m.n, "start"));
      out.push(tx("num", 8, 32, vi ? "4000 tổng mô phỏng, đã chuẩn hoá; đường cong: phân bố chuẩn" :
        "4000 simulated sums, standardized; curve: the normal distribution", "start"));
      if (m.far > 0) {
        out.push(tx("num", XR, TB + 4, t.num(100 * m.far, 1) + (vi ? " % nằm ngoài ±4" : " % lie beyond ±4"), "end"));
      }
      return out.join("");
    },
  };
})());
