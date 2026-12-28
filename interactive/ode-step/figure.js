/* Chapter 6, fig:ode-steps. The adaptive step of RK4 on the orbit of Encke about the Sun by itself, for one period
   from perihelion, with the tolerance 10^lgtol set by the slider from 10^-12 to 10^-8 (sec:ode-adaptive). The solver
   is the Solver of examples/F5/rk4, step doubling with the error estimate over 15 and the new step
   0.9 (Tol/err)^(1/5), held between a quarter and four times the old one. It runs in the browser, so the last bits
   can differ from the Go output. The dots mark the end of each accepted step; the black curve is the exact ellipse. */
phbFigure("ode-step", (function () {
  var W = 400, H = 300, S = 72, X0 = 362, Y0 = 118, A = 2.2182116, E = 0.8470858;
  var MU = 132712440041.279419 * 86400 * 86400 / Math.pow(149597870.7, 3), Q = A * (1 - E);
  var P = 2 * Math.PI * Math.sqrt(A * A * A / MU), START = [Q, 0, 0, Math.sqrt(MU * (1 + E) / Q)];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200a</tspan>'; }
  function slope(y) {
    var r2 = y[0] * y[0] + y[1] * y[1], s = -MU / (r2 * Math.sqrt(r2));
    return [y[2], y[3], s * y[0], s * y[1]];
  }
  function along(y, a, k) { return [y[0] + a * k[0], y[1] + a * k[1], y[2] + a * k[2], y[3] + a * k[3]]; }
  function rk4(y, h) {
    var k1 = slope(y), k2 = slope(along(y, h / 2, k1)), k3 = slope(along(y, h / 2, k2)), k4 = slope(along(y, h, k3));
    return [0, 1, 2, 3].map(function (i) { return y[i] + h * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6; });
  }
  function orbit(tol) {
    var t = 0, y = START, h = 1, steps = 0, lost = 0, pts = [START], hs = [], one, two, d, e2, y2, i, err, grow,
      last, hh, out;
    while (t < P) {
      hh = h; last = false;
      if (t + hh >= P) { hh = P - t; last = true; }
      one = rk4(y, hh); two = rk4(rk4(y, hh / 2), hh / 2); out = []; e2 = 0; y2 = 0;
      for (i = 0; i < 4; i++) {
        d = (two[i] - one[i]) / 15; out.push(two[i] + d); e2 += d * d; y2 += two[i] * two[i];
      }
      err = Math.sqrt(e2 / y2);
      grow = err > 0 ? Math.min(4, Math.max(0.25, 0.9 * Math.pow(tol / err, 0.2))) : 4;
      if (err > tol) { lost++; h = hh * grow; continue; }
      steps++; y = out; t = last ? P : t + hh; pts.push(y);
      if (!last) hs.push(hh);
      if (!last || grow < 1) h = hh * grow;
    }
    return { steps: steps, lost: lost, pts: pts, lo: Math.min.apply(null, hs), hi: Math.max.apply(null, hs),
      err: Math.hypot(y[0] - Q, y[1]) };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(2 * Math.max(-12, Math.min(-8, Number(v.lgtol)))) / 2, o = orbit(Math.pow(10, k)), say;
      if (k >= -9) say = "coarse";
      else if (k >= -11) say = "mid";
      else say = "fine";
      // the digits are rounded to one decimal, as the readout shows them
      return { k: k, o: o, steps: o.steps, dg: Math.round(-10 * Math.log10(o.err / A)) / 10, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], o = m.o, ell = [], j, b = A * Math.sqrt(1 - E * E);
      function sn(z, d) { return (z < 0 ? "\u2212" : "") + t.num(Math.abs(z), d); }
      function sci(z) {
        var e = Math.floor(Math.log10(z)), a = z / Math.pow(10, e);
        if (a >= 9.995) { a /= 10; e += 1; }
        return t.num(a, 2) + " \u00d7 10" + sup(sn(e, 0));
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "RK4 với bước thích nghi: sao chổi Encke quanh Mặt Trời, một chu kì"
        : "RK4 with an adaptive step: Encke about the Sun by itself, one period", "start"));
      for (j = 0; j <= 240; j++) {
        ell.push(f(X0 + S * (Q - A + A * Math.cos(j * Math.PI / 120))) + "," +
          f(Y0 - S * b * Math.sin(j * Math.PI / 120)));
      }
      out.push('<polyline class="line" points="' + ell.join(" ") + '"/>');
      out.push('<circle class="dot" cx="' + f(X0) + '" cy="' + f(Y0) + '" r="3"/>');
      for (j = 1; j < o.pts.length; j++) {
        out.push('<circle class="dot-a" cx="' + f(X0 + S * o.pts[j][0]) + '" cy="' + f(Y0 - S * o.pts[j][1]) +
          '" r="1.4"/>');
      }
      out.push(tx("num", X0 - 7, Y0 + 4, vi ? "Mặt Trời" : "Sun", "end"));
      out.push(tx("num", 8, 228, it("Tol") + " = 10" + sup(sn(m.k, m.k % 1 ? 1 : 0)) + ": " + t.num(o.steps, 0) +
        (vi ? " bước, " : " steps, ") + t.num(o.lost, 0) + (vi ? " bước bị loại, " : " lost, ") +
        t.num(12 * (o.steps + o.lost), 0) + (vi ? " lần tính độ dốc" : " slopes"), "start"));
      out.push(tx("num", 8, 245, (vi ? "Bước từ " : "Steps from ") + t.num(o.lo, 3) + (vi ? " đến " : " to ") +
        t.num(o.hi, 1) + (vi ? " ngày" : " days"), "start"));
      out.push(tx("num", 8, 262, (vi ? "Sai số ở cuối: " : "Error at the end: ") + sci(o.err) +
        (vi ? " au, khoảng " : " au, about ") + t.num(m.dg, 1) +
        (vi ? " chữ số đúng của " : " correct digits of ") + it("a"), "start"));
      out.push(tx("num", 8, 279, vi ? "Chấm: điểm cuối của mỗi bước được nhận" :
        "Dots: the end of each accepted step", "start"));
      return out.join("");
    },
  };
})());
