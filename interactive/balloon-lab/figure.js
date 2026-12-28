/* E1, chapter 1, fig:chg-balloon-setup. Two equal balloons of mass m hang from one point by threads of length L, with
   their centres d apart, so sin(theta) = d/(2L). At rest F = mg tan(theta), and with point charges F = k q^2/d^2, so
   q = d sqrt(mg tan(theta)/k), with g = 9.81 m/s^2 and k = 8.9875517862e9 N m^2/C^2 (figs/E1/_e1_01.py). The drawing
   is the front view of the still picture, figs/E1/e1-01-balloon-setup.py: balloons 25 cm across, the ruler at the
   height of the centres, and the dimension d. At
   d = 0.40 m, m = 3.0 g and L = 1.00 m it is the still picture. */
phbFigure("balloon-lab", (function () {
  var G = 9.81, K = 8.9875517862e9, RB = 0.125;   // RB: the radius of a balloon, m
  var W = 360, H = 218, S = 110, PX = 180, PY = 22;   // px per metre

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  function arrow(c, x1, y1, x2, y2, both) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 6, w = 3, out = [];
    function head(xa, ya, sx, sy) {
      var bx = xa - sx * h, by = ya - sy * h;
      return '<polygon class="' + headClass(c) + '" points="' + f(xa) + "," + f(ya) + " " + f(bx - sy * w) + "," +
        f(by + sx * w) + " " + f(bx + sy * w) + "," + f(by - sx * w) + '"/>';
    }
    out.push(ln(c, both ? x1 + ux * h : x1, both ? y1 + uy * h : y1, x2 - ux * h, y2 - uy * h), head(x2, y2, ux, uy));
    if (both) out.push(head(x1, y1, -ux, -uy));
    return out.join("");
  }
  function arc(c, r, a0, a1) {   // an arc about the pivot, angles from the downward vertical, positive to the right
    var p = [], k;
    for (k = 0; k <= 16; k++) {
      var a = a0 + (a1 - a0) * k / 16;
      p.push(f(PX + r * Math.sin(a)) + "," + f(PY + r * Math.cos(a)));
    }
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>';
  }
  function balloon(cx, cy) {
    var r = RB * S, out = ['<ellipse class="body" cx="' + f(cx) + '" cy="' + f(cy) + '" rx="' + f(r) + '" ry="' +
      f(1.08 * r) + '"/>'];
    [30, 100, 170, 240, 310].forEach(function (a) {
      var t = a * Math.PI / 180;
      out.push(tx("num", cx + 0.6 * r * Math.cos(t), cy - 0.6 * r * Math.sin(t) + 3, "−"));
    });
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = Math.asin(v.d / (2 * v.L)), F = v.m * 1e-3 * G * Math.tan(th);
      return { theta: th * 180 / Math.PI, F: F * 1e3, q: v.d * Math.sqrt(F / K) * 1e6, say: "push" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var th = m.theta * Math.PI / 180, yc = PY + S * v.L * Math.cos(th), xl = PX - S * v.d / 2, xr = PX + S * v.d / 2;
      var rb = RB * S, k;
      // the shelf, the vertical and the ruler at the height of the centres
      out.push(ln("line", 60, PY, 300, PY));
      for (k = 0; k < 16; k++) out.push(ln("muted", 64 + 15 * k, PY, 74 + 15 * k, PY - 10));
      out.push(ln("ref", PX, PY, PX, yc + 6));
      out.push('<rect class="fill-soft" x="' + f(PX - 0.95 * S) + '" y="' + f(yc - 6) + '" width="' + f(1.9 * S) +
        '" height="12"/>');
      for (k = 0; k <= 19; k++) {
        var xk = PX - 0.95 * S + k * 0.1 * S;
        out.push(ln("tick", xk, yc - 6, xk, yc - 6 + (k % 5 === 0 ? 7 : 4)));
      }
      out.push(tx("num", PX + 0.95 * S + 4, yc + 3, t.lang === "vi" ? "thước" : "ruler", "start"));
      // the threads and the balloons
      out.push(ln("line", PX, PY, xl, yc), ln("line", PX, PY, xr, yc));
      out.push(balloon(xl, yc), balloon(xr, yc));
      var ra = Math.min(34, 0.42 * S * v.L), rl = ra + 9, ax = th + 0.1;
      out.push(arc("muted", ra, -th, 0));
      out.push(tx("lab it", PX - rl * Math.sin(ax) - 2, PY + rl * Math.cos(ax) + 4, "θ", "end"));
      out.push(tx("lab it", PX + 0.6 * (xr - PX) + 7, PY + 0.6 * (yc - PY) + 4, "L", "start"));
      // the distance d below the balloons
      var yd = yc + 1.08 * rb + 14;
      out.push(ln("muted", xl, yc + 1.08 * rb + 2, xl, yd + 4), ln("muted", xr, yc + 1.08 * rb + 2, xr, yd + 4));
      out.push(arrow("line", xl, yd, xr, yd, true));
      out.push(tx("lab", PX, yd + 14, '<tspan class="it">d</tspan> = ' + t.num(v.d, 2) + " m"));
      return out.join("");
    },
  };
})());
