/* Q2, chapter 13, fig:tdp-spiral. A steady push on two levels, in the turning frame. d is the detuning in units of the strength of the
   push, u the time in periods 2 pi/Omega. The arrow turns around the axis (1, 0, d). p is the probability of the state 2 and top the
   largest value that it can reach. */
phbFigure("tdp-rabi", (function () {
  var W = 440, HT = 226, PI = Math.PI, R = 80, TU = 25 * PI / 180, LI = 20 * PI / 180, X0 = 104, Y0 = 112;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  /* the place of p on the page: x comes to the reader, y goes to the right, z up; far(p) is the distance in front of the page */
  function far(p) { return p[0] * Math.cos(TU) - p[1] * Math.sin(TU); }
  function put(p) {
    return [X0 + R * (p[0] * Math.sin(TU) + p[1] * Math.cos(TU)), Y0 - R * (p[2] * Math.cos(LI) - far(p) * Math.sin(LI))];
  }
  /* turn p around the unit vector n by the angle a */
  function turn(p, n, a) {
    var c = Math.cos(a), s = Math.sin(a), k = (n[0] * p[0] + n[1] * p[1] + n[2] * p[2]) * (1 - c);
    return [p[0] * c + (n[1] * p[2] - n[2] * p[1]) * s + n[0] * k, p[1] * c + (n[2] * p[0] - n[0] * p[2]) * s + n[1] * k,
      p[2] * c + (n[0] * p[1] - n[1] * p[0]) * s + n[2] * k];
  }
  /* a way on the ball in class c: thick in front, dashed behind */
  function way(c, pts) {
    var out = [], run = [pts[0]], front = null, i, g;
    function end() {
      if (run.length > 1) {
        out.push('<polyline class="' + c + '" fill="none" stroke-width="' + (front ? 2 : 1) + '"' + (front ? "" : ' stroke-dasharray="3 3"') +
          ' points="' + run.map(function (p) { p = put(p); return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      }
    }
    for (i = 1; i < pts.length; i++) {
      g = far(pts[i]) > -0.02;
      if (front !== null && g !== front) { end(); run = [run[run.length - 1]]; }
      front = g; run.push(pts[i]);
    }
    end();
    return out.join("");
  }
  /* an arrow from the centre to p, with its head */
  function arrow(c, head, p) {
    var a = [X0, Y0], b = put(p), x = b[0] - a[0], y = b[1] - a[1], l = Math.sqrt(x * x + y * y), h = Math.min(9, l), s;
    if (l < 2) return '<circle class="' + head + '" cx="' + f(b[0]) + '" cy="' + f(b[1]) + '" r="3"/>';
    x /= l; y /= l; s = 3.5;
    return '<line class="' + c + '" stroke-width="2" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(b[0] - x * h * 0.8) + '" y2="' + f(b[1] - y * h * 0.8) + '"/>' +
      '<polygon class="' + head + ' head" points="' + f(b[0]) + "," + f(b[1]) + " " + f(b[0] - x * h - y * s) + "," + f(b[1] - y * h + x * s) + " " +
      f(b[0] - x * h + y * s) + "," + f(b[1] - y * h - x * s) + '"/>';
  }
  function ball() {
    var out = ['<circle class="axis" fill="none" cx="' + X0 + '" cy="' + Y0 + '" r="' + R + '"/>'], i, a, b, u, v;
    for (i = 0; i < 72; i++) {
      a = [Math.cos(i * PI / 36), Math.sin(i * PI / 36), 0]; b = [Math.cos((i + 1) * PI / 36), Math.sin((i + 1) * PI / 36), 0];
      u = put(a); v = put(b);
      out.push(ln(far(a) + far(b) > 0 ? "ref" : "grid", u[0], u[1], v[0], v[1]));
    }
    a = put([0, 0, 1]); b = put([0, 0, -1]);
    out.push(ln("grid", a[0], a[1], b[0], b[1]));
    out.push(tx("lab", a[0], Y0 - R - 6, "1"), tx("lab", b[0], Y0 + R + 14, "2"));
    return out.join("");
  }
  function prob(d, u) { var w = Math.sqrt(1 + d * d), s = Math.sin(PI * w * u); return s * s / (w * w); }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      return { p: prob(v.d, v.u), top: 1 / (1 + v.d * v.d),
        say: !v.u ? "none" : !v.d ? "right" : Math.abs(v.d) <= 1 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var w = Math.sqrt(1 + v.d * v.d), n = [1 / w, 0, v.d / w], pts = [], all = [], part = [], i, k, L = 250, B = 176, A = 160, H = 136;
      out.push(ball());
      k = Math.max(2, Math.ceil(120 * v.u * w));
      for (i = 0; i <= k; i++) pts.push(turn([0, 0, 1], n, 2 * PI * w * v.u * i / k));
      out.push(arrow("path", "fill-a", [0.85 * n[0], 0, 0.85 * n[2]]));
      if (v.u) out.push(way("line", pts));
      out.push(arrow("line", "fill-ink", pts[k]));
      for (i = 0; i <= 4; i++) {
        if (i) out.push(ln("grid", L, B - H * i / 4, L + A, B - H * i / 4));
        if (i % 2 === 0) out.push(tx("num", L - 6, B - H * i / 4 + 4, t.num(i / 4, i % 4 ? 1 : 0), "end"));
      }
      out.push(ln("axis", L, B, L + A, B), ln("axis", L, B, L, B - H - 6));
      for (i = 0; i <= 3; i++) out.push(ln("tick", L + A * i / 3, B, L + A * i / 3, B + 4), tx("num", L + A * i / 3, B + 17, i));
      for (i = 0; i <= 360; i++) {
        k = f(L + A * i / 360) + "," + f(B - H * prob(v.d, i / 120)); all.push(k);
        if (i <= 120 * v.u) part.push(k);
      }
      out.push('<polyline class="ref" fill="none" points="' + all.join(" ") + '"/>');
      if (part.length > 1) out.push('<polyline class="line" fill="none" stroke-width="2" points="' + part.join(" ") + '"/>');
      out.push('<circle class="fill-ink" cx="' + f(L + A * v.u / 3) + '" cy="' + f(B - H * m.p) + '" r="3.5"/>');
      out.push(tx("lab", L - 8, B - H - 14, vi ? "xác suất của trạng thái 2" : "probability of state 2", "start"));
      out.push(tx("lab", L + A / 2, B + 34, vi ? "thời gian, tính bằng chu kì" : "time in periods"));
      return out.join("");
    },
  };
})());
