/* Q2, chapter 10, fig:idp-two-ways. Pairs of atoms fall for 0.358 s from a cloud with the rms size s and land with the
   vertical distance d. There are 1 + k exp(-(d/l)^2) times as many as by chance, l = hbar t / (m s), k = 1 for bosons,
   -1 for fermions, 0 for atoms that differ. The number of pairs by chance is 100 times 2^g on 0 to 3 mm. */
phbFigure("idp-pairs", (function () {
  var W = 440, HT = 214, NB = 20, DM = 3, C = 1.054572e-34 * 0.358 / 1.660539e-27 * 1e9;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rnd(seed) {
    return function () {
      seed |= 0; seed = seed + 0x6D2B79F5 | 0;
      var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function run(v) {
    var n = 100 * Math.pow(2, v.g), l = C / (v.m * v.s), r = rnd(2007), bins = [], last = [], i, d, u;
    for (i = 0; i < NB; i++) bins.push(0);
    for (i = 0; i < 2 * n; i++) {
      d = DM * r(); u = r();
      if (u < (1 + v.k * Math.exp(-d * d / l / l)) / 2) {
        bins[Math.min(NB - 1, Math.floor(d / DM * NB))]++;
        if (last.length < 24) last.push(d);
      }
    }
    return { l: l, bins: bins, last: last, e: n / NB };
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var q = run(v), i, n = Math.max(1, Math.round(q.l / DM * NB)), x = 0;
      for (i = 0; i < n; i++) x += q.bins[i] - q.e;
      return { l: q.l, c: q.bins[0], e: q.e, say: !v.k ? "none" : v.k * x < 3 * Math.sqrt(n * q.e) ? "few" : v.k > 0 ? "bump" : "dip" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var q = run(v), X = 236, Y = 166, w = 190 / NB, h = 60, pts = [], i, x, y;
      out.push('<rect class="fill-soft" x="14" y="26" width="176" height="140"/>');
      q.last.forEach(function (d, k) {
        var c = d < q.l ? "fill-a" : "fill-ink", at = 22 + 7 * k;
        [-1, 1].forEach(function (s) {
          out.push('<circle class="' + c + '" cx="' + f(at) + '" cy="' + f(96 + s * d * 21) + '" r="2.4"/>');
        });
        out.push(ln("ref", at, 96 - d * 21, at, 96 + d * 21));
      });
      out.push(tx("lab", 102, 16, vi ? "24 cặp đầu tiên" : "the first 24 pairs"));
      out.push(tx("lab", 102, 184, vi ? "đỏ: gần hơn ℓ" : "red: closer than ℓ"));
      [0, 1, 2].forEach(function (k) {
        out.push(ln("grid", X, Y - h * k, X + 190, Y - h * k), tx("num", X - 5, Y - h * k + 4, t.num(k, 0), "end"));
      });
      q.bins.forEach(function (n, k) {
        y = Math.min(140, h * n / q.e);
        out.push('<rect class="fill-soft" x="' + f(X + k * w + 0.6) + '" y="' + f(Y - y) + '" width="' + f(w - 1.2) +
          '" height="' + f(y) + '"/>');
      });
      for (i = 0; i <= 90; i++) {
        x = DM * i / 90;
        pts.push(f(X + 190 * i / 90) + "," + f(Y - h * (1 + v.k * Math.exp(-x * x / q.l / q.l))));
      }
      out.push('<polyline class="path" fill="none" points="' + pts.join(" ") + '"/>');
      out.push(ln("axis", X, Y, X + 190, Y), ln("axis", X, Y, X, 26));
      [0, 1, 2, 3].forEach(function (d) {
        out.push(ln("axis", X + 190 * d / 3, Y, X + 190 * d / 3, Y + 4), tx("num", X + 190 * d / 3, Y + 16, t.num(d, 0)));
      });
      out.push(tx("lab", X + 95, 202, vi ? "khoảng cách d (mm)" : "distance d (mm)"));
      out.push(tx("lab", X + 95, 16, vi ? "số cặp chia cho số cặp do ngẫu nhiên" : "pairs, divided by pairs by chance"));
      return out.join("");
    },
  };
})());
