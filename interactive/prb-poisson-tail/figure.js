/* F6 Chapter 1, fig:prb-tail. The Poisson distribution of the mean b and its tail from k. The sliders set the
   expected background b and the observed count k. The model repeats Poisson and Tail of examples/F6/counts/counts.go:
   P(j | b) = b^j e^(-b) / j!, with ln j! summed as logs, and P(k or more | b) added from k upward. The figure draws
   the probabilities as bars on a logarithmic axis, the bars from k on in the accent. The axes follow b and k: the
   count axis runs past both, and the probability axis goes down to the smallest bar drawn, so no bar is cut. */
phbFigure("prb-poisson-tail", (function () {
  var W = 400, H = 300, XL = 52, XR = 372, YT = 42, YB = 200;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  // x as m × 10^e with two decimals of m, through t.num for the decimal mark of the page
  function sci(t, x) {
    var e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
    if (Number(m.toFixed(2)) >= 10) { e += 1; m /= 10; }
    return e === 0 ? t.num(x, 2) : t.num(m, 2) + " × 10" + sup(t.num(e, 0));
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function lfact(j) { var s = 0, i; for (i = 2; i <= j; i++) s += Math.log(i); return s; }
  function pois(j, b) { return Math.exp(j * Math.log(b) - b - lfact(j)); }
  // P(k or more | b), adding the terms from k upward, as Tail in counts.go
  function tail(k, b) {
    if (k <= 0) return 1;
    var s = 0, term = pois(k, b), j;
    for (j = k; term > 1e-17 * s || j < Math.floor(b) + 1; j++) { s += term; term *= b / (j + 1); }
    return s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = clamp(v.b, 1, 10), k = Math.round(clamp(v.k, 1, 20)), p = tail(k, b);
      var jmax = Math.max(k + 3, Math.ceil(b + 4 * Math.sqrt(b) + 2));
      return { b: b, k: k, p: p, one: 1 / p, pk: pois(k, b), jmax: jmax,
        say: p > 0.05 ? "common" : (p > 0.001 ? "rare" : "very") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], j, e, bw, x0, y, pmin = 1;
      for (j = 0; j <= m.jmax; j++) pmin = Math.min(pmin, pois(j, m.b));
      var e0 = Math.floor(Math.log10(pmin)), e1 = 0, de = Math.max(1, Math.ceil((e1 - e0) / 6));
      function X(x) { return XL + (x + 0.7) / (m.jmax + 1.4) * (XR - XL); }
      function Y(p) { return YB - (Math.log10(p) - e0) / (e1 - e0) * (YB - YT); }
      bw = 0.72 * (XR - XL) / (m.jmax + 1.4);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Phân bố Poisson với trung bình " + it("b") + " và đuôi của nó từ " + it("k") :
        "The Poisson distribution of mean " + it("b") + " and its tail from " + it("k"), "start"));
      for (j = 0; j <= m.jmax; j++) {
        y = Y(pois(j, m.b));
        x0 = X(j) - bw / 2;
        out.push(rect(j >= m.k ? "soft" : "ground", x0, y, bw, YB - y));
      }
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT));
      var js = m.jmax <= 12 ? 2 : (m.jmax <= 30 ? 5 : 10);
      for (j = 0; j <= m.jmax; j += js) {
        out.push(ln("tick", X(j), YB, X(j), YB + 4), tx("num", X(j), YB + 15, t.num(j, 0)));
      }
      for (e = e1; e >= e0; e -= de) {
        out.push(ln("tick", XL - 4, Y(Math.pow(10, e)), XL, Y(Math.pow(10, e))),
          tx("num", XL - 6, Y(Math.pow(10, e)) + 4, e === 0 ? "1" : "10" + sup(t.num(e, 0)), "end"));
      }
      out.push(ln("ref", X(m.b), YB, X(m.b), YT));
      out.push(tx("lab", X(m.b), YT - 4, it("b")));
      out.push(tx("lab", XR, YB + 28, vi ? "số đếm " + it("j") : "count " + it("j"), "end"));
      out.push(tx("lab", 8, YT - 8, it("P") + "(" + it("j") + " | " + it("b") + ")", "start"));
      out.push(tx("num", 8, 250, it("b") + " = " + t.num(m.b, 1) + ",  " + it("k") + " = " + t.num(m.k, 0) + ",  " +
        it("P") + "(" + it("k") + " | " + it("b") + ") = " + sci(t, m.pk), "start"));
      out.push(tx("num", 8, 270, it("P") + "(" + it("j") + " ≥ " + it("k") + " | " + it("b") + ") = " +
        sci(t, m.p) + (vi ? ",  khoảng một lần trong " : ",  about one in ") + (m.one < 1e5 ? t.num(m.one, 0) : sci(t, m.one)), "start"));
      return out.join("");
    },
  };
})());
