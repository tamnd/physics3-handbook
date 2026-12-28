/* Q2, chapter 6, fig:cmt-book. A book gets a turn on the table by the angle t and a tip towards the reader by the
   angle k (degrees), in both orders. delta is the angle of the one turn that leads from one result to the other. */
phbFigure("cmt-order", (function () {
  var W = 420, HT = 226, B = [0.5, 0.7, 0.14], PX = 62, RAD = Math.PI / 180;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle">' + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function cs(a) { return a === 90 ? 0 : Math.cos(a * RAD); }
  function sn(a) { return a === 180 ? 0 : Math.sin(a * RAD); }
  function turn(a) { return [[cs(a), -sn(a), 0], [sn(a), cs(a), 0], [0, 0, 1]]; }
  function tip(a) { return [[1, 0, 0], [0, cs(a), -sn(a)], [0, sn(a), cs(a)]]; }
  function mul(p, q) {
    return p.map(function (r) {
      return [0, 1, 2].map(function (j) { return r[0] * q[0][j] + r[1] * q[1][j] + r[2] * q[2][j]; });
    });
  }
  function both(v) { return [mul(tip(v.k), turn(v.t)), mul(turn(v.t), tip(v.k))]; }
  function angle(v) {
    var m = both(v), s = 0, i, j;
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) s += Math.pow(m[0][i][j] - m[1][i][j], 2);
    return 2 * Math.asin(Math.min(1, Math.sqrt(s / 8))) / RAD;
  }
  function book(m, x0, y0) {
    var out = [], low = 0, i, k, s;
    function at(p) { return m.map(function (r) { return r[0] * p[0] + r[1] * p[1] + r[2] * p[2]; }); }
    function put(p) { var q = at(p); return [x0 + PX * (q[0] + 0.45 * q[1]), y0 - PX * (q[2] - low + 0.32 * q[1])]; }
    function pts(a) { return a.map(function (p) { var q = put(p); return f(q[0]) + "," + f(q[1]); }).join(" "); }
    for (i = 0; i < 8; i++) {
      low = Math.min(low, at([i & 1 ? B[0] : -B[0], i & 2 ? B[1] : -B[1], i & 4 ? B[2] : -B[2]])[2]);
    }
    for (k = 0; k < 3; k++) for (s = -1; s < 2; s += 2) {
      if (s * (0.45 * m[0][k] - m[1][k] + 0.32 * m[2][k]) < 1e-9) continue;
      var a = (k + 1) % 3, b = (k + 2) % 3, face = [[1, 1], [-1, 1], [-1, -1], [1, -1]].map(function (u) {
        var p = [0, 0, 0]; p[k] = s * B[k]; p[a] = u[0] * B[a]; p[b] = u[1] * B[b]; return p;
      }), cover = k === 2 && s === 1;
      out.push('<polygon class="' + (cover || (k === 0 && s === -1) ? "fill-soft" : "bg") + '" points="' + pts(face) + '"/>');
      out.push('<polygon class="line" fill="none" points="' + pts(face) + '"/>');
      if (cover) {
        [[0.32, 0.28], [0.16, 0.2]].forEach(function (q) {
          var u = put([-q[1], q[0], B[2]]), w = put([q[1], q[0], B[2]]);
          out.push(ln("line", u[0], u[1], w[0], w[1]));
        });
        var d = put([-0.36, 0.55, B[2]]);
        out.push('<circle class="fill-a" cx="' + f(d[0]) + '" cy="' + f(d[1]) + '" r="3"/>');
      }
    }
    return out.join("");
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var d = angle(v), s = v.t * v.k * RAD;
      return {
        delta: d, small: s,
        say: v.t === 0 || v.k === 0 ? "none" : d < 1e-6 ? "half" : Math.max(v.t, v.k) <= 20 ? "small" : "large",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = both(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      [106, 314].forEach(function (x, i) {
        var u = it(i ? "K" : "T"), w = it(i ? "T" : "K"), y = 172;
        out.push(tx("lab", x, 20, vi ? "trước " + u + ", sau " + w : "first " + u + ", then " + w));
        out.push('<polygon class="grid" fill="none" points="' + [[-1.05, -0.95], [1.05, -0.95], [1.05, 0.95], [-1.05, 0.95]]
          .map(function (p) { return f(x + PX * (p[0] + 0.45 * p[1])) + "," + f(y - PX * 0.32 * p[1]); }).join(" ") + '"/>');
        out.push(book(r[i], x, y));
      });
      return out.join("");
    },
  };
})());
