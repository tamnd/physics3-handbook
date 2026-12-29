/* Chapter 9, fig:bvp-shoot. Shooting on the energy of the harmonic well psi'' = (x^2 - eps) psi, from x = -6 with
   psi = 0 and the slope 10^-6, to x = 6 in 1200 RK4 steps, as Shoot of examples/F5/eigen (sec:bvp-shooting). The
   slider sets eps from 0.5 to 7.5 in steps of 0.01. The shot is drawn divided by its largest size on the left half,
   x from -6 to 0, so that every shot fills about the same height; where it leaves the plot it stops. The text gives
   psi(6) and the number of times the shot crosses the axis. It runs in the browser, so the last bits can differ
   from the Go output. */
phbFigure("bvp-shoot", (function () {
  var W = 400, H = 300, X0 = 34, X1 = 386, YM = 112, SY = 52, LIM = 1.6, N = 1200;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200a</tspan>'; }
  function px(x) { return X0 + (X1 - X0) * (x + 6) / 12; }
  function py(y) { return YM - SY * y; }
  // RK4 for psi'' = (x^2 - eps) psi, operation for operation as Shoot
  function shot(eps) {
    var h = 12 / N, x = -6, y = 0, p = 1e-6, ys = [0], i, k1y, k1p, k2y, k2p, k3y, k3p, k4y, k4p;
    function g(x, y) { return (x * x - eps) * y; }
    for (i = 0; i < N; i++) {
      k1y = p; k1p = g(x, y);
      k2y = p + h / 2 * k1p; k2p = g(x + h / 2, y + h / 2 * k1y);
      k3y = p + h / 2 * k2p; k3p = g(x + h / 2, y + h / 2 * k2y);
      k4y = p + h * k3p; k4p = g(x + h, y + h * k3y);
      y += h / 6 * (k1y + 2 * k2y + 2 * k3y + k4y);
      p += h / 6 * (k1p + 2 * k2p + 2 * k3p + k4p);
      x = -6 + (i + 1) * h;
      ys.push(y);
    }
    return ys;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var eps = Math.round(100 * Math.max(0.5, Math.min(7.5, Number(v.eps)))) / 100, ys = shot(eps), top = 0,
        zeros = 0, last = 0, i, end = ys[N];
      for (i = 0; i <= N / 2; i++) top = Math.max(top, Math.abs(ys[i]));
      for (i = 1; i <= N; i++) {
        if (ys[i] !== 0) {
          if (last !== 0 && (ys[i] > 0) !== (last > 0)) zeros++;
          last = ys[i];
        }
      }
      return { eps: eps, ys: ys, top: top, end: end, zeros: zeros,
        lgmiss: Math.round(10 * Math.log10(Math.abs(end))) / 10,
        say: Math.abs(end) < 10 ? "fine" : end > 0 ? "mid" : "coarse" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], pts = [], i, x, y, j, e, a;
      function sn(z, d) { return (z < 0 ? "\u2212" : "") + t.num(Math.abs(z), d); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Bắn theo năng lượng: giếng điều hòa, từ x = \u22126 đến x = 6"
        : "Shooting on the energy: the harmonic well, from x = \u22126 to x = 6", "start"));
      out.push('<line class="muted" x1="' + f(X0) + '" y1="' + f(py(0)) + '" x2="' + f(X1) + '" y2="' +
        f(py(0)) + '"/>');
      out.push('<line class="tick" x1="' + f(X0) + '" y1="' + f(py(-LIM)) + '" x2="' + f(X0) + '" y2="' +
        f(py(LIM)) + '"/>');
      for (j = -6; j <= 6; j += 2) {
        out.push('<line class="tick" x1="' + f(px(j)) + '" y1="' + f(py(0) - 3) + '" x2="' + f(px(j)) + '" y2="' +
          f(py(0) + 3) + '"/>');
        out.push(tx("num", px(j), py(0) + 14, sn(j, 0)));
      }
      out.push(tx("lab", X1 - 2, py(0) - 8, it("x"), "end"));
      out.push(tx("lab", X0 + 6, py(LIM) + 4, it("\u03c8"), "start"));
      // the classical turning points, where x^2 = eps
      a = Math.sqrt(m.eps);
      out.push('<line class="ref" x1="' + f(px(-a)) + '" y1="' + f(py(-LIM)) + '" x2="' + f(px(-a)) + '" y2="' +
        f(py(LIM)) + '"/>');
      out.push('<line class="ref" x1="' + f(px(a)) + '" y1="' + f(py(-LIM)) + '" x2="' + f(px(a)) + '" y2="' +
        f(py(LIM)) + '"/>');
      for (i = 0; i <= N; i++) {
        x = -6 + 12 * i / N; y = m.ys[i] / m.top;
        if (Math.abs(y) > LIM) break;
        pts.push(f(px(x)) + "," + f(py(y)));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      e = Math.floor(Math.log10(Math.abs(m.end)));
      a = Math.abs(m.end) / Math.pow(10, e);
      if (a >= 9.95) { a /= 10; e += 1; }
      out.push(tx("num", 8, 222, it("\u03b5") + " = " + t.num(m.eps, 2) +
        (vi ? "    (đường đứt nét: điểm quay lui, x" : "    (dashed: the turning points, x") + sup("2") +
        " = " + it("\u03b5") + ")", "start"));
      out.push(tx("num", 8, 240, it("\u03c8") + "(6) = " + (m.end < 0 ? "\u2212" : "") + t.num(a, 1) +
        " \u00d7 10" + sup(sn(e, 0)), "start"));
      out.push(tx("num", 8, 258, (vi ? "Số lần cắt trục: " : "Crossings of the axis: ") + t.num(m.zeros, 0),
        "start"));
      out.push(tx("num", 8, 276, vi ? "Đường cong: ψ chia cho giá trị lớn nhất của |ψ| trên nửa trái" :
        "Curve: ψ divided by the largest |ψ| on the left half", "start"));
      return out.join("");
    },
  };
})());
