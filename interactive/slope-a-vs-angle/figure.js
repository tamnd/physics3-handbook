/* M1, chapter 4, fig:slope-a-vs-angle. A block released from rest on a slope at the angle th. With no friction
   a = g sin th. With friction the block stays at rest while tan th <= mu_s, and past arctan mu_s it slides with
   a = g (sin th - mu_k cos th), the functions a_free() and a_fric() of figs/M1/m1-04-slope-a-vs-angle.py with
   g = 9.81 m/s^2. A real pair of surfaces has mu_k <= mu_s, so a larger mu_k is taken equal to mu_s. Left, the block
   on the slope and its acceleration along it, 6 px for each m/s^2. Right, a against th: dashed with no friction,
   red with the friction that the reader sets; at the start values the curves are those of the still picture. */
phbFigure("slope-a-vs-angle", (function () {
  var G = 9.81, RAD = Math.PI / 180;
  var W = 360, H = 204, PX = 34, PYB = 164, LEN = 120;            // the slope: its foot and its length
  var X0 = 176, X1 = 346, Y0 = 170, KA = 14;                       // the plot: th from 0 to 90, a from 0 to 10
  function X(th) { return X0 + (X1 - X0) * th / 90; }
  function Y(a) { return Y0 - KA * a; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function sym(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub it" dy="3">' + i + "</tspan>"; }
  function afric(th, k) { return G * (Math.sin(th * RAD) - k * Math.cos(th * RAD)); }
  function pts(fn, a, b) {
    var out = [];
    for (var k = 0; k <= 90; k++) { var th = a + (b - a) * k / 90; out.push(f(X(th)) + "," + f(Y(fn(th)))); }
    return out.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var capped = v.muk > v.mus, k = Math.min(v.muk, v.mus), ths = Math.atan(v.mus) / RAD;
      var r = v.th * RAD, rest = Math.tan(r) <= v.mus && v.th < 90;
      return { ths: ths, a0: capped ? 0 : afric(ths, k), a: rest ? 0 : afric(v.th, k), afree: G * Math.sin(r),
        loss: G * k * Math.cos(r), muk: k, say: capped ? "capped" : rest ? "rest" : "slides" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      var c = Math.cos(v.th * RAD), s = Math.sin(v.th * RAD), ux = c, uy = -s, nx = -s, ny = -c;
      // the slope, its angle and the block
      var top = [PX + LEN * ux, PYB + LEN * uy];
      out.push(ln("line", 8, PYB, 158, PYB));
      out.push('<polygon class="ground" points="' + PX + "," + PYB + " " + f(top[0]) + "," + f(top[1]) + " " +
        f(top[0]) + "," + PYB + '"/>');
      if (v.th >= 4) {
        out.push('<path class="muted" d="M ' + (PX + 26) + " " + PYB + " A 26 26 0 0 0 " + f(PX + 26 * c) + " " +
          f(PYB - 26 * s) + '"/>');
        var ha = v.th * RAD / 2;
        out.push(tx("lab", PX + 36 * Math.cos(ha) + 2, PYB - 36 * Math.sin(ha) + 4, '<tspan class="it">θ</tspan>'));
      }
      var bc = 82;   // the block: 24 px by 14 px, its base centre 82 px up the slope
      out.push('<rect class="soft" x="' + f(PX + bc - 12) + '" y="' + (PYB - 14) + '" width="24" height="14" transform="rotate(' +
        f(-v.th) + " " + PX + " " + PYB + ')"/>');
      if (m.a > 0) {   // the acceleration, down the slope, above the block
        var al = 6 * m.a, p0 = [PX + (bc - 16) * ux + 22 * nx, PYB + (bc - 16) * uy + 22 * ny];
        out.push(arrow("force", p0[0], p0[1], p0[0] - al * ux, p0[1] - al * uy));
        out.push(tx("lab vel a", p0[0] + 7 * ux + 2 * nx, p0[1] + 7 * uy + 2 * ny + 4, "a"));
      }
      // the plot of a against th
      for (k = 2; k <= 10; k += 2) {
        out.push(ln("grid", X0, Y(k), X1, Y(k)), tx("num", X0 - 4, Y(k) + 3.5, String(k), "end"));
      }
      for (k = 0; k <= 90; k += 15) out.push(tx("num", X(k), Y0 + 13, String(k)));
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y(10.4)));
      out.push(tx("lab", X0 - 22, 12, '<tspan class="it">a</tspan> (m/s²)', "start"));
      out.push(tx("lab", X1, Y0 + 27, '<tspan class="it">θ</tspan> (°)', "end"));
      out.push('<polyline class="alt" points="' + pts(function (th) { return G * Math.sin(th * RAD); }, 0, 90) + '"/>');
      out.push(tx("num", X(52), Y(9.4), vi ? "không ma sát" : "no friction", "end"));
      // the angle where the block starts to slide, up to the dashed curve, with its name under the numbers of the axis,
      // where no curve can reach it (arctan mu_s is at most 45 degrees)
      var xs = X(m.ths), af = G * Math.sin(m.ths * RAD);
      if (m.ths > 0) {
        out.push(ln("ref", xs, Y0, xs, Y(af) + 3), ln("tick", xs, Y0, xs, Y0 + 4));
        out.push(tx("lab", Math.max(xs, X0 + 26), Y0 + 27, "arctan " + sym("μ", "s")));
      }
      out.push('<polyline class="path" points="' + f(X0) + "," + f(Y0) + " " + f(xs) + "," + f(Y0) + '"/>');
      out.push('<polyline class="path" points="' + pts(function (th) { return afric(th, m.muk); }, m.ths, 90) + '"/>');
      if (m.a0 > 0.05) out.push(circ("bg path", xs, Y0, 2.6), circ("dot-a", xs, Y(m.a0), 2.4));
      out.push(circ("dot-a", X(v.th), Y(m.a), 3.6));
      return out.join("");
    },
  };
})());
