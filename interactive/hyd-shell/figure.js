/* Q2, chapter 8, fig:hyd-point-shell. Left: 300 finds of the electron seen from one side, those inside the ball of the
   radius r in red. The distances are the 300 equal parts of the share P, the directions are spread evenly over the ball (the
   mean over all m_l). Right: the density u^2 in a shell with the part inside the ball filled. */
phbFigure("hyd-shell", (function () {
  var W = 420, HT = 214, CX = 100, CY = 98, RAD = 88, X0 = 222, X1 = 408, Y0 = 186, TALL = 158, N = 300;
  var ST = [[1, 0, 6], [2, 0, 15], [2, 1, 15], [3, 0, 27], [3, 1, 27], [3, 2, 27]], NAMES = ["1s", "2s", "2p", "3s", "3p", "3d"];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(x, y, s, a) {
    return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>";
  }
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
  function table(s) {
    var p = state(s), H = 0.02, out = [0], i;
    for (i = 1; i <= 3000; i++) out.push(out[i - 1] + H / 6 * (p((i - 1) * H) + 4 * p((i - 0.5) * H) + p(i * H)));
    return out;
  }
  function share(tab, r) {
    var i = Math.min(2999, Math.floor(r / 0.02 + 1e-9));
    return tab[i] + (tab[i + 1] - tab[i]) * (r / 0.02 - i);
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var P = share(table(v.s - 1), v.r);
      return { pm: 52.9465 * v.r, share: 100 * P, say: "state" + v.s };
    },
    draw: function (v, m, t) {
      var s = v.s - 1, p = state(s), tab = table(s), end = ST[s][2], k = RAD / end, i, j, q, r, z, a, b, w, top = 0, d, x;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      j = 0;
      for (i = 0; i < N; i++) {
        q = (i + 0.5) / N;
        while (j < 3000 && tab[j] < q) j++;
        r = 0.02 * (j - (tab[j] - q) / (tab[j] - tab[j - 1]));
        for (z = 0, w = 0.5, b = i + 1; b > 0; b = Math.floor(b / 2), w /= 2) z += w * (b % 2);
        z = 2 * z - 1; a = 2.399963 * i;
        x = r * Math.sqrt(1 - z * z) * Math.cos(a);
        if (Math.hypot(x, r * z) < end) out.push('<circle class="' + (r <= v.r ? "fill-a" : "fill-soft") + '" cx="' + f(CX + k * x) + '" cy="' + f(CY - k * r * z) + '" r="1.6"/>');
      }
      if (v.r <= end) out.push('<circle class="line" fill="none" cx="' + CX + '" cy="' + CY + '" r="' + f(k * v.r) + '"/>');
      out.push(tx(CX, 208, NAMES[s]));
      for (i = 0; i <= 270; i++) top = Math.max(top, p(end * i / 270));
      d = "M" + X0 + " " + Y0;
      for (i = 0; i <= 90; i++) {
        r = Math.min(v.r, end) * i / 90;
        d += "L" + f(X0 + (X1 - X0) * r / end) + " " + f(Y0 - TALL * p(r) / top);
      }
      out.push('<path class="fill-soft" d="' + d + "L" + f(X0 + (X1 - X0) * r / end) + " " + Y0 + 'Z"/>');
      d = "";
      for (i = 0; i <= 270; i++) d += (d ? "L" : "M") + f(X0 + (X1 - X0) * i / 270) + " " + f(Y0 - TALL * p(end * i / 270) / top);
      out.push('<path class="path" fill="none" d="' + d + '"/>');
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, 16));
      if (v.r <= end) out.push(ln("line", X0 + (X1 - X0) * v.r / end, Y0, X0 + (X1 - X0) * v.r / end, Y0 - TALL));
      w = end < 10 ? 1 : end < 20 ? 4 : 9;
      for (i = w; i <= end; i += w) out.push(ln("tick", X0 + (X1 - X0) * i / end, Y0 - 3, X0 + (X1 - X0) * i / end, Y0 + 3), tx(X0 + (X1 - X0) * i / end, 201, i));
      out.push('<text class="lab it" x="' + (X0 + 6) + '" y="22">u²</text>', '<text class="lab it" x="' + (X1 + 8) + '" y="212" text-anchor="end">r/a</text>');
      return out.join("");
    },
  };
})());
