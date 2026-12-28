/* F4, chapter 13, fig:var-bend. The ramp y = x/2 from (0, 0) to (2.0 m, 1.0 m) of ex:var-bend, bent into
   y = x/2 + eps sin(pi x/2). Left, the ramp (dashed) and the bent track (accent) to one scale, 80 px per metre, with
   the bend eps marked at the middle. Right, the extra length against eps: the exact value from eq:var-length
   (Simpson's rule on 400 steps) in ink, 0.883 eps^2 of the second variation dashed, and the point of the slider. At
   the start, eps = 0.10 m, the track is 8.83 mm longer than sqrt 5 m, as in the example. */
phbFigure("var-bend", (function () {
  var W = 420, H = 220, X0 = 30, Y0 = 160, S = 80;            // the track: x = 0 at X0, y = 0 at Y0, S px per metre
  var EX = 330, EY = 180, SE = 250, SL = 1.4;                  // the plot: eps = 0 at EX, 0 mm at EY
  var Q = Math.PI * Math.PI / 4 / (2 * Math.pow(1.25, 1.5));   // 0.8828 per metre
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, head, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + head + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function minus(s) { return s.replace("-", "\u2212"); }
  // the length of the bent track, Simpson's rule on 400 steps
  function length(e) {
    var n = 400, h = 2 / n, s = 0, k, x, d;
    for (k = 0; k <= n; k++) {
      x = k * h;
      d = 0.5 + e * Math.PI / 2 * Math.cos(Math.PI * x / 2);
      s += (k === 0 || k === n ? 1 : (k % 2 ? 4 : 2)) * Math.sqrt(1 + d * d);
    }
    return s * h / 3;
  }
  var L0 = length(0);
  var EPS = '<tspan class="it">ε</tspan>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = Math.max(-0.3, Math.min(0.3, Number(v.eps))), L = length(e), dl = 1000 * (L - L0);
      return { len: L, dl: dl, est: 1000 * Q * e * e, say: Math.abs(e) < 1e-9 ? "straight" : "bent" };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var e = Math.max(-0.3, Math.min(0.3, Number(v.eps))), k, x, pts = [];
      // the ramp and the bent track, y upward
      out.push(ln("alt", X0, Y0, X0 + 2 * S, Y0 - S));
      for (k = 0; k <= 80; k++) {
        x = 2 * k / 80;
        pts.push([X0 + S * x, Y0 - S * (x / 2 + e * Math.sin(Math.PI * x / 2))]);
      }
      out.push(poly("path", pts));
      out.push('<circle class="dot" cx="' + f(X0) + '" cy="' + f(Y0) + '" r="3"/>');
      out.push('<circle class="dot" cx="' + f(X0 + 2 * S) + '" cy="' + f(Y0 - S) + '" r="3"/>');
      out.push(ln("ref", X0 + 2 * S, Y0, X0 + 2 * S, Y0 - S), ln("tick", X0 + 2 * S - 4, Y0, X0 + 2 * S + 4, Y0));
      out.push(tx("num", X0 + S, Y0 + 18, tr.num(2, 1) + " m"));
      out.push(tx("num", X0 + 2 * S + 5, Y0 - S / 2 + 3.5, tr.num(1, 1) + " m", "start"));
      if (Math.abs(e) >= 0.04) {
        out.push(arrow("vel", "fill-ink head", X0 + S, Y0 - S / 2, X0 + S, Y0 - S * (0.5 + e)));
        // the name past the head of the arrow, on the far side of the bent track
        out.push(tx("lab", X0 + S, Y0 - S * (0.5 + e) + (e > 0 ? -7 : 15), EPS));
      }
      // the extra length against eps
      function PX(u) { return EX + SE * u; }
      function PY(d) { return EY - SL * d; }
      out.push(arrow("axis", "fill-ink head", PX(-0.34), EY, PX(0.36), EY));
      out.push(arrow("axis", "fill-ink head", EX, EY + 4, EX, PY(105)));
      [-0.3, 0.3].forEach(function (u) {
        out.push(ln("tick", PX(u), EY - 3, PX(u), EY + 3));
        out.push(tx("num", PX(u), EY + 14, minus(tr.num(u, 1))));
      });
      out.push(tx("num", EX, EY + 14, "0"));
      [40, 80].forEach(function (d) {
        out.push(ln("tick", EX - 3, PY(d), EX + 3, PY(d)));
        out.push(tx("num", EX - 6, PY(d) + 3.5, tr.num(d, 0), "end"));
      });
      out.push(tx("lab", PX(0.15), EY + 30, EPS + " (m)"));
      out.push(tx("lab", EX + 7, PY(105) + 8, "Δ<tspan class=\"it\">L</tspan> (mm)", "start"));
      var ex = [], q = [];
      for (k = 0; k <= 60; k++) {
        x = -0.3 + 0.6 * k / 60;
        ex.push([PX(x), PY(1000 * (length(x) - L0))]);
        q.push([PX(x), PY(1000 * Q * x * x)]);
      }
      out.push(poly("line", ex), poly("alt", q));
      out.push(ln("ref", PX(e), EY, PX(e), PY(m.dl)));
      out.push('<circle class="dot-a" cx="' + f(PX(e)) + '" cy="' + f(PY(m.dl)) + '" r="3.5"/>');
      return out.join("");
    },
  };
})());
