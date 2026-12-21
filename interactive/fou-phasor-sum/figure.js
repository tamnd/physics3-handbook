/* M2, chapter 9, fig:fou-phasor-sum. The square wave of height A has 2 c_n = -4iA/(pi n) for odd n; the sawtooth
   A(2t/T - 1) has 2 c_n = 2iA/(pi n) for every n >= 1 (ex:fou-square-wave). The arrow of the harmonic n is
   2 c_n e^{i n 2 pi t/T}; the real part of the tip of the first K arrows, put head to tail, is the sum S of the first
   K terms of @eq:fou-real-series. (a) The complex plane: the arrows (ink), the tip and its real part (accent). The
   scale is set by the total length of the K arrows, so that the tip stays inside for every t. (b) S/A over one
   period (accent) on the wave (grey, dashed), with the moment of (a). At the start values, the square wave with
   K = 4 at t = 0.1 T, the picture is the still picture, figs/M2/m2-09-phasor-sum.py. An arrow gets its name n
   beside its middle when it is 16 px long or more and a place there is clear of the arrows, the axes and the names. */
phbFigure("fou-phasor-sum", (function () {
  var W = 340, H = 200;
  var CX = 92, CY = 100, RP = 80;                      // (a): the origin and the radius in px of the longest chain
  var BX0 = 216, BX1 = 330, PY = 100, SY = 40;         // (b): t/T = 0..1 across, px per A up

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function IT(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function arrow(c, x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy);
    if (L < 1.5) return "";
    var ux = dx / L, uy = dy / L, h = Math.min(6, 0.6 * L), bx = x2 - h * ux, by = y2 - h * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 2.6 * uy) + "," + f(by + 2.6 * ux) + " " + f(bx + 2.6 * uy) + "," + f(by - 2.6 * ux) + '"/>';
  }
  // the terms: the harmonic n, the length of its arrow (in A) and its angle at t = 0
  function terms(w, K) {
    var out = [], j;
    for (j = 0; j < K; j++) {
      var n = w === 1 ? 2 * j + 1 : j + 1;
      out.push({ n: n, L: (w === 1 ? 4 : 2) / (Math.PI * n), ph: w === 1 ? -Math.PI / 2 : Math.PI / 2 });
    }
    return out;
  }
  function sum(ts, t) {
    var th = 2 * Math.PI * t, re = 0;
    ts.forEach(function (q) { re += q.L * Math.cos(q.n * th + q.ph); });
    return re;
  }
  function wave(w, t) {
    if (t <= 0 || t >= 1) return 0;
    if (w === 1) return t < 0.5 ? 1 : t > 0.5 ? -1 : 0;
    return 2 * t - 1;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ts = terms(v.w, v.K);
      return { S: sum(ts, v.t), x: wave(v.w, v.t), nmax: ts[ts.length - 1].n, K: v.K,
               say: v.K === 1 ? "one" : v.w === 1 ? "square" : "saw" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var ts = terms(v.w, v.K), R = 0, th = 2 * Math.PI * v.t;
      ts.forEach(function (q) { R += q.L; });
      var S = RP / R;
      // (a) the axes of the complex plane
      out.push(tx("num", 4, 12, "(a)", "start"));
      out.push(ln("axis", CX - 86, CY, CX + 86, CY), ln("axis", CX, CY + 86, CX, CY - 86));
      out.push(tx("lab", CX + 88, CY + 14, "Re", "end"), tx("lab", CX + 5, CY - 80, "Im", "start"));
      // the arrows head to tail, the tip, and its real part on the real axis
      var p = [CX, CY], pts = [], segs = [];
      ts.forEach(function (q) {
        var a = q.n * th + q.ph, e = [p[0] + S * q.L * Math.cos(a), p[1] - S * q.L * Math.sin(a)];
        segs.push([p, e, q.n]);
        p = e;
      });
      out.push(ln("ref", p[0], p[1], p[0], CY));
      segs.forEach(function (s) { out.push(arrow("vel", s[0][0], s[0][1], s[1][0], s[1][1])); });
      out.push('<circle class="dot-a" cx="' + f(p[0]) + '" cy="' + f(CY) + '" r="3"/>');
      // the names n = 1, 3, ... beside the middles of the long arrows, clear of every line and of each other
      function along(a, b) {
        var L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.ceil(L / 3)), i;
        for (i = 0; i <= n; i++) pts.push([a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n]);
      }
      segs.forEach(function (s) { along(s[0], s[1]); });
      along([CX - 86, CY], [CX + 86, CY]); along([CX, CY + 86], [CX, CY - 86]); along(p, [p[0], CY]);
      var taken = [[CX + 76, CY + 10, 14, 7], [CX + 12, CY - 84, 10, 7]];
      function free(c, hw) {
        if (c[0] - hw < 2 || c[0] + hw > BX0 - 30 || c[1] - 6 < 16 || c[1] + 6 > H - 4) return false;
        return pts.every(function (q) { return Math.abs(q[0] - c[0]) > hw + 2 || Math.abs(q[1] - c[1]) > 8; }) &&
          taken.every(function (b) { return Math.abs(b[0] - c[0]) > b[2] + hw + 2 || Math.abs(b[1] - c[1]) > 14; });
      }
      segs.forEach(function (s) {
        var dx = s[1][0] - s[0][0], dy = s[1][1] - s[0][1], L = Math.hypot(dx, dy), i, j;
        if (L < 16) return;
        var hw = s[2] < 10 ? 14 : 17, mx = (s[0][0] + s[1][0]) / 2, my = (s[0][1] + s[1][1]) / 2;
        var nx = -dy / L, ny = dx / L, d = [10, 15, 21], sg = [1, -1];
        for (i = 0; i < d.length; i++) {
          for (j = 0; j < 2; j++) {
            var c = [mx + sg[j] * d[i] * nx, my + sg[j] * d[i] * ny];
            if (free(c, hw)) {
              out.push(tx("num", c[0], c[1] + 3.5, IT("n") + " = " + s[2]));
              taken.push([c[0], c[1], hw]);
              return;
            }
          }
        }
      });
      // (b) the sum of the K terms over one period, on the wave, and the moment of (a)
      function X(u) { return BX0 + (BX1 - BX0) * u; }
      function Y(s) { return PY - SY * s; }
      out.push(tx("num", BX0 - 28, 12, "(b)", "start"));
      [-1, 0, 1].forEach(function (y) {
        out.push(ln("grid", X(0), Y(y), X(1), Y(y)), tx("num", BX0 - 5, Y(y) + 3.5, t.num(y, 0), "end"));
      });
      out.push(ln("axis", X(0), PY + 62, X(1), PY + 62), ln("axis", X(0), PY + 62, X(0), Y(1.55)));
      [0, 0.5, 1].forEach(function (u) { out.push(tx("num", X(u), PY + 74, t.num(u, u === 0.5 ? 1 : 0))); });
      out.push(tx("lab", BX0 + 5, 20, IT("S") + "/" + IT("A"), "start"));
      out.push(tx("lab", W - 4, PY + 88, IT("t") + "/" + IT("T"), "end"));
      out.push('<polyline class="alt" points="' + (v.w === 1 ?
        [[0, 1], [0.5, 1], [0.5, -1], [1, -1]] : [[0, -1], [1, 1]]).map(function (q) {
        return f(X(q[0])) + "," + f(Y(q[1]));
      }).join(" ") + '"/>');
      var cp = [];
      for (k = 0; k <= 400; k++) cp.push(f(X(k / 400)) + "," + f(Y(sum(ts, k / 400))));
      out.push('<polyline class="path" points="' + cp.join(" ") + '"/>');
      out.push(ln("ref", X(v.t), PY + 62, X(v.t), Y(m.S)));
      out.push('<circle class="dot-a" cx="' + f(X(v.t)) + '" cy="' + f(Y(m.S)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
