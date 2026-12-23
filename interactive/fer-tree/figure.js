/* F1, chapter 1, fig:fer-tuner-tree. The tree of ex:fer-tuners, the piano tuners of the Chicago area, as
   figs/F1/f1-01-tuner-tree.py. The reader sets the two bounds of each guessed factor: the people per home (h is its
   inverse), the homes per piano (q is its inverse), the tunings of a piano a year (t) and the tunings of one tuner a
   year (k). Each factor is the geometric mean of its bounds (eq:fer-geomean), with the spread s = ln(b/a)/2 on the
   log scale. The root is N = P h q t / k with P = 9.41e6 people (data/F1/bls-oews-tuners), and its factor of
   uncertainty is exp(sqrt(s_h^2 + s_q^2 + s_t^2 + s_k^2)) (eq:fer-spread-sum). Two bounds in the wrong order are
   taken in the right one. At the start values, the bounds of the text, the graph is the still picture: N = 157 with
   the factor 2.6. */
phbFigure("fer-tree", (function () {
  var W = 440, H = 244, P = 9.41e6, L = 12.5;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function pair(a, b) { return a <= b ? [a, b] : [b, a]; }
  // a box centred at x with its top at y and the lines of text; the root is in the accent
  function box(out, x, y, w, lines, root) {
    var h = lines.length * L + 10;
    out.push('<rect class="' + (root ? "soft" : "body") + '" x="' + f(x - w / 2) + '" y="' + f(y) + '" width="' + w +
      '" height="' + f(h) + '" rx="5" style="stroke-width:' + (root ? 1.2 : 0.8) + '"/>');
    lines.forEach(function (s, i) { out.push(tx("lab", x, y + 15 + i * L, s)); });
    return [x, y, h];
  }
  function join(out, top, below) {
    var y0 = top[1] + top[2], y1 = below[1], ym = (y0 + y1) / 2;
    out.push('<polyline class="muted" points="' + f(top[0]) + "," + f(y0) + " " + f(top[0]) + "," + f(ym) + " " +
      f(below[0]) + "," + f(ym) + " " + f(below[0]) + "," + f(y1) + '"/>');
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var hp = pair(v.h1, v.h2), qp = pair(v.q1, v.q2), tp = pair(v.t1, v.t2), kp = pair(v.k1, v.k2);
      // the bounds of each factor: h and q are the inverses of the people per home and the homes per piano
      var B = { h: [1 / hp[1], 1 / hp[0]], q: [1 / qp[1], 1 / qp[0]], t: tp, k: kp }, m = { say: "h" }, sum = 0, top = -1;
      ["h", "q", "t", "k"].forEach(function (n) {
        var a = B[n][0], b = B[n][1], s = Math.log(b / a) / 2;
        m[n] = Math.sqrt(a * b); m["s" + n] = s; sum += s * s;
        if (s > top + 1e-12) { top = s; m.say = n; }
      });
      m.need = P * m.h * m.q * m.t;
      m.N = m.need / m.k;
      m.F = Math.exp(Math.sqrt(sum));
      m.share = sum > 0 ? 100 * top * top / sum : 0;
      if (sum === 0) m.say = "none";
      return m;
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function n(x, d) { return t.num(x, d); }
      // a bound as the text gives it: no zeros at the end of the decimals
      function b(x) { return n(x, 2).replace(/([.,]\d*?)0+$/, "$1").replace(/[.,]$/, ""); }
      function sci(x, d) {
        var k = Math.floor(Math.log(x) / Math.LN10 + 1e-12);
        return n(x / Math.pow(10, k), d) + " × 10" + sup(String(k));
      }
      function frac(lo, hi) { return "1/" + b(hi) + (en ? " to " : " đến ") + "1/" + b(lo); }
      function rng(lo, hi) { return b(lo) + (en ? " to " : " đến ") + b(hi); }
      var hp = pair(v.h1, v.h2), qp = pair(v.q1, v.q2), tp = pair(v.t1, v.t2), kp = pair(v.k1, v.k2);
      var root = box(out, W / 2, 6, 200, [en ? "piano tuners" : "thợ lên dây đàn piano",
        it("N") + " = " + it("P h q t") + " / " + it("k") + " = " + n(m.N, 0),
        (en ? "factor of uncertainty " : "hệ số bất định ") + n(m.F, 1)], true);
      var need = box(out, 125, 78, 190, en ? ["tunings that the pianos", "need in a year",
        it("P h q t") + " = " + sci(m.need, 2)] : ["số lần lên dây các đàn", "cần trong một năm",
        it("P h q t") + " = " + sci(m.need, 2)]);
      var tuner = box(out, 352, 78, 140, en ? ["tunings of one", "tuner in a year", rng(kp[0], kp[1]),
        it("k") + " = " + n(m.k, 0)] : ["số lần lên dây", "một thợ làm trong năm", rng(kp[0], kp[1]),
        it("k") + " = " + n(m.k, 0)]);
      join(out, root, need);
      join(out, root, tuner);
      var leaves = [
        en ? ["people", "in the area", "known", it("P") + " = " + sci(P, 2)] :
          ["số người", "trong vùng", "đã biết", it("P") + " = " + sci(P, 2)],
        en ? ["homes", "per person", frac(hp[0], hp[1]), it("h") + " = " + n(m.h, 3)] :
          ["số hộ", "trên mỗi người", frac(hp[0], hp[1]), it("h") + " = " + n(m.h, 3)],
        en ? ["pianos", "per home", frac(qp[0], qp[1]), it("q") + " = " + n(m.q, 4)] :
          ["số đàn piano", "trên mỗi hộ", frac(qp[0], qp[1]), it("q") + " = " + n(m.q, 4)],
        en ? ["tunings of a", "piano a year", rng(tp[0], tp[1]), it("t") + " = " + n(m.t, 2)] :
          ["số lần lên dây", "một đàn trong năm", rng(tp[0], tp[1]), it("t") + " = " + n(m.t, 2)]];
      leaves.forEach(function (lines, i) { join(out, need, box(out, 57 + i * 108, 170, 104, lines)); });
      return out.join("");
    },
  };
})());
