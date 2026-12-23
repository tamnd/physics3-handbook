/* M2, chapter 1, fig:sho-complex-sum. Two oscillations of one frequency, x1 = Re(x~1 e^{i omega t}) and
   x2 = Re(x~2 e^{i omega t}), and their sum, which has the complex amplitude x~ = x~1 + x~2 (@eq:sho-sum).
   x~ = A e^{-i phi}. (a) The complex plane, 9 px for 1 cm: the two arrows tip to tail, each turned by omega t, in
   ink, and their sum in the accent, with its shadow on the real axis. (b) x1 (grey), x2 (grey, dashed) and the sum
   (accent) against omega t from 0 to 2 pi, with the moment of (a). At the start values the arrows are 3 and -4i
   at omega t = 0, as in ex:sho-sum and figs/M2/m2-01-complex-sum.py. */
phbFigure("sho-complex-sum", (function () {
  var W = 340, H = 222, D = Math.PI / 180;
  var CX = 82, CY = 100, S = 9;                    // the complex plane: the origin and px per cm
  var X0 = 202, X1 = 324, PY = 100, LIM = 8;       // the plot: omega t = 0..2 pi, x = -8..8 cm at S px per cm

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function IT(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function arrow(c, x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy);
    if (L < 1.5) return "";
    var ux = dx / L, uy = dy / L, h = Math.min(7, 0.6 * L), bx = x2 - h * ux, by = y2 - h * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3 * uy) + "," + f(by + 3 * ux) + " " + f(bx + 3 * uy) + "," + f(by - 3 * ux) + '"/>';
  }
  function PX(u) { return X0 + (X1 - X0) * u / (2 * Math.PI); }
  function PYv(x) { return PY - S * x; }
  function curve(c, a, d) {
    var pts = [], k;
    for (k = 0; k <= 120; k++) {
      var u = 2 * Math.PI * k / 120;
      pts.push(f(PX(u)) + "," + f(PYv(a * Math.cos(u + d))));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      function z(q) { return Math.abs(q) < 1e-12 ? 0 : q; }
      var re = v.a1 * Math.cos(v.d1 * D) + v.a2 * Math.cos(v.d2 * D);
      var im = v.a1 * Math.sin(v.d1 * D) + v.a2 * Math.sin(v.d2 * D);
      var A = z(Math.sqrt(re * re + im * im)), phi = A === 0 ? 0 : -Math.atan2(im, re), w = v.wt * D;
      var x1 = z(v.a1 * Math.cos(w + v.d1 * D)), x2 = z(v.a2 * Math.cos(w + v.d2 * D));
      var gap = Math.abs(((v.d1 - v.d2) % 360 + 360) % 360);
      var say = v.a1 === 0 && v.a2 === 0 ? "none" : v.a1 === 0 || v.a2 === 0 ? "one" : A < 1e-9 ? "cancel" :
        gap < 1e-9 ? "same" : "sum";
      return { A: A, phi: phi, phideg: phi / D, x1: x1, x2: x2, x: z(A * Math.cos(w - phi)), re: re, im: im,
               say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var w = v.wt * D;
      // (a) the axes of the complex plane
      out.push(ln("axis", 8, CY, 156, CY), ln("axis", CX, 174, CX, 28));
      out.push(tx("lab", 158, CY + 4, "Re", "start"), tx("lab", CX + 5, 26, "Im", "start"));
      // the arrows, each turned by omega t: x~1 e^{i w t} from the origin, x~2 e^{i w t} from its tip, the sum
      var p1 = [CX + S * v.a1 * Math.cos(v.d1 * D + w), CY - S * v.a1 * Math.sin(v.d1 * D + w)];
      var p2 = [p1[0] + S * v.a2 * Math.cos(v.d2 * D + w), p1[1] - S * v.a2 * Math.sin(v.d2 * D + w)];
      out.push(ln("ref", p2[0], p2[1], p2[0], CY));
      out.push(arrow("vel", CX, CY, p1[0], p1[1]), arrow("vel", p1[0], p1[1], p2[0], p2[1]));
      out.push(arrow("force", CX, CY, p2[0], p2[1]));
      out.push('<circle class="dot-a" cx="' + f(p2[0]) + '" cy="' + f(CY) + '" r="3"/>');
      // the names of the arrows beside their middles, at the first place clear of the arrows and of the names
      // placed before; a name is a box of 16 by 12 px about its centre
      var pts = [], taken = [[164, CY], [CX + 12, 22]];
      function along(a, b) {
        var L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.ceil(L / 4), i;
        for (i = 0; i <= n; i++) pts.push([a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n]);
      }
      along([CX, CY], p1); along(p1, p2); along([CX, CY], p2);
      function free(c) {
        if (c[0] < 10 || c[0] > 170 || c[1] < 12 || c[1] > 186) return false;
        return pts.every(function (p) { return Math.abs(p[0] - c[0]) > 9 || Math.abs(p[1] - c[1]) > 7; }) &&
          taken.every(function (q) { return Math.abs(q[0] - c[0]) > 17 || Math.abs(q[1] - c[1]) > 12; });
      }
      function name(a, b, s, c) {
        var L = Math.hypot(b[0] - a[0], b[1] - a[1]);
        if (L < 2) return;
        var nx = -(b[1] - a[1]) / L, ny = (b[0] - a[0]) / L, i, j, fr = [0.5, 0.35, 0.65, 0.2, 0.8], ds = [11, -11, 17, -17, 24, -24];
        for (i = 0; i < fr.length; i++) {
          for (j = 0; j < ds.length; j++) {
            var cpos = [a[0] + (b[0] - a[0]) * fr[i] + ds[j] * nx, a[1] + (b[1] - a[1]) * fr[i] + ds[j] * ny];
            if (free(cpos)) { taken.push(cpos); out.push(tx(c, cpos[0], cpos[1] + 4, s)); return; }
          }
        }
      }
      var XT = IT("x̃");
      name([CX, CY], p2, XT, "lab a");
      name([CX, CY], p1, XT + sub("1"), "lab");
      name(p1, p2, XT + sub("2"), "lab");
      // (b) x1, x2 and the sum against omega t
      for (k = -5; k <= 5; k += 5) {
        out.push(ln("grid", X0, PYv(k), X1, PYv(k)), tx("num", X0 - 4, PYv(k) + 3.5, String(k).replace("-", "−"), "end"));
      }
      var TK = [[0, "0"], [Math.PI, "π"], [2 * Math.PI, "2π"]];
      TK.forEach(function (q) {
        out.push(ln("grid", PX(q[0]), PYv(LIM), PX(q[0]), PYv(-LIM)), tx("num", PX(q[0]), PYv(-LIM) + 13, q[1]));
      });
      out.push(ln("axis", X0, PYv(-LIM), X1, PYv(-LIM)), ln("axis", X0, PYv(-LIM), X0, PYv(LIM)));
      out.push(tx("lab", X0 + 4, 22, IT("x") + " (cm)", "start"));
      out.push(tx("lab", (X0 + X1) / 2, PYv(-LIM) + 26, IT("ωt")));
      if (v.a1 > 0) out.push(curve("muted", v.a1, v.d1 * D));
      if (v.a2 > 0) out.push(curve("alt", v.a2, v.d2 * D));
      out.push(curve("path", m.A, -m.phi));
      out.push(ln("muted", PX(w), PYv(LIM), PX(w), PYv(-LIM)));
      if (v.a1 > 0) out.push('<circle class="muted" cx="' + f(PX(w)) + '" cy="' + f(PYv(m.x1)) + '" r="2.4"/>');
      if (v.a2 > 0) out.push('<circle class="muted" cx="' + f(PX(w)) + '" cy="' + f(PYv(m.x2)) + '" r="2.4"/>');
      out.push('<circle class="dot-a" cx="' + f(PX(w)) + '" cy="' + f(PYv(m.x)) + '" r="3.2"/>');
      // the legend of the plot, under it
      var LY = H - 8, lx = X0 - 70;
      out.push(ln("muted", lx, LY - 4, lx + 14, LY - 4), tx("lab", lx + 17, LY, IT("x") + sub("1"), "start"));
      lx += 40;
      out.push(ln("alt", lx, LY - 4, lx + 14, LY - 4), tx("lab", lx + 17, LY, IT("x") + sub("2"), "start"));
      lx += 40;
      out.push(ln("path", lx, LY - 4, lx + 14, LY - 4),
        tx("lab", lx + 17, LY, IT("x") + '<tspan class="sub" dy="3">1</tspan><tspan dy="-3"> + </tspan>' + IT("x") +
          '<tspan class="sub" dy="3">2</tspan>', "start"));
      return out.join("");
    },
  };
})());
