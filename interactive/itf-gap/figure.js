/* M2, chapter 12, fig:itf-gap-pattern. A plane wave passes a gap of width a. Far behind it the intensity against the
   direction is I/I0 = [sin(x)/x]^2 with x = pi (a/lambda) sin(theta); it is zero where sin(theta) = m lambda/a, so a
   gap narrower than one wavelength has no zero. The grey curves are the three of the still picture,
   figs/M2/m2-12-gap-pattern.py (a/lambda = 0.5, 2 and 5); at the start value the red curve is its red one. The names
   of the curves stand in the right margin at the height where each curve ends, at least 12 px apart. */
phbFigure("itf-gap", (function () {
  var REFS = [0.5, 2, 5], XH = 1.39155737825151;   // sin(x)/x = 1/sqrt(2) at x = XH
  var W = 340, H = 208, X0 = 30, XS = 1.3, Y0 = 176, YH = 150;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(th) { return X0 + XS * (th + 90); }
  function Y(i) { return Y0 - YH * i; }
  function rel(r, th) {
    var x = Math.PI * r * Math.sin(th * Math.PI / 180);
    return Math.abs(x) < 1e-12 ? 1 : Math.pow(Math.sin(x) / x, 2);
  }
  function curve(c, r) {
    var pts = [];
    for (var k = 0; k <= 720; k++) { var th = -90 + k / 4; pts.push(f(X(th)) + "," + f(Y(rel(r, th)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  // names in the right margin: push them apart to 12 px, keep the lowest at or above hi
  function spread(items, hi) {
    items.sort(function (a, b) { return a.y - b.y; });
    var i;
    for (i = 1; i < items.length; i++) items[i].y = Math.max(items[i].y, items[i - 1].y + 12);
    if (items.length && items[items.length - 1].y > hi) {
      items[items.length - 1].y = hi;
      for (i = items.length - 2; i >= 0; i--) items[i].y = Math.min(items[i].y, items[i + 1].y - 12);
    }
    return items;
  }
  function name(r, t) {
    return '<tspan class="it">a</tspan> = ' + t.num(r, Number.isInteger(r) ? 0 : 1) + '<tspan class="it">λ</tspan>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.r, m = { lam_a: 1 / r, i90: rel(r, 90), thh: Math.asin(Math.min(1, XH / (Math.PI * r))) * 180 / Math.PI };
      if (r >= 1) {
        m.th1 = Math.round(Math.asin(1 / r) * 18000 / Math.PI) / 100;
        m.say = "zero";
      } else {
        m.th1 = 90;
        m.say = "none";
      }
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = -90; k <= 90; k += 30) {
        out.push(ln("grid", X(k), Y(0), X(k), Y(1.05)), tx("num", X(k), Y0 + 13, t.num(k, 0)));
      }
      [0.5, 1].forEach(function (i) { out.push(ln("grid", X(-90), Y(i), X(90), Y(i))); });
      [0, 0.5, 1].forEach(function (i) { out.push(tx("num", X0 - 4, Y(i) + 3.5, t.num(i, i === 0.5 ? 1 : 0), "end")); });
      out.push(ln("axis", X(-90), Y(0), X(90), Y(0)), ln("axis", X(-90), Y(0), X(-90), Y(1.07)));
      out.push(tx("lab", X0 + 4, 12, '<tspan class="it">I</tspan>/<tspan class="it">I</tspan>' +
        '<tspan class="sub" dy="3">0</tspan>', "start"));
      out.push(tx("lab", W - 2, Y0 + 26, '<tspan class="it">θ</tspan> (°)', "end"));
      var refs = REFS.filter(function (r) { return Math.abs(r - v.r) > 1e-9; });
      refs.forEach(function (r) { out.push(curve("muted", r)); });
      out.push(curve("path", v.r));
      if (v.r >= 1) {
        var z = Math.asin(1 / v.r) * 180 / Math.PI;
        out.push('<circle class="dot-a" cx="' + f(X(-z)) + '" cy="' + f(Y(0)) + '" r="3"/>');
        out.push('<circle class="dot-a" cx="' + f(X(z)) + '" cy="' + f(Y(0)) + '" r="3"/>');
      }
      var items = refs.map(function (r) { return { r: r, y: Y(rel(r, 90)), a: false }; });
      items.push({ r: v.r, y: Y(m.i90), a: true });
      spread(items, Y0 - 3).forEach(function (it) {
        out.push(tx(it.a ? "num a" : "num", X(90) + 6, it.y + 3.5, name(it.r, t), "start"));
      });
      return out.join("");
    },
  };
})());
