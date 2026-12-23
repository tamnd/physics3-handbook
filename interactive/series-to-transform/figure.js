/* F4, chapter 3, fig:ftr-series-transform. A rectangular pulse of length tau = 1 repeated with the period T that the
   reader sets. Above, the train against t/tau from -10 to 10. Below, against omega tau/2 pi from -3 to 3: the lines
   T c_n = sinc(pi n/T) (accent stems and dots) at n/T, the lines c_n themselves (ink dots), and the transform of one
   pulse divided by tau, sinc(omega tau/2) (dashed). The tops of the stems stay on the dashed curve for every T, while
   the lines come closer as 1/T and each c_n shrinks as 1/T. At the start, T = 4 tau, the figure is the middle column
   of the still picture figs/F4/f4-03-series-transform.py. Computed from a formula, not simulated. */
phbFigure("series-to-transform", (function () {
  var W = 400, H = 240, NC = 601;
  var X0 = 34, X1 = 392, TY0 = 74, TY1 = 22, BY0 = 200, BY1 = 96, BYMIN = -0.3, BYMAX = 1.1;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function sinc(x) { return Math.abs(x) < 1e-12 ? 1 : Math.sin(x) / x; }
  function TX(t) { return X0 + (X1 - X0) * (t + 10) / 20; }
  function TY(y) { return TY0 - (TY0 - TY1) * y / 1.2; }
  function BX(u) { return X0 + (X1 - X0) * (u + 3) / 6; }
  function BY(y) { return BY0 - (BY0 - BY1) * (y - BYMIN) / (BYMAX - BYMIN); }
  function period(v) { return Math.max(1.25, Math.min(16, v.T)); }
  var CURVE = [];
  (function () {
    for (var i = 0; i < NC; i++) { var u = -3 + 6 * i / (NC - 1); CURVE.push([BX(u), BY(sinc(Math.PI * u))]); }
  })();

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = period(v), R = Math.round(T), lobe = Math.abs(T - R) < 1e-9 ? 2 * R - 1 : 2 * Math.floor(T) + 1;
      return { T: T, spacing: 1 / T, lobe: lobe, say: T < 3 ? "coarse" : T >= 8 ? "fine" : "mid" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var T = m.T, tr = [[TX(-10), TY(0)]], k, l, r, n, u, h, nmax = Math.floor(3 * T + 1e-9);
      // the train
      for (k = -Math.ceil(10 / T) - 1; k <= Math.ceil(10 / T) + 1; k++) {
        l = Math.max(-10, k * T - 0.5);
        r = Math.min(10, k * T + 0.5);
        if (r <= l) continue;
        tr.push([TX(l), TY(0)], [TX(l), TY(1)], [TX(r), TY(1)], [TX(r), TY(0)]);
      }
      tr.push([TX(10), TY(0)]);
      out.push(ln("axis", X0, TY0, X1, TY0));
      [-8, 0, 8].forEach(function (q) {
        out.push(ln("tick", TX(q), TY0, TX(q), TY0 + 4), tx("num", TX(q), TY0 + 14, t.num(q, 0)));
      });
      out.push(poly("line", tr));
      out.push(tx("num", X1, TY0 + 14, it("t") + "/" + it("τ"), "end"));
      out.push(tx("lab a", X1, TY1 - 6, it("T") + " = " + t.num(T, 2) + it("τ"), "end"));
      // the lines and the transform of one pulse
      out.push(ln("grid", X0, BY(0), X1, BY(0)));
      out.push(ln("axis", X0, BY0, X1, BY0), ln("axis", X0, BY0, X0, BY1 - 6));
      [-3, -2, -1, 0, 1, 2, 3].forEach(function (q) {
        out.push(ln("tick", BX(q), BY0, BX(q), BY0 + 4));
        if (q % 2 === 0) out.push(tx("num", BX(q), BY0 + 14, t.num(q, 0)));
      });
      out.push(ln("tick", X0 - 3, BY(1), X0, BY(1)), tx("num", X0 - 3, BY(1) + 3, t.num(1, 0), "end"));
      out.push(poly("ref", CURVE));
      for (n = -nmax; n <= nmax; n++) {
        u = n / T;
        h = sinc(Math.PI * u);
        if (Math.abs(h) < 1e-9) continue;
        out.push(ln("path", BX(u), BY(0), BX(u), BY(h)), dot("dot-a", BX(u), BY(h), 1.6));
        out.push(dot("dot", BX(u), BY(h / T), 1.3));
      }
      out.push(dot("dot-a", BX(1.75), BY(0.98), 1.6));
      out.push(tx("lab a", BX(1.82), BY(0.98) + 4, it("T") + it("c") + sb(it("n")), "start"));
      out.push(dot("dot", BX(1.75), BY(0.8), 1.3), tx("lab", BX(1.82), BY(0.8) + 4, it("c") + sb(it("n")), "start"));
      out.push(tx("lab", BX(1.1), BY(0.15), (vi ? "một xung" : "one pulse"), "start"));
      out.push(tx("num", X1, BY0 + 28, it("ω") + it("τ") + "/2" + it("π"), "end"));
      return out.join("");
    },
  };
})());
