/* T1, chapter 14, fig:stt-two-solids. Two Einstein solids with a and b oscillators share q quanta, and the bars are
   the chances of each split by eq:stt-einstein. The still figure shows 3 and 3 oscillators with 6 quanta, and 60 and
   40 oscillators with 100 quanta. The reader also gives solid A a share of the quanta. The arrow shows where the next
   quantum most likely goes, and the readout gives the gain of ln(Omega) of each solid from one more quantum. */
phbFigure("stt-einstein", (function () {
  var W = 380, H = 250, X0 = 46, X1 = 352, Y0 = 208, Y1 = 44;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function bar(c, x, y, w) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(Y0 - y) + '"/>';
  }
  // the chances of 0 to q quanta in A, by the ratio from one split to the next, started at the peak
  function chances(a, b, q) {
    var up = function (k) { return (k + a) / (k + 1) * (q - k) / (q - k + b - 1); };
    var top = 0, l = [0], k, max = 0, sum = 0;
    for (k = 0; k < q; k++) {
      l[k + 1] = l[k] + Math.log(up(k));
      if (l[k + 1] > max + 1e-9) { max = l[k + 1]; top = k + 1; }
    }
    l.forEach(function (x) { sum += Math.exp(x - max); });
    return { top: top, l: l.map(function (x) { return x - max - Math.log(sum); }) };
  }
  function gain(n, k) { return Math.log((k + n) / (k + 1)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = chances(v.a, v.b, v.q), k = Math.round(v.s * v.q / 100), l = c.l;
      var up = k < v.q && l[k + 1] > l[k] + 1e-9, down = k > 0 && l[k - 1] > l[k] + 1e-9;
      return { k: k, top: c.top, lp: l[k] / Math.LN10, ga: gain(v.a, k), gb: gain(v.b, v.q - k),
        say: up ? "fill" : down ? "drain" : "peak" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = chances(v.a, v.b, v.q), max = Math.exp(c.l[c.top]);
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sx(k) { return X0 + (X1 - X0) * (k + 0.7) / (v.q + 1.4); }
      function sy(p) { return Y0 - (Y0 - Y1) * p / max; }
      var st = [1, 2, 5, 10, 20, 50].filter(function (s) { return v.q / s <= 7; })[0], k;
      for (k = 0; k <= v.q; k += st) out.push(ln("grid", sx(k), Y0, sx(k), Y1), tx("num", sx(k), Y0 + 15, t.num(k, 0)));
      [0, 0.5, 1].forEach(function (y) {
        out.push(ln("tick", X0 - 4, sy(y * max), X0, sy(y * max)),
          tx("num", X0 - 6, sy(y * max) + 3.5, t.num(y * max, max < 0.1 ? 3 : 2), "end"));
      });
      var w = 0.8 * (sx(1) - sx(0));
      c.l.forEach(function (x, i) {
        var p = Math.exp(x);
        if (i === m.k) out.push(bar("fill-a", sx(i) - w / 2, sy(p), w));
        else if (p > 0.002 * max) out.push(bar("soft", sx(i) - w / 2, sy(p), w));
      });
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 12));
      var x = sx(m.k), d = m.say === "fill" ? 1 : m.say === "drain" ? -1 : 0;
      out.push(ln("ref", x, Y0, x, 30));
      if (d) {
        out.push(ln("force", x, 30, x + 22 * d, 30),
          '<path class="fill-a" d="M' + f(x + 30 * d) + " 30L" + f(x + 21 * d) + " 26L" + f(x + 21 * d) + ' 34Z"/>');
      } else {
        out.push('<circle class="dot-a" cx="' + f(x) + '" cy="30" r="4"/>');
      }
      out.push(tx("lab", X0 - 20, 13, vi ? "xác suất" : "chance", "start"),
        tx("lab", X1 + 8, Y0 + 30, vi ? "số lượng tử trong A" : "quanta in A", "end"));
      return out.join("");
    },
  };
})());
