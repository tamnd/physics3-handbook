/* M1, chapter 3, fig:ramps-thought-experiment. Galileo's ramps: a ball let go at the height h rolls down a first
   ramp and up a second ramp of slope phi. With no friction it climbs to the height h, so it stops at the distance
   h / tan(phi) from the foot of the ramp; on a level track (phi = 0) it never stops. The drawing is that of the still
   picture, figs/M1/m1-03-ramps-thought-experiment.py: h = 0.6 and the first ramp 0.6 units long, the picture cut at
   3.9 units. The grey ramps are its three slopes, 40, 20 and 10 degrees; at the start value, 20 degrees, the black
   ramp is its middle one. */
phbFigure("ramps-thought-experiment", (function () {
  var HH = 0.6, RUN1 = 0.6, XMAX = 3.9, REFS = [40, 20, 10];
  var W = 360, H = 104, S = 68, X0 = 38 + RUN1 * S, Y0 = 80;
  function X(x) { return X0 + S * x; }
  function Y(y) { return Y0 - S * y; }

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
  // the second ramp up to the height h or to the edge of the picture
  function ramp(c, deg) {
    var run = HH / Math.tan(deg * Math.PI / 180), end = Math.min(run, XMAX);
    return ln(c, X(0), Y(0), X(end), Y(end * Math.tan(deg * Math.PI / 180)));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      if (v.slope === 0) return { slope: 0, d: null, say: "never" };
      var d = 1 / Math.tan(v.slope * Math.PI / 180);   // in units of h
      return { slope: v.slope, d: d, say: d * HH > XMAX ? "far" : "stops" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var xs = m.say === "stops" ? m.d * HH : null, tn = Math.tan(v.slope * Math.PI / 180);
      out.push(ln("ref", X(-RUN1), Y(HH), X(XMAX + 0.1), Y(HH)));
      // h over its line at the right end, or under it when the live stop point comes near; a little higher when the
      // arrow of a ramp that goes on beyond the picture ends near the line
      var hlow = xs !== null && X(xs) > X(XMAX + 0.1) - 30;
      var hhigh = m.say === "far" && Math.abs(Y((XMAX + 0.05) * tn) - Y(HH)) < 8;
      out.push(tx("lab", X(XMAX + 0.1), Y(HH) + (hlow ? 12 : hhigh ? -9 : -5), '<tspan class="it">h</tspan>', "end"));
      REFS.forEach(function (deg) {
        if (deg === v.slope) return;
        out.push(ramp("alt", deg));
        var xr = HH / Math.tan(deg * Math.PI / 180);
        // the name of a grey ramp gives way to the live one when the two would touch
        if (xs === null || Math.abs(X(xs) - X(xr)) >= 21) out.push(tx("num", X(xr), Y(HH) - 6, deg + "°"));
      });
      out.push(ln("line", X(-RUN1), Y(HH), X(0), Y(0)));
      out.push(ln("line", X(0), Y(0), X(XMAX), Y(0)));
      out.push('<circle class="dot-a" cx="' + f(X(-RUN1)) + '" cy="' + f(Y(HH)) + '" r="4"/>');
      out.push(tx("lab", X(-RUN1) - 7, Y(HH) + 4, t.lang === "vi" ? "đầu" : "start", "end"));
      if (m.say === "never") {
        out.push(arrow("force", X(XMAX - 0.7), Y(0) - 9, X(XMAX), Y(0) - 9));
        out.push(tx("lab a", X(XMAX), Y(0) - 16, t.lang === "vi" ? "không bao giờ dừng" : "never stops", "end"));
      } else if (m.say === "far") {
        // the ramp goes on beyond the picture; its angle is written near the right end, under the ramp when there is
        // room above the track (3.6 degrees and up), else over it, under the grey 10 degree ramp
        out.push(ramp("line", v.slope));
        out.push(arrow("force", X(XMAX - 0.5), Y((XMAX - 0.5) * tn), X(XMAX + 0.05), Y((XMAX + 0.05) * tn)));
        out.push(tx("lab", X(2.9), tn >= 0.063 ? Y(2.6 * tn) + 10 : Y(2.9 * tn) - 3, t.num(v.slope, 0) + "°", "end"));
        out.push(tx("lab a", X(XMAX + 0.05), Y0 + 15, t.lang === "vi" ? "dừng xa hơn" : "stops farther on", "end"));
      } else {
        out.push(ramp("line", v.slope));
        out.push('<circle class="dot-a" cx="' + f(X(xs)) + '" cy="' + f(Y(HH)) + '" r="4"/>');
        out.push(tx("lab", X(xs), Y(HH) - 8, t.num(v.slope, 0) + "°"));
        out.push(ln("ref", X(xs), Y(HH), X(xs), Y(0)));
      }
      return out.join("");
    },
  };
})());
