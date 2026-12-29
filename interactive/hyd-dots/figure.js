/* Q2, chapter 8, fig:hyd-three-pictures. The electron of a state with m_l = 0 is found N times, each time in a new atom. Left: all
   finds so far, the newest one in red, seen from the side or from above. Right: how many of them fell into each piece of the
   distance, with the curve that the theory expects. One seeded generator (mulberry32, seed 1927 + state) gives the places, so the
   same settings always give the same picture. */
phbFigure("hyd-dots", (function () {
  var W = 420, HT = 232, CX = 112, CY = 106, RAD = 100, X0 = 250, X1 = 402, Y0 = 196, TALL = 150, BINS = 27, MOST = 1200;
  var ST = [[1, 0, 6], [2, 0, 15], [2, 1, 15], [3, 0, 27], [3, 1, 27], [3, 2, 27]], NAMES = ["1s", "2s", "2p", "3s", "3p", "3d"], KEEP = {};
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(x, y, s) { return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle">' + s + "</text>"; }
  function fact(k) { return k < 2 ? 1 : k * fact(k - 1); }
  function state(s) {
    var n = ST[s][0], l = ST[s][1], c = [1], k, i, j, norm = 0;
    for (k = 0; k < n - l - 1; k++) c.push(2 * ((k + l + 1) / n - 1) / ((k + 1) * (k + 2 * l + 2)) * c[k]);
    for (i = 0; i < c.length; i++) for (j = 0; j < c.length; j++) norm += c[i] * c[j] * fact(2 * l + 2 + i + j) * Math.pow(n / 2, 2 * l + 3 + i + j);
    return function (r) {
      var q = 0, m;
      for (m = c.length - 1; m >= 0; m--) q = q * r + c[m];
      return Math.pow(q * Math.pow(r, l + 1) * Math.exp(-r / n), 2) / norm;
    };
  }
  function places(s) {
    if (KEEP[s]) return KEEP[s];
    var a = 1927 + s, p = state(s), l = ST[s][1], H = 0.02, tab = [0], out = [], i, lo, hi, m, q, c, g;
    function rnd() {
      var t;
      a = (a + 0x6D2B79F5) | 0;
      t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    }
    for (i = 1; i <= 3000; i++) tab.push(tab[i - 1] + H / 6 * (p((i - 1) * H) + 4 * p((i - 0.5) * H) + p(i * H)));
    for (i = 0; i < MOST; i++) {
      q = rnd() * tab[3000]; lo = 0; hi = 3000;
      while (hi - lo > 1) { m = (lo + hi) >> 1; if (tab[m] < q) lo = m; else hi = m; }
      do { c = 2 * rnd() - 1; g = l === 0 ? 1 : l === 1 ? c * c : Math.pow(3 * c * c - 1, 2) / 4; } while (rnd() >= g);
      out.push([H * (lo + (q - tab[lo]) / (tab[hi] - tab[lo])), c, 2 * Math.PI * rnd()]);
    }
    return (KEEP[s] = out);
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var all = places(v.s - 1), sum = 0, i;
      for (i = 0; i < v.n; i++) sum += all[i][0];
      return { last: all[v.n - 1][0], mean: sum / v.n, say: "state" + v.s };
    },
    draw: function (v, m, t) {
      var s = v.s - 1, all = places(s), p = state(s), end = ST[s][2], k = RAD / end, up = v.up * Math.PI / 180, bin = [], i, r, w, x, y, d = "", top = 0, big, q;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      for (i = 0; i < BINS; i++) bin.push(0);
      for (i = 0; i < v.n; i++) {
        r = all[i][0]; w = r * Math.sqrt(1 - all[i][1] * all[i][1]);
        x = w * Math.cos(all[i][2]);
        y = r * all[i][1] * Math.cos(up) + w * Math.sin(all[i][2]) * Math.sin(up);
        if (r < end) {
          bin[Math.floor(BINS * r / end)]++;
          out.push('<circle class="' + (i === v.n - 1 ? "fill-a" : "fill-ink") + '" cx="' + f(CX + k * x) + '" cy="' + f(CY - k * y) + '" r="' + (i === v.n - 1 ? 3.2 : 1.1) + '"/>');
        }
      }
      out.push(ln("line", CX - 4, CY, CX + 4, CY), ln("line", CX, CY - 4, CX, CY + 4), tx(CX, 224, NAMES[s]));
      if (v.up < 85) out.push(ln("axis", 14, 40, 14, 40 - 26 * Math.cos(up)), '<text class="lab it" x="20" y="' + f(46 - 26 * Math.cos(up)) + '">z</text>');
      for (i = 0; i <= 270; i++) top = Math.max(top, p(end * i / 270));
      big = v.n * end / BINS * top * 1.12;
      for (i = 0; i < BINS; i++) big = Math.max(big, bin[i]);
      for (i = 0; i < BINS; i++) if (bin[i]) {
        w = (X1 - X0) / BINS; q = TALL * bin[i] / big;
        out.push('<rect class="fill-soft" x="' + f(X0 + w * i) + '" y="' + f(Y0 - q) + '" width="' + f(w) + '" height="' + f(q) + '"/>');
      }
      for (i = 0; i <= 270; i++) d += (d ? "L" : "M") + f(X0 + (X1 - X0) * i / 270) + " " + f(Y0 - TALL * v.n * end / BINS * p(end * i / 270) / big);
      out.push('<path class="path" fill="none" d="' + d + '"/>', ln("axis", X0, Y0, X1 + 10, Y0), ln("axis", X0, Y0, X0, 34));
      w = end < 10 ? 2 : end < 20 ? 4 : 9;
      for (i = w; i <= end; i += w) out.push(ln("tick", X0 + (X1 - X0) * i / end, Y0 - 3, X0 + (X1 - X0) * i / end, Y0 + 3), tx(X0 + (X1 - X0) * i / end, 211, i));
      out.push('<text class="lab it" x="' + (X1 + 10) + '" y="225" text-anchor="end">r/a</text>');
      return out.join("");
    },
  };
})());
