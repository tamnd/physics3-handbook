/* M2, chapter 6, fig:weq-pluck-split. d'Alembert's formula for a long string let go from rest (@eq:weq-dalembert
   with u0 = 0): y(x, t) = [s(x - vt) + s(x + vt)]/2, two copies of the start shape s at half the height that move
   apart at v. The numbers are those of ex:weq-pluck: v = 10 m/s, h = 4.0 cm, w = 0.50 m. The three start shapes have
   the height h, the half-width w and the area hw: the triangle of the still picture, figs/M2/m2-06-pluck-split.py, a
   triangle with its peak at -w/2, and the smooth bump h cos^2(pi x / 2w). The live string is red, the two half-size
   copies are dashed and grey, and the start shape is grey. The names h and w are those of the still picture; h/2
   and the arrows v come once the halves are apart, on the outer side of each peak, where no other line is. */
phbFigure("weq-dalembert", (function () {
  var V = 10, HC = 4, WM = 0.5;                         // m/s, cm, m
  var W = 340, H = 172, XC = 170, XS = 76, Y0 = 138, YS = 15;
  var NAMES = {
    en: ["triangle", "lopsided triangle", "smooth bump"],
    vi: ["tam giác", "tam giác lệch", "bướu trơn"],
  };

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
    var h = 6, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function X(x) { return XC + XS * x; }
  function Y(y) { return Y0 - YS * y; }
  // the peak of each start shape, in m
  function peak(shape) { return shape === 2 ? -WM / 2 : 0; }
  // the start shape, in cm, at x in m
  function s(shape, x) {
    if (x <= -WM || x >= WM) return 0;
    if (shape === 3) { var c = Math.cos(Math.PI * x / (2 * WM)); return HC * c * c; }
    var p = peak(shape);
    return x <= p ? HC * (x + WM) / (p + WM) : HC * (WM - x) / (WM - p);
  }
  function y(shape, x, vt) { return 0.5 * (s(shape, x - vt) + s(shape, x + vt)); }
  function line(c, g) {
    var pts = [], k;
    for (k = 0; k <= 840; k++) { var x = -2.1 + 0.005 * k; pts.push(f(X(x)) + "," + f(Y(g(x)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var vt = V * v.t, top = 0, k;
      for (k = 0; k <= 840; k++) top = Math.max(top, y(v.shape, -2.1 + 0.005 * k, vt));
      top = Math.max(top, y(v.shape, peak(v.shape) + vt, vt), y(v.shape, 0, vt));
      var say = vt === 0 ? "start" : (vt < WM - 1e-12 ? "overlap" : "apart");
      return { vt: vt, ym: y(v.shape, 0, vt), top: top, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vt = m.vt, p = peak(v.shape);
      out.push(ln("muted", X(-2.1), Y(0), X(2.1), Y(0)));
      out.push(tx("lab", 8, 14, (NAMES[t.lang] || NAMES.en)[v.shape - 1], "start"));
      out.push(tx("lab", W - 8, 14, '<tspan class="it">t</tspan> = ' + t.num(v.t, 3) + " s", "end"));
      if (vt > 0) {
        out.push(line("muted", function (x) { return s(v.shape, x); }));
        out.push(line("alt", function (x) { return 0.5 * s(v.shape, x - vt); }));
        out.push(line("alt", function (x) { return 0.5 * s(v.shape, x + vt); }));
      }
      out.push(line("path", function (x) { return y(v.shape, x, vt); }));
      // h over the peak of the start shape, w under the string from the middle to the edge of the start shape
      out.push(ln("ref", X(p), Y(0), X(p), Y(HC)));
      out.push(tx("lab", X(p), Y(HC) - 5, '<tspan class="it">h</tspan>'));
      out.push(arrow("vel", X(0.25), Y(0) + 10, X(0), Y(0) + 10), arrow("vel", X(0.25), Y(0) + 10, X(WM), Y(0) + 10));
      out.push(tx("lab", X(WM / 2), Y(0) + 25, '<tspan class="it">w</tspan>'));
      if (vt >= WM - 1e-12) {
        // h/2 and v on the outer side of each peak, clear of the start shape, which ends at |x| = w
        [1, -1].forEach(function (sg) {
          var xp = sg > 0 ? p + vt : p - vt, anchor = sg > 0 ? "start" : "end";
          out.push(arrow("vel", X(xp), Y(HC / 2 + 1.1), X(xp + sg * 0.3), Y(HC / 2 + 1.1)));
          out.push(tx("lab", X(xp + sg * 0.3) + sg * 4, Y(HC / 2 + 1.1) + 4, '<tspan class="it">v</tspan>', anchor));
          if (sg > 0) out.push(tx("lab", X(xp) + 10, Y(HC / 2) - 2, '<tspan class="it">h</tspan>/2', "start"));
        });
      }
      return out.join("");
    },
  };
})());
