/* Q2, chapter 7, fig:agm-harmonics. A spherical harmonic on two balls. Left the real part of Y exp(-iEt/h), red where it is
   positive and dark where it is negative, right the density |Y|^2. The ball is drawn in rows of two units, and in a row
   places with the same shade are one bar. */
phbFigure("agm-harmonics", (function () {
  var W = 420, HT = 236, R = 82, CY = 124, XA = 104, XB = 316, ROW = 2, SHADES = 9, D = Math.PI / 180;
  function f(x) { return Number(x).toFixed(2); }
  function tx(x, y, s, a) {
    return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>";
  }
  function rung(v) { return Math.max(-v.l, Math.min(v.l, v.m)); }
  function theta(l, m, c) {
    var k = Math.abs(m), s = Math.sqrt(Math.max(0, 1 - c * c)), a = 1, b = 0, q = 1, i, n, z;
    for (i = 1; i <= k; i++) a *= (2 * i - 1) * s;
    for (n = k + 1; n <= l; n++) { z = ((2 * n - 1) * c * a - (n + k - 1) * b) / (n - k); b = a; a = z; }
    for (i = l - k + 1; i <= l + k; i++) q *= i;
    return Math.sqrt((2 * l + 1) / (4 * Math.PI) / q) * a * (m > 0 && m % 2 ? -1 : 1);
  }
  function largest(l, m) {
    var i, top = 0;
    for (i = 0; i <= 180; i++) top = Math.max(top, Math.abs(theta(l, m, Math.cos(i * D))));
    return top;
  }
  function ball(cx, tip, value) {
    var out = [], e = tip * D, s = Math.sin(e), c = Math.cos(e), y, x, h, half, z, from, now, k;
    function shade(px, py) {
      var w = Math.sqrt(Math.max(0, 1 - px * px - py * py)), front = w * c - py * s;
      return Math.round(SHADES * value(py * c + w * s, Math.atan2(px, front)));
    }
    for (y = -R; y < R; y += ROW) {
      h = -(y + ROW / 2) / R;
      half = R * Math.sqrt(1 - h * h);
      from = -half;
      now = shade(-half * 0.999 / R, h);
      for (x = -half + 1; x < half + 1; x += 1) {
        z = x < half ? shade(x / R, h) : null;
        if (z === now) continue;
        k = Math.min(x, half);
        if (now) {
          out.push('<rect class="' + (now > 0 ? "fill-a" : "fill-ink") + '" fill-opacity="' + (0.8 * Math.abs(now) / SHADES).toFixed(2) + '" x="' +
            f(cx + from) + '" y="' + f(CY + y) + '" width="' + f(k - from) + '" height="' + ROW + '"/>');
        }
        from = k;
        now = z;
      }
    }
    out.push('<circle class="line" fill="none" cx="' + cx + '" cy="' + CY + '" r="' + R + '"/>');
    if (c > 0.05) {
      out.push('<line class="axis" x1="' + cx + '" y1="' + f(CY - R * c) + '" x2="' + cx + '" y2="' + f(CY - 1.25 * R * c) + '"/>');
      out.push(tx(cx + 7, CY - 1.25 * R * c + 4, '<tspan class="it">z</tspan>', "start"));
    }
    return out.join("");
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var m = rung(v), k = Math.abs(m);
      return {
        poles: k, around: v.l - k, turn: k && v.l ? 360 * v.t / m : 0,
        say: v.l === 0 ? "round" : m !== v.m ? "outside" : m === 0 ? "stand" : m > 0 ? "left" : "right",
      };
    },
    draw: function (v, r, t) {
      var vi = t.lang === "vi", m = rung(v), top = largest(v.l, m), p = v.l ? 2 * Math.PI * v.t : 0;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      out.push(ball(XA, v.tip, function (c, a) { return theta(v.l, m, c) * Math.cos(m * a - p) / top; }));
      out.push(ball(XB, v.tip, function (c) { return Math.pow(theta(v.l, m, c) / top, 2); }));
      out.push(tx(XA, HT - 12, vi ? "phần thực" : "real part"), tx(XB, HT - 12, vi ? "mật độ" : "density"));
      out.push('<rect class="fill-a" fill-opacity="0.8" x="184" y="' + (HT - 36) + '" width="10" height="10"/>' + tx(198, HT - 27, "+", "start"));
      out.push('<rect class="fill-ink" fill-opacity="0.8" x="216" y="' + (HT - 36) + '" width="10" height="10"/>' + tx(230, HT - 27, "\u2212", "start"));
      return out.join("");
    },
  };
})());
