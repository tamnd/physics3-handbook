/* F1, chapter 8, fig:bio-network. The network of West, Brown and Enquist (1997) that splits each tube into n = 2 at
   each level, as figs/F1/f1-08-network.py: the radius falls by 2^(-1/2) and the length by 2^(-1/3) from one level to
   the next, 72 px for 1 inch of the still. The reader sets the last level N, the capillaries; the levels k = 0 to N
   are drawn up to N = 4, with the spread of the two branches of level k at 0.62 - 0.1 k rad as in the still. The
   model counts the N_c = 2^N capillaries and the volume of blood of sec:bio-models, V_b = v_c 2^N times the sum of
   2^(j/3) for j = 0 to N, in units of the volume v_c of one capillary, and gives
   the exponent of N_c against V_b from the network of N - 1 levels to that of N, ln 2 / ln(V_b(N)/V_b(N - 1)). It
   tends to 3/4 for many levels (eq:bio-network). At the start value, N = 3, the picture is the still picture. */
phbFigure("bio-network", (function () {
  var W = 340, H = 216, U = 72, XB = 12, YB = 200, L0 = 0.75, W0 = 3.2, DRAWN = 4;
  var Q = Math.pow(2, 1 / 3);
  function vol(n) { var s = 0; for (var j = 0; j <= n; j++) s += Math.pow(Q, j); return Math.pow(2, n) * s; }
  function spread(k) { return 0.62 - 0.1 * k; }

  function f(x) { return Number(x).toFixed(2); }
  function S(x, y) { return [XB + U * x, YB - U * y]; }
  function tx(c, p, s, anchor) {
    return '<text class="' + c + '" x="' + f(p[0]) + '" y="' + f(p[1]) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.N), V = vol(n), r = V / vol(n - 1);
      return { N: n, Nc: Math.pow(2, n), V: V, vr: r, ex: Math.LN2 / Math.log(r),
        say: n > DRAWN ? "hidden" : "drawn" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var last = Math.min(m.N, DRAWN), ends = [], mids = [], dots = [];
      var rd = last <= 3 ? 2.52 : 2.52 * Math.pow(0.8, last - 3);
      // with level 4 the tree moves 24 px to the right, so that its left branches stay clear of the names of the levels
      var dx = last >= 4 ? 24 : 0;
      function T(x, y) { var p = S(x, y); return [p[0] + dx, p[1]]; }
      function branch(x, y, ang, len, wid, k) {
        var x1 = x + len * Math.cos(ang), y1 = y + len * Math.sin(ang), p = T(x, y), q = T(x1, y1);
        out.push('<line class="line" x1="' + f(p[0]) + '" y1="' + f(p[1]) + '" x2="' + f(q[0]) + '" y2="' + f(q[1]) +
          '" style="stroke-width:' + f(wid) + ';stroke-linecap:butt"/>');
        (mids[k] = mids[k] || []).push((y + y1) / 2);
        if (k === last) { ends.push([x1, y1]); dots.push(q); return; }
        [-1, 1].forEach(function (s) { branch(x1, y1, ang + s * spread(k), len * Math.pow(2, -1 / 3), wid * Math.SQRT1_2, k + 1); });
      }
      branch(1.6, 0, Math.PI / 2, L0, W0, 0);
      dots.forEach(function (q) { out.push('<circle class="dot-a" cx="' + f(q[0]) + '" cy="' + f(q[1]) + '" r="' + f(rd) + '"/>'); });
      mids.forEach(function (ys, k) {
        var ym = ys.reduce(function (a, b) { return a + b; }, 0) / ys.length;
        out.push(tx("lab", [6, S(0, ym)[1] + 4], it("k") + " = " + k, "start"));
      });
      var top = Math.max.apply(null, ends.map(function (e) { return e[1]; }));
      var right = Math.max.apply(null, ends.map(function (e) { return e[0]; }));
      var pe = T(right + 0.1, top);
      out.push(tx("lab a", [pe[0] + 2, pe[1] + 4], en ? "ends" : "đầu mút", "start"));
      out.push(tx("lab", S(3.15, 1.25).map(function (c, i) { return i ? c + 4 : c; }),
        it("r") + sub(it("k") + "+1") + " = 2" + sup("−1/2") + " " + it("r") + sub(it("k")), "start"));
      out.push(tx("lab", S(3.15, 0.9).map(function (c, i) { return i ? c + 4 : c; }),
        it("l") + sub(it("k") + "+1") + " = 2" + sup("−1/3") + " " + it("l") + sub(it("k")), "start"));
      if (m.N > DRAWN) {
        out.push(tx("lab", [170, S(0, 0.15)[1] + 4], m.N === 5 ? (en ? "level 5 not drawn" : "không vẽ cấp 5") :
          en ? "levels 5 to " + m.N + " not drawn" : "không vẽ các cấp 5 đến " + m.N, "start"));
      }
      return out.join("");
    },
  };
})());
